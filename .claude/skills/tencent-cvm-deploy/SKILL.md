---
name: tencent-cvm-deploy
description: 腾讯云 CVM 部署实战(Node+PostgreSQL+Vite+HTTPS+异步队列)。触发关键词:"部署到腾讯云 / CVM 上线 / 配 nginx https / pg-boss 队列部署 / VPS 部署" 或 "deploy to tencent cvm / node postgres deploy / vps https deploy". 不适用:Serverless / k8s 容器编排;非腾讯云厂商(逻辑可参考但命令不同)。
owner: an
version: 0.1
cross-tool: true
platform: macOS + Linux (shell client)
risk: H
writes_paths: []
writes_external:
  - 远程腾讯云 CVM 主机(SSH 部署 / nginx 配置 / pg-boss 服务)
  - 涉及计费云资源(CVM/COS/带宽)
needs_user_confirmation: true   # 远程部署前必须人工确认每一步
can_touch_canon: false
rollback: "按腾讯云控制台手动 stop/destroy 资源 + revert nginx 配置"
audit_status: dev-incomplete    # owner 自己标"开发中",禁止生产使用
---

# 腾讯云 CVM 部署 Skill（Node + Postgres + Vite 类项目通用）

> 提炼自 NEXUS STUDIO / 十万光年（swgn100k.com）实战部署。
> **适用项目特征**：Node.js 后端 + Vite/React 前端 + PostgreSQL + 需要 HTTPS + 需要异步队列（pg-boss / Bull 等）。

---

## 0. 适用范围 & 决策树

✅ **适合用本 Skill**：
- 后端是 Node.js 20+（Fastify / Express / Koa 都行）
- 前端是 Vite/Webpack 构建出 SPA dist/
- 数据库 PostgreSQL（MySQL 把 provision 里改一下也能用）
- 单机部署能撑住（QPS < 500 / 日活 < 1 万）
- 国内站，必须备案 + HTTPS

❌ **不适合**：
- 需要多节点高可用 → 走 TKE
- 跨地域容灾 → 走 CKafka + 多 region 部署
- 海外站 → 走 Lighthouse 海外或 AWS

---

## 1. 准备清单（开始前必须齐的）

| 项 | 决策 | 备注 |
|---|---|---|
| 服务器 | 腾讯云 CVM **Ubuntu 22.04/24.04 LTS** | 不要用 CentOS（CentOS 8 EOL，TencentOS 包索引偶尔阻塞） |
| 规格 | **8 核 16G**，**50G SSD 系统盘** | 不够再加挂数据盘；千万别 2c4g |
| 带宽 | 5~10 Mbps 按量计费 | 月付固定带宽就是傻钱 |
| 域名 | **已 ICP 备案** | 国内强制；未备案的 80/443 端口会被运营商封 |
| DNS | 域名 A 记录指向 CVM 公网 IP | `dig +short 你的域名` 验证 |
| 安全组 | 入站放开 **22 / 80 / 443** | 控制台「安全组」要单独配，**ufw 之外的一层** |
| SSH 登录 | ubuntu 用户密码 **或** SSH 公钥 | 阿里云 / Tencent CVM 默认禁 root 直连，走 ubuntu → sudo -i |

---

## 2. 部署四阶段（约 45 分钟）

```
阶段 0：本地打包 + scp 上传        5 分钟
阶段 1：SSH + 跑 provision.sh     10 分钟（apt 装齐 Node/PG/nginx/certbot）
阶段 2：配 .env + deploy.sh first   5 分钟
阶段 3：nginx vhost + Let's Encrypt 5 分钟
```

---

## 3. 部署脚本模板（直接抄）

放在项目根目录的 `deploy/` 子目录下。**6 个文件**。

### 3.1 `deploy/provision.sh` —— 一次性初始化

```bash
#!/usr/bin/env bash
# 用法（在新 CVM 跑 root）：bash provision.sh
# 幂等：重跑无副作用
set -euo pipefail

[[ $EUID -eq 0 ]] || { echo "✗ 必须 root：sudo bash provision.sh"; exit 1; }

echo "==> apt 索引 + 基础工具"
apt-get update -y
apt-get install -y --no-install-recommends \
  curl ca-certificates gnupg lsb-release ufw build-essential git unzip

echo "==> Node.js 20 LTS（nodesource）"
if ! command -v node >/dev/null 2>&1 || [[ "$(node -v | cut -dv -f2 | cut -d. -f1)" -lt 20 ]]; then
  curl -fsSL https://deb.nodesource.com/setup_20.x | bash -
  apt-get install -y nodejs
fi

echo "==> pm2（全局）"
npm install -g pm2

echo "==> PostgreSQL 15"
if ! command -v psql >/dev/null 2>&1; then
  apt-get install -y postgresql postgresql-contrib
  systemctl enable --now postgresql
fi

# 自动生成 nexus 用户密码，写到 /root/.<APPNAME>-postgres-pwd
APP=nexus  # ← 改成你的项目名（小写）
if ! sudo -u postgres psql -tAc "SELECT 1 FROM pg_roles WHERE rolname='$APP'" | grep -q 1; then
  PGPWD=$(openssl rand -base64 24 | tr -d '/+=' | head -c 24)
  echo "$PGPWD" > /root/.$APP-postgres-pwd
  chmod 600 /root/.$APP-postgres-pwd
  sudo -u postgres psql -c "CREATE USER $APP WITH PASSWORD '$PGPWD';"
  sudo -u postgres psql -c "CREATE DATABASE $APP OWNER $APP;"
  sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE $APP TO $APP;"
  # ⚠️ PG15+ 必须单独授权 schema —— 不加这一行用户连不上 public schema 建不了表
  sudo -u postgres psql -d $APP -c "GRANT ALL ON SCHEMA public TO $APP;"
fi

echo "==> nginx + certbot（Let's Encrypt 自动签证书 / 续期）"
apt-get install -y nginx certbot python3-certbot-nginx
systemctl enable --now nginx

echo "==> 防火墙"
ufw allow 22/tcp 80/tcp 443/tcp >/dev/null 2>&1 || true
# 不 ufw enable，避免 SSH 断；用户手动启用

echo "==> 工作目录"
mkdir -p /var/www/$APP/{uploads,app}
mkdir -p /var/log/$APP

echo "✓ provision 完成。下一步：scp 代码 + 配 .env + bash deploy/deploy.sh first"
```

### 3.2 `deploy/deploy.sh` —— 增量部署（每次发版都跑这个）

```bash
#!/usr/bin/env bash
# 用法：
#   bash deploy/deploy.sh         拉最新代码（git pull）+ build + reload
#   bash deploy/deploy.sh first   首次部署（跳过 git pull，用 scp 上传的代码）
set -euo pipefail

APP=nexus  # ← 改成你的项目名
APP_DIR=/var/www/$APP/app
ENV_FILE=$APP_DIR/backend/.env
MODE=${1:-incremental}

cd "$APP_DIR"

if [[ "$MODE" != "first" ]]; then
  git fetch --all
  git reset --hard origin/$(git rev-parse --abbrev-ref HEAD)
fi

# 必填字段校验：缺一项就拒绝继续
[[ -f "$ENV_FILE" ]] || { echo "✗ $ENV_FILE 不存在"; exit 1; }
for k in DATABASE_URL JWT_SECRET BACKEND_BASE_URL FRONTEND_BASE_URL; do
  grep -qE "^${k}=.+" "$ENV_FILE" || { echo "✗ .env 缺 $k"; exit 1; }
done

cd "$APP_DIR/backend"
npm ci --omit=dev
node src/db/migrate.js   # ← 改成你的迁库脚本路径

cd "$APP_DIR"
npm ci
npm run build

if pm2 describe $APP-backend >/dev/null 2>&1; then
  pm2 reload deploy/ecosystem.config.cjs --update-env
else
  pm2 start deploy/ecosystem.config.cjs
  pm2 save
  pm2 startup systemd -u root --hp /root | tail -1 | bash || true
fi
pm2 status
```

### 3.3 `deploy/ecosystem.config.cjs` —— PM2 配置

```js
// 单进程 fork 模式 —— 队列消费者（pg-boss/Bull）禁止 cluster
module.exports = {
  apps: [{
    name: 'nexus-backend',           // ← 改
    script: 'src/server.js',         // ← 改成你的入口
    cwd: '/var/www/nexus/app/backend',  // ← 改
    exec_mode: 'fork',
    instances: 1,
    node_args: ['--max-old-space-size=2048'],
    max_memory_restart: '1500M',
    min_uptime: '10s',
    max_restarts: 5,
    restart_delay: 3000,
    time: true,
    out_file: '/var/log/nexus/backend-out.log',
    error_file: '/var/log/nexus/backend-err.log',
    merge_logs: true,
    env: { NODE_ENV: 'production' },
  }],
};
```

### 3.4 `deploy/nginx.conf.template` —— vhost 模板

```nginx
server {
    listen 80;
    listen [::]:80;
    server_name {{DOMAIN}};

    location /.well-known/acme-challenge/ {
        root /var/www/nexus/certbot-webroot;
    }

    root /var/www/nexus/app/dist;
    index index.html;
    client_max_body_size 50M;

    # 后端反代：所有 /api /webhooks /shared 都进 Node
    location ~ ^/(api|webhooks|shared)/ {
        proxy_pass http://127.0.0.1:3001;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_read_timeout 600s;
        proxy_send_timeout 600s;
        # ⚠️ SSE 流式接口必须关 buffering，否则前端等到 stream 结束才一次性收到
        proxy_buffering off;
    }

    # SPA fallback
    location / {
        try_files $uri $uri/ /index.html;
    }

    location ~* \.(?:js|css|woff2?|ttf|png|jpg|jpeg|webp|svg|ico)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
    location = /index.html {
        add_header Cache-Control "no-cache, no-store, must-revalidate";
    }
}
```

部署时：`sed "s/{{DOMAIN}}/你的域名/g" nginx.conf.template > /etc/nginx/sites-available/nexus.conf`

### 3.5 `deploy/setup-ssl.sh` —— HTTPS 一键申请

```bash
#!/usr/bin/env bash
set -euo pipefail
DOMAIN=${1:?用法: bash setup-ssl.sh <domain>}

# 预检：DNS 是否真指向本机
SERVER_IP=$(curl -fs https://ifconfig.me)
DOMAIN_IP=$(dig +short "$DOMAIN" | tail -n1)
if [[ "$SERVER_IP" != "$DOMAIN_IP" ]]; then
  echo "✗ DNS 没指向本机（$SERVER_IP）；$DOMAIN 解析到 $DOMAIN_IP"
  exit 1
fi

certbot --nginx -d "$DOMAIN" \
  --agree-tos --non-interactive \
  --register-unsafely-without-email \
  --redirect

certbot renew --dry-run
systemctl reload nginx
echo "✓ HTTPS 就绪：https://$DOMAIN（70 天自动续期）"
```

### 3.6 `deploy/prod.env.template`

```env
NODE_ENV=production
PORT=3001
HOST=127.0.0.1

BACKEND_BASE_URL=https://YOUR_DOMAIN
FRONTEND_BASE_URL=https://YOUR_DOMAIN

# 【provision 后取 /root/.nexus-postgres-pwd】
DATABASE_URL=postgresql://nexus:REPLACE_WITH_PG_PWD@localhost:5432/nexus

# 【openssl rand -hex 32】
JWT_SECRET=REPLACE_ME

# 业务密钥按需添加……
```

---

## 4. 实战部署命令（一次粘到 root 终端跑完）

```bash
# 阶段 0：本地（Windows PowerShell）
cd <项目父目录>
tar -czf app.tar.gz `
  --exclude="项目名/node_modules" `
  --exclude="项目名/backend/node_modules" `
  --exclude="项目名/dist" `
  --exclude="项目名/backend/data" `
  --exclude="项目名/.git" `
  项目名
scp app.tar.gz ubuntu@<IP>:/tmp/

# 阶段 1+2+3：SSH 上去后粘下面这块
sudo -i << 'EOF'
set -e
mkdir -p /var/www/nexus
cd /var/www/nexus
[ -d app ] && rm -rf app
tar -xzf /tmp/app.tar.gz
mv 项目名 app

bash /var/www/nexus/app/deploy/provision.sh

PG_PWD=$(cat /root/.nexus-postgres-pwd)
JWT=$(openssl rand -hex 32)
cp /var/www/nexus/app/deploy/prod.env.template /var/www/nexus/app/backend/.env
sed -i "s|REPLACE_WITH_PG_PWD|${PG_PWD}|g" /var/www/nexus/app/backend/.env
sed -i "s|JWT_SECRET=REPLACE_ME|JWT_SECRET=${JWT}|g" /var/www/nexus/app/backend/.env
sed -i "s|YOUR_DOMAIN|你的域名|g" /var/www/nexus/app/backend/.env
grep -q REPLACE /var/www/nexus/app/backend/.env && { echo "✗ env 还有未替换的"; exit 1; }

bash /var/www/nexus/app/deploy/deploy.sh first

sed "s/{{DOMAIN}}/你的域名/g" /var/www/nexus/app/deploy/nginx.conf.template \
  > /etc/nginx/sites-available/nexus.conf
ln -sf /etc/nginx/sites-available/nexus.conf /etc/nginx/sites-enabled/nexus.conf
rm -f /etc/nginx/sites-enabled/default
nginx -t && systemctl reload nginx

bash /var/www/nexus/app/deploy/setup-ssl.sh 你的域名

curl -sI https://你的域名/api/health  # 期望 200 或 401（路由活）
EOF
```

---

## 5. 关键技术要点（踩过的坑总结）

### 5.1 PostgreSQL 15+ schema 权限
```sql
-- 必加这一行，否则 CREATE DATABASE 后用户连不到 public schema
GRANT ALL ON SCHEMA public TO <user>;
```

### 5.2 PM2 不能 cluster 模式跑队列消费者
pg-boss / Bull / BullMQ 都依赖单实例消费，cluster 模式下多实例同一 queue 会重复消费导致幂等性问题。**强制 `exec_mode: 'fork', instances: 1`**。

### 5.3 nginx 反代 SSE 必须关 buffering
```nginx
proxy_buffering off;
proxy_read_timeout 600s;  # AI 推理 / 视频生成可能 5min+
```
否则用户收到完整流之前都是空白。

### 5.4 Vite build 在服务器上跑
不要本地 build 再 scp dist/，因为：
- 本地 npm 版本可能跟服务器不一致
- 服务器 Node 24 + Linux 跟 Windows 行尾不同
- dist/ 体积大，传输慢

**正确做法**：scp **源码**到服务器，`npm ci && npm run build` 在服务器上完成。

### 5.5 PM2 持久化
```bash
pm2 save
pm2 startup systemd -u root --hp /root | tail -1 | bash
```
不做这步，CVM 重启后 pm2 进程不会自动起来。

### 5.6 安全组要在腾讯云控制台单独开
ufw 是机器内的防火墙，腾讯云控制台「安全组」是机器外的另一层。两个都得放开 22/80/443。

### 5.7 Windows 本地用 tar 排除 node_modules
PowerShell 内置 `tar` 是 BSD tar，`--exclude` 语法跟 Linux 一致。Backtick 续行：

```powershell
tar -czf app.tar.gz `
  --exclude="项目/node_modules" `
  ...
```

### 5.8 Let's Encrypt 申请前 DNS 必须先生效
```bash
SERVER_IP=$(curl -fs https://ifconfig.me)
DOMAIN_IP=$(dig +short 域名 | tail -n1)
[[ "$SERVER_IP" == "$DOMAIN_IP" ]] || echo "DNS not ready"
```
不预检的话 certbot 直接报 connection failure，浪费时间。

### 5.9 nginx vhost 冲突
新 CVM 默认有 `/etc/nginx/sites-enabled/default`，会和你的 vhost 抢 `server_name _;` 。**部署时一定 `rm -f /etc/nginx/sites-enabled/default`**。

### 5.10 .env 修改后必须 `pm2 restart`（不是 reload）
`pm2 reload` 是优雅重启，工作进程平滑替换，**但 env 由父进程传递**——已 fork 的子进程不会重读 .env。
**改 .env 必须 `pm2 restart` + `--update-env`**：
```bash
pm2 restart <app> --update-env
```

### 5.11 GitHub 私有仓库 + PAT 推码（Windows 凭证窗口劫持坑）
Windows 上 `git push` 第一次会**调用系统默认浏览器**走 OAuth。如果你默认浏览器是 Edge 但 GitHub 账号登在 Chrome → 会弹错账号窗口，怎么登都不对。
**绕开方法 —— 用 Personal Access Token**：

1. 浏览器手动登正确账号 → Settings → Developer settings → **Tokens (classic)** → Generate
2. Scopes 只勾 **`repo`**，Expiration 90 天足够
3. push 时弹凭证：username=GitHub 用户名，password=PAT（不是网页密码）
4. 或者直接把 token 嵌进 remote URL（一次性，不弹窗）：
   ```bash
   git push "https://USERNAME:PAT@github.com/OWNER/REPO.git" main:main
   ```
5. token 嵌 URL 后会留在 `.git/config`。**部署完立刻去 GitHub 撤销这个 token 重新生成**——避免对话历史、剪贴板里留下来。

### 5.12 服务器不是 git 仓库时的"增量部署"
如果上次部署是 `scp` / `rsync` 推过去的，服务器目录里没有 `.git/`，直接 `git pull` 会 `fatal: not a git repository`。
**正确的增量部署模式**：
```bash
# 1. 本地 push 到 GitHub（或任何 git 远端）
git push origin main

# 2. 服务器上：clone 最新代码到 /tmp，用 rsync 同步到生产目录
rm -rf /tmp/app-new
git clone https://USER:PAT@github.com/OWNER/REPO.git /tmp/app-new

sudo rsync -a --delete \
  --exclude=node_modules --exclude=backend/node_modules \
  --exclude=.env --exclude=backend/.env --exclude=backend/.env.bak.* \
  --exclude=backend/data --exclude=dist --exclude=.git \
  /tmp/app-new/ /var/www/<app>/

# 3. rsync 用 sudo 后文件归属可能变 root，修回 ubuntu
sudo chown -R ubuntu:ubuntu /var/www/<app>/
```
**关键 exclude 清单**：
- `node_modules` / `backend/node_modules` —— 服务器自己 npm ci，本地的不能用（OS/Node 版本不同）
- `.env` / `backend/.env` —— 含密钥，绝对保留服务器版本
- `backend/data` —— 用户上传的素材，保留
- `dist` —— 服务器自己 npm run build
- `.git` —— 部署不需要 git 历史

### 5.13 多用户 PM2 daemon 冲突（最隐蔽的坑）
PM2 是**按 Linux 用户隔离的**。`sudo pm2 list` 和 `pm2 list` 是两个完全独立的进程列表。
**典型翻车场景**：
- 5/10 部署：用了 `sudo pm2 start ...`（root daemon 起的进程）
- 5/16 部署：用了 `pm2 start ...`（ubuntu daemon 起的进程）
- 结果：root daemon 还在跑老 backend 占着 :3001；ubuntu daemon 起新 backend → EADDRINUSE → pm2 list 看着是 online 但 ↺ 计数狂涨

**排查命令**：
```bash
ps aux | grep -E "PM2.*God Daemon"   # 看几个 PM2 daemon
sudo pm2 list                         # root 的进程列表
pm2 list                              # 当前用户的进程列表
sudo ss -tlnp | grep :<端口>          # 看端口被哪个 user 的 PID 占
```

**清理 + 切到单用户**：
```bash
# 1. root PM2 删掉应用 + 保存空状态（不然 pm2 startup 时还会 resurrect 出来）
sudo pm2 delete <app-name>
sudo pm2 save --force

# 2. 干掉占端口的孤儿进程
sudo kill <PID>

# 3. 禁止 root PM2 自启
sudo systemctl disable pm2-root.service

# 4. 用 ubuntu PM2 重新接管
pm2 start deploy/ecosystem.config.cjs
pm2 save
sudo env PATH=$PATH:/usr/bin $(which pm2) startup systemd -u ubuntu --hp /home/ubuntu
```
**统一原则：一台服务器只用一个 user 管 PM2**。要么全 root，要么全 ubuntu。混着用迟早翻车。

### 5.14 PM2 ecosystem 配置里 log 路径权限
`ecosystem.config.cjs` 写了 `out_file: '/var/log/nexus/backend-out.log'`，但 `/var/log/nexus/` 默认归属 root。如果切到 ubuntu PM2 跑，进程打不开 log 文件，启动直接 `EACCES: permission denied`，PM2 表显示 ↺ 涨 + status 空白。
**修复**：
```bash
sudo mkdir -p /var/log/nexus
sudo chown -R ubuntu:ubuntu /var/log/nexus
```

### 5.15 SSH 里粘贴 `set -e` 一整块脚本的危险
`set -e` 让任何命令报错就立即退出。**通过 SSH 直接粘贴时，"退出"会把整个 SSH 会话也带断**（`Connection to xxx closed`），用户得重新登录、丢失环境变量、丢失上下文。
**两种解法**：
- 把脚本放进 `bash << 'EOF'` heredoc 里 + 加 `set -e` —— 退出只跳出 heredoc 子 shell，不断 SSH
- 干脆不用 `set -e`，每个命令后看输出判断；用 `|| true` 让无害失败不阻断

### 5.16 `/health` 走 JWT 鉴权返 401 ≠ 服务挂了
如果你的 preHandler 是"白名单 PUBLIC_PREFIXES 之外全走 JWT"，且 `/health` 不在白名单里，那 `curl /health` 会返 **401 而不是 200**。
- **这不是 bug**，只是 health check 端点也要带 token。
- 写监控 / k8s probe 时要么把 `/health` 加进 PUBLIC_PREFIXES，要么探活带 token。
- 服务真挂了的话是 502/connection refused，跟 401 一眼能分辨。

### 5.17 后端幂等 + 前端无脑 prepend → React state 重复 key（部署后才暴露的 bug）

**触发条件**：
- 后端 `POST /create-xxx` 有 idempotency_keys 表 + 复合 hash 去重，相同 prompt + 参数返同一 generation_id（`reused: true`）
- 前端 submit 后无脑 `addResult(state, newItem)` prepend 到 list，**没检查 `reused` 标志**
- 用户**双击 / 快速连点提交按钮 2-3 次** —— state 里出现多个 id 完全相同的 item

**症状**：
- UI 看着没问题（卡片正常显示）
- 点 × 删除：表面"删一次没反应"。但实际 `state.filter(x => x.id !== id)` 一把删了多个同 id item，剩下的 item 没了变化用户看不出
- React 控制台可能有 `Warning: Encountered two children with the same key` 但开发者忽略
- 刷新页面后症状消失（因为 history reload 时 backend 按 id 去重了）

**诊断**：
```js
// 在 setProjects(filter) 内部加临时 log
const beforeIds = videoResults.map(v => v.id);
const beforeHasTarget = beforeIds.includes(videoId);
const afterIds = beforeIds.filter(id => id !== videoId);
console.log({
  beforeCount: beforeIds.length,
  afterCount: afterIds.length,  // 如果减了 >1，说明有重复
  targetInList: beforeHasTarget,
});
```
一次 filter 减少 2+ 说明有重复 id。

**正确修法（防御性，state 写入端做去重）**：
```js
const addResult = useCallback((projectId, sessionId, result) => {
  setProjects(prev => prev.map(p =>
    p.id === projectId
      ? { ...p, sessions: p.sessions.map(s => {
          if (s.id !== sessionId) return s;
          // 关键：last-write-wins 去重
          const existingIdx = s.videoResults.findIndex(v => v.id === result.id);
          if (existingIdx >= 0) {
            const merged = [...s.videoResults];
            merged[existingIdx] = { ...merged[existingIdx], ...result };  // merge 进新字段
            return { ...s, videoResults: merged };
          }
          return { ...s, videoResults: [result, ...s.videoResults] };  // 不存在则 prepend
        }) }
      : p));
}, []);
```

**为什么"防御性写"比"调用方查 reused 标志"好**：
- 调用方查 reused 容易漏（前端有 N 个地方 submit、SSE 推送、轮询回填，每处都要记得）
- 防御性写一处覆盖所有路径
- 写入语义变成 upsert（id 命中即 merge），比单纯 push 更合理

### 5.22 前后端 schema 范围 drift：**前端 clamp 比后端 schema 还严**导致 UI 选了但实际被截
2026-05 用户反馈"选 15 秒视频但生成出来 10 秒"。后端 `routes/video.js` schema 明明是 `duration 4..15`，[mapVideoDuration](src/lib/api.js) 里却是 `Math.max(3, Math.min(10, n))` —— 前端**比后端更严**地把上限 cap 在 10。

UI 里时长按钮 `5s / 8s / 10s / 15s` 看着都能选，但提交时被 `mapVideoDuration` 偷偷截掉，用户压根不知道。

**Root cause 模式**：升级 backend schema 时（4-10 → 4-15）忘记同步前端 mapper。这种 drift 容易混过去因为：
- 浏览器 Network 看 request body 里 duration=10（看着是对的）
- backend 返 200（schema 验证通过 10）
- Seedance 也乐意生成 10s 视频
- 唯一异常是 UI 选 15s 但实际 10s

**防御**：
1. 前端 mapper 注释里**写明 backend schema 范围**，改 backend 时强制提醒
2. 加 e2e 测试：选 15s 提交后检查 request body 里 duration==15
3. 或者干脆把 mapper 删掉，直接 `parseInt(uiDuration, 10)` 把校验全权交给 backend schema —— **single source of truth**，避免两侧 drift

### 5.21 多个 tar 包按时间先后部署时，**早期 tar 里的 dist 会回滚新功能**
2026-05 同一天连发两个功能：先 `portrait-tags.tar.gz`（带新的前端代码，dist hash = X），再 `pricing-v2.tar.gz`（前一天打包，dist hash = Y，Y 比 X 老一周）。结果第二条 tar 把 dist 一起覆盖了 → portrait 前端 UI 整个丢，**后端却正常**（因为后端没被回滚）。

排查很难定位，因为：
- 后端日志全绿，pm2 reload 没异常
- /search、/retag 端点 200 通
- backfill 脚本本地跑也成功
- 但用户在前端**看不到 chips、看不到新 placeholder**

**根因**：每个 deploy tar 自带一份 dist 快照，**后跑的 tar 覆盖先跑的**。即使两次改动正交，时间顺序不对就出问题。

**规则**：
1. **混合部署时，按 git 时间最新的 dist 为准**——deploy 前先 `npm run build` 一次，确保 dist 是最新代码
2. 或者**两个 tar 不要同时各带一份 dist**：让每个 tar 只动它要动的（后端就只发后端，前端就只发 dist）；前端单独打 `dist-only.tar.gz`
3. dist hash 是 **build-time 决定的**，部署时 ls 一下 `/var/www/<app>/app/dist/assets/index-*.js` 确认是不是预期的那个 hash

**症状判断**：浏览器 DevTools → Network → 看实际加载的 `index-*.js` 的 hash 是不是预期的；如果是上一版的 hash，**根本不是浏览器缓存问题**，是服务器上 dist 真的旧了。

### 5.19 跟现有路由共用资源时，**路径常量必须真去读源码**（不要从 STORAGE_ROOT 推）
2026-05 加 portrait AI 打标功能时撞到：worker 读 `portrait_assets.stored_filename` 时拼路径用了 `STORAGE_ROOT/portraits`，但 [routes/portrait.js](backend/src/routes/portrait.js#L38) 实际把图存在 `backend/data/portraits/`（用 `__dirname + '../../data/portraits'` 算出来），跟 STORAGE_ROOT **是两套独立目录**。

错误现象：
```
ENOENT: no such file or directory, open '/var/www/nexus/uploads/portraits/pt_xxx.jpg'
```
但 ls 会发现文件其实在 `/var/www/nexus/app/backend/data/portraits/`。

**根因**：项目里"storage"有 **两个语义**：
1. `STORAGE_ROOT`（`.env`）—— 用户**生成产物**落盘（图片、视频）→ `/var/www/nexus/uploads`
2. `backend/data/<X>/` —— **参考素材 / 工作目录**（portraits / 临时上传 / 缓存）→ `/var/www/nexus/app/backend/data/portraits`

加新功能要复用某个资源时，**别从 STORAGE_ROOT 推路径**，直接 grep 那个表的 stored_filename 在哪写的：

```bash
grep -rn "stored_filename" backend/src/ | head
# 找到 routes/<x>.js 里的 path.resolve(...) 行就是真路径
```

复用时直接 import 那个常量（如果导出了），或者用相同的 `path.resolve(__dirname, ...)` 表达式（保证算出来一致）。

### 5.20 看似"统一"的字段（如 view_type），实际有多种合法值，别基于截图假设
加 portrait tagger 时硬编码查 `WHERE view_type = 'front'`，结果 backfill 一个角色都找不到 —— 因为生产数据里所有 row 的 view_type 都是 **`composite`**（用户上传的本身就是合成三视图，整张图一次入库一行）。

排查方法：先 `SELECT DISTINCT view_type` 看一眼实际值分布：
```sql
SELECT view_type, COUNT(*) FROM portrait_assets GROUP BY view_type;
-- 期望可能看到：composite=N  front=0  side=0  back=0
```

约束里允许的值（迁移文件里的 CHECK 子句）≠ **实际跑出来的值**。前端可能根本没走分别上传的路径。

修复模式：把硬过滤改成"按优先级降级"：
```sql
WHERE view_type IN ('front', 'composite', 'side', 'back')
ORDER BY CASE view_type WHEN 'front' THEN 1 WHEN 'composite' THEN 2
                         WHEN 'side'  THEN 3 WHEN 'back'      THEN 4 END
LIMIT 1
```
这样无论数据是哪种形态都能拿到一张代表图。

### 5.18 PM2 用户切换后，**所有 backend 会写的目录**都要 chown（最容易漏的两个）
跟 5.13 配套。`sudo bash provision.sh` 创建的所有目录归属都是 **root**。如果你后来从 root PM2 切到 ubuntu PM2，**必须 chown 三类目录**，漏一个就跑出莫名其妙的 EACCES：

```bash
# 1. 应用源码 + 静态资源
sudo chown -R ubuntu:ubuntu /var/www/<app>/app/

# 2. PM2 ecosystem.config.cjs 里 out_file / error_file 指向的目录（容易漏 #1）
sudo mkdir -p /var/log/<app>
sudo chown -R ubuntu:ubuntu /var/log/<app>

# 3. .env 里 STORAGE_ROOT 指向的目录（容易漏 #2，因为通常不在 /var/www/<app>/app/ 子树里）
#    NEXUS 实际：STORAGE_ROOT=/var/www/nexus/uploads —— 跟 app/ 同级目录
sudo chown -R ubuntu:ubuntu /var/www/<app>/uploads
sudo chmod 775 /var/www/<app>/uploads
```

**怎么找全 backend 写的所有目录**：
```bash
# 扫 .env 里所有以 /var/ 或绝对路径开头的 *_ROOT / *_DIR / *_PATH 变量
grep -E "^[A-Z_]+_(ROOT|DIR|PATH)=" backend/.env

# 跑一次 backend 看启动日志里有哪些 "ready" / "registered" 提示的路径
pm2 logs <app> --lines 50 | grep -iE "root|path|dir"
# 例：{"root":"/var/www/nexus/uploads","msg":"storage ready"}
```

**典型故障表现**：
- `pm2 list` 显示 online + ↺ 增长正常
- HTTP 200 + 登录、列表、查询都通
- **唯一卡点**：用户上传 / 后端生成产物落盘 → EACCES
- 错误日志里能看到 `Error: EACCES: permission denied, open '/...'`，看那个路径就知道漏了哪个

---

## 6. 故障排查表

| 现象 | 第一步排查 |
|---|---|
| `curl 域名` 502 | `pm2 status` 看 backend 是否在 |
| `curl 域名` 504 | nginx `proxy_read_timeout` 不够（视频生成需要 600s） |
| 浏览器拿到 nginx default 页 | `ls -la /etc/nginx/sites-enabled/` 看冲突 vhost |
| `nginx -t` 报 conflicting server name | 老 vhost 没清；`rm -f /etc/nginx/sites-enabled/<旧>` |
| HTTPS 证书申请失败 | DNS 没生效 / 80 被防火墙挡 / 安全组没开 |
| pm2 启动后秒崩 | `pm2 logs --err --lines 50` 看错；多半是 .env 缺字段 |
| 后端日志 `ECONNREFUSED localhost:5432` | Postgres 没起，`systemctl status postgresql` |
| 上传文件 413 Request Entity Too Large | `client_max_body_size 50M;` 改大 |
| 没 favicon.ico 报 404 | 不是 bug，前端没放或 nginx 没配 |
| `pm2 list` 空但 :3001 被占 | 端口上有非 PM2 管的孤儿进程：`sudo ss -tlnp \| grep :3001` 找 PID，`sudo kill` 干掉 |
| `pm2 list` 显示 online 但 ↺ 计数狂涨 | EADDRINUSE 或 log 目录 EACCES —— 看 5.13 / 5.14 |
| `git pull` 报 `fatal: not a git repository` | 服务器目录是 rsync/scp 来的，没 .git。走 5.12 增量同步法 |
| `curl /health` 返 401 | 路由没在 PUBLIC_PREFIXES 白名单。看 5.16，**不是服务挂了** |
| `git push` 弹错账号的浏览器 | Windows Credential Manager 走系统默认浏览器；改用 PAT，看 5.11 |
| 部署后 `sudo pm2 list` 看到 root 跑的旧版本 | 上次用 root PM2 起过，没清。看 5.13 完整清理流程 |
| 服务正常但上传/生成图片报 `EACCES: permission denied, open '/var/...'` | PM2 切换用户后没 chown 全 STORAGE 路径。看 5.18 三类目录都要改 |
| 列表卡片点 × 删不掉 / "删一次没反应" / 刷新后消失 | 后端幂等返同 id + 前端无脑 prepend → state 重复 key。看 5.17 防御性 upsert 写入 |

---

## 7. 后续运维

### 备份脚本（cron 加进去）
```bash
# 每天 03:00 备 Postgres
0 3 * * * sudo -u postgres pg_dump nexus | gzip > /root/backups/nexus-$(date +\%F).sql.gz

# 每周一 04:00 备上传目录
0 4 * * 1 tar -czf /root/backups/uploads-$(date +\%F).tar.gz /var/www/nexus/uploads/
```

### 日志查看
```bash
pm2 logs nexus-backend --lines 100      # 后端
tail -f /var/log/nginx/nexus-access.log # nginx 访问
tail -f /var/log/nginx/nexus-error.log  # nginx 错误
journalctl -u postgresql -f             # Postgres
```

### 热更新 .env 中的某个 key（长 base64 用 awk 比 sed 稳）
```bash
NEW_VALUE='很长的字符串...'
awk -v v="$NEW_VALUE" '/^MY_KEY=/ {print "MY_KEY=" v; next} {print}' .env > .env.tmp
mv .env.tmp .env
pm2 restart <app> --update-env
```

### 后端版本回滚
```bash
cd /var/www/nexus/app
git log --oneline -10        # 找回滚目标 commit
git reset --hard <commit>
bash deploy/deploy.sh         # 重新 build + reload
```

---

## 8. 整体检查清单（部署完逐项核对）

- [ ] `pm2 status` 只有期望的 N 个进程，全 online
- [ ] `ls /etc/nginx/sites-enabled/` 只剩自己的 vhost
- [ ] `curl http://127.0.0.1:3001/api/health` 通
- [ ] `curl https://域名/api/health` 通（200 或 401）
- [ ] 浏览器打开 `https://域名` 看到 SPA 加载
- [ ] `sudo -u postgres psql nexus -c "SELECT version()"` 通
- [ ] `pm2 startup` 已注册（重启 CVM 能自动起）
- [ ] certbot dry-run 通过（`certbot renew --dry-run`）
- [ ] 备份 cron 已加（`crontab -l`）
- [ ] 关键密钥已 64 位随机生成（不是开发用的固定值）

---

## 9. 增量部署 / 已上线后发新版本（实战流程）

第一次部署是 §4 那套（45 分钟一次性搞定）。**之后每次发版**走这个简化流程（10-15 分钟）。

### 10.1 准备：私有 GitHub 仓库 + PAT

第一次发新版前完成一次：

1. GitHub 仓库 → Settings → Danger Zone → **Make private**（不让代码被搜索引擎/竞品看到）
2. 生成 PAT：Settings → Developer settings → Tokens (classic) → 勾 `repo` → Generate
3. 本地 git remote 嵌 token（一次性）：
   ```bash
   git remote set-url origin "https://USER:PAT@github.com/OWNER/REPO.git"
   ```
4. **PAT 妥善保管 90 天，过期前生成新的换上**

### 10.2 本地：提交 + push 流程

```bash
# 检查 .gitignore 把这些都覆盖了：
#   .env / backend/.env / *.env.bak.*
#   *.log / *.out.log
#   node_modules / dist
#   deploy/<prod>.env（含真实凭据的环境文件）
#   backend/data/
git status -s          # 确认无敏感文件待提交

git add -A
git commit -m "feat: ..."
git push origin main
```

### 10.3 服务器：增量更新脚本（一次粘贴跑完）

下面这块是**已部署项目的"发新版"模板**。改 5 个变量后可直接复用：

```bash
# ===== 变量（按项目改这 5 个） =====
APP=nexus
APP_DIR=/var/www/$APP/app
REPO_URL="https://USER:PAT@github.com/OWNER/REPO.git"
PM2_APP=nexus-backend
LOG_DIR=/var/log/$APP

# ===== Step 1: clone 新代码到 tmp =====
echo "===== 1/8: clone 最新代码 ====="
rm -rf /tmp/$APP-new
git clone "$REPO_URL" /tmp/$APP-new 2>&1 | tail -3

# ===== Step 2: 备份 .env =====
echo "===== 2/8: 备份 .env ====="
cp $APP_DIR/backend/.env /tmp/backend.env.bak.$(date +%s)
ls -la /tmp/backend.env.bak.* | tail -3

# ===== Step 3: rsync 同步（保留 .env / data / node_modules / dist） =====
echo "===== 3/8: rsync 新代码 ====="
sudo rsync -a --delete \
  --exclude=node_modules --exclude=backend/node_modules \
  --exclude=.env --exclude=backend/.env --exclude=backend/.env.bak.* \
  --exclude=backend/data --exclude=dist --exclude=.git \
  /tmp/$APP-new/ $APP_DIR/
sudo chown -R ubuntu:ubuntu $APP_DIR/

# ===== Step 4: 装依赖（可能慢 1-5 分钟） =====
echo "===== 4/8: npm ci ====="
cd $APP_DIR/backend && npm ci 2>&1 | tail -3
cd $APP_DIR && npm ci 2>&1 | tail -3

# ===== Step 5: 加新 env（如本次升级引入新变量） =====
echo "===== 5/8: 加新 env 变量 ====="
# 例：API_KEY_ENC_KEY（按本次升级实际需要改）
if ! grep -q "^API_KEY_ENC_KEY=" $APP_DIR/backend/.env; then
  echo "API_KEY_ENC_KEY=$(openssl rand -hex 32)" >> $APP_DIR/backend/.env
fi
chmod 600 $APP_DIR/backend/.env

# ===== Step 6: 跑数据库迁移 =====
echo "===== 6/8: migrate ====="
cd $APP_DIR/backend && npm run migrate 2>&1 | tail -10

# ===== Step 7: 重启 backend =====
echo "===== 7/8: 重启 PM2 ====="
sudo mkdir -p $LOG_DIR && sudo chown -R ubuntu:ubuntu $LOG_DIR
pm2 reload $PM2_APP --update-env 2>&1 | tail -5 || pm2 start $APP_DIR/deploy/ecosystem.config.cjs
sleep 3
pm2 status

# ===== Step 8: 前端构建 =====
echo "===== 8/8: build + 验证 ====="
cd $APP_DIR && npm run build 2>&1 | tail -3
curl -s -o /dev/null -w "  /api/auth/login 公网: HTTP %{http_code}\n" \
  -X POST -H "Content-Type: application/json" \
  -d '{"email":"test","password":"test"}' \
  https://YOUR_DOMAIN/api/auth/login
echo "✅ 部署完成"
```

### 10.4 升级触发的"清理已部署历史包袱"专项

第一次走"增量部署"流程时可能踩到上次部署留的尾巴：

| 上次留的 | 这次的清理动作 |
|---|---|
| `sudo pm2` 起的老 backend daemon | 看 5.13，sudo pm2 delete + disable pm2-root.service |
| 上次代码留在不该有的位置 | 一般无害，rsync --delete 会清；除非 .gitignore 把它排除了 |
| 旧 `.env.example` 跟新版字段不对齐 | rsync 会覆盖 .env.example（不在 exclude），但 .env 本身保留 |
| node_modules 是上次 npm install 的 | npm ci 会按新 package-lock.json 重装 |
| 旧 dist/ | rsync exclude=dist 保留旧 dist；npm run build 用新代码覆盖 |
| **STORAGE_ROOT / log 目录归属 root** | 切 PM2 user 时容易只 chown 应用目录，**漏掉 STORAGE_ROOT 指向的路径**（如 `/var/www/<app>/uploads`）。看 5.17 三类必改清单 |

### 9.5 国内 CVM git clone GitHub hang 的备选方案

国内服务器（腾讯云 / 阿里云 / 华为云）`git clone https://github.com/...` 经常表现成：
- 卡在 `Cloning into '/tmp/xxx'...` 几分钟没动
- 或半路 `RPC failed; HTTP 502`、`fatal: the remote end hung up unexpectedly`

**根因**：GitHub Pages CDN 在国内被运营商间歇性墙，跟 GitHub 仓库可见性（public/private）无关。

**3 种解法，按推荐度排**：

**A. 单文件改动 → 本地 scp 直推（最快，30 秒）**
```bash
# 本地（Windows PowerShell / Git Bash）
scp <文件相对路径> ubuntu@<IP>:/tmp/

# 服务器
sudo cp /tmp/<文件> /var/www/<app>/<目标路径>
sudo chown ubuntu:ubuntu /var/www/<app>/<目标路径>
cd /var/www/<app> && npm run build && pm2 restart <app>
```
适合：只改了 1-3 个文件的紧急修复。本对话部署 spinner 修复就是用这条路径救场的。

**B. 全量发版 → 本地打 tar + scp + 服务器解压 + rsync**
```bash
# 本地
cd <项目父目录>
tar -czf nexus.tar.gz --exclude=node_modules --exclude=.git --exclude=dist <项目目录>
scp nexus.tar.gz ubuntu@<IP>:/tmp/

# 服务器
rm -rf /tmp/nexus-new && mkdir /tmp/nexus-new
tar -xzf /tmp/nexus.tar.gz -C /tmp/nexus-new --strip-components=1
sudo rsync -a --exclude=node_modules --exclude=.env --exclude=backend/.env \
  --exclude=backend/data --exclude=dist --exclude=.git \
  /tmp/nexus-new/ /var/www/<app>/
sudo chown -R ubuntu:ubuntu /var/www/<app>/
# 后续 npm ci / build / restart 跟正常流程一样
```
适合：大量改动 + GitHub 路径不可达。代价比 GitHub 多 30 秒，但 100% 稳。

**C. GitHub 镜像加速（不稳定，看缘分）**
```bash
git clone https://ghproxy.cn/https://github.com/owner/repo.git
# 或 hub.gitmirror.com、kgithub.com（这些镜像生命周期短，经常失效）
```
**不推荐做正式流程依赖**——镜像服务说没就没。

### 9.6 升级失败的快速回滚

```bash
# 1. 找上一个能跑的 commit
cd /tmp && git clone "$REPO_URL" $APP-old && cd $APP-old
git log --oneline -10        # 找前一个 commit
git checkout <好的 commit>

# 2. 用同样的 rsync 命令把旧版本同步回 $APP_DIR
# 3. npm ci && npm run build && pm2 restart
```

或者更稳：升级前先 `cp -r /var/www/$APP/app /var/www/$APP/app.bak-$(date +%F)`，挂了直接对调目录名。

### 9.7 升级前最后的本地确认（30 秒）

```bash
# 在本地（已 push 完）跑：
git log --oneline -5                  # 看最近 5 个 commit 是不是想发的
git status -s                         # 应该是空（无未提交改动）
git diff --cached                     # 已 stage 但未 commit 的差异（应该空）
```

---

## 10. 这套 Skill 复用到其它项目

只需改 5 个地方：

1. **项目名**：replace 所有 `nexus` 成你的项目名（小写）
2. **后端入口**：`ecosystem.config.cjs` 的 `script` 字段
3. **迁库脚本**：`deploy.sh` 里 `node src/db/migrate.js`
4. **后端反代前缀**：`nginx.conf.template` 的 `location ~ ^/(api|...)`
5. **.env 必填字段**：`deploy.sh` 校验循环里 + `prod.env.template`

其余文件可以直接抄。

---

> **关键经验**：部署不是单个动作，是一套**幂等可重复的脚本**。第一次手忙脚乱 45 分钟，**第二次 15 分钟**（脚本跑完拉倒），**第十次 5 分钟**（连 SSH 都懒得登）。所以重点是把每一步沉淀到脚本，不是记在脑子里。
