---
type: config-readme
tags:
  - hermes
  - 部署
created: 2026-05-26
---

# Hermes 部署配置 · config/

## 文件

| 文件 | 用途 |
|---|---|
| `deploy.sh` | 一键部署:装 SOUL 软链 + 装 launchd service(跑 `hermes gateway install`) |
| `README.md` | 本文件 |

## 首次部署

```bash
bash "/Users/marx13738460375/Documents/Obsidian Vault/20_Members/marx/hermes-workspace/config/deploy.sh"
```

完成后 `launchctl list | grep hermes` 应该有条目。

## 修改 SOUL 后

vault 内 [[SOUL.md]] 改完不需要重跑 deploy.sh(软链自动跟),但要让运行中的 Hermes 重读:

```bash
hermes gateway restart
```

## 停 / 启 / 卸

```bash
hermes gateway stop                  # 临时停
hermes gateway start                 # 启
hermes gateway restart               # 重启(改 SOUL / config 后)
hermes gateway uninstall             # 卸载 launchd service(SOUL 软链不动)
```

## 故障排查

| 症状 | 怎么查 |
|---|---|
| `hermes gateway status` 显示 not running | `launchctl list | grep hermes` 看 launchd 那边状态;`tail ~/.hermes/logs/agent.log` |
| SOUL 改了但行为没变 | 1) `head -1 ~/.hermes/SOUL.md` 看是不是软链生效  2) `hermes gateway restart` |
| cron job 不 fire | gateway 必须在跑,见上一条 |
| API 401 | `cat ~/.hermes/.env` 看 key 还在不在;去 apiyi 验余额 |

## 安全

- secrets 只在 `~/.hermes/.env`(chmod 600),vault 内不写 key
- SOUL 是软链:vault 是权威源,host 跟改
- launchd plist 由 Hermes 官方生成,在 `~/Library/LaunchAgents/`(具体名字看 `launchctl list | grep hermes`)

## 与 OpenClaw 部署的对比

| 项 | OpenClaw `config/deploy.sh` | Hermes `config/deploy.sh` |
|---|---|---|
| 模式 | 自己写 launchd plist(因为 OC 跑 `openclaw gateway`,要 source secrets) | 走 `hermes gateway install`(Hermes 自带 launchd 安装) |
| Secrets file | 单独的 `~/.openclaw-secrets.env` | 直接用 `~/.hermes/.env`(Hermes 默认就读) |
| SOUL.md | 单独 `cp` 到 OpenClaw 期望路径 | 用软链(本部署的创新)—— vault 改完 host 自动跟 |
| 飞书 plugin | 装 `@openclaw/feishu` | **不装**(不接 IM) |
| cron / heartbeat | 没用 | 是 Hermes 主要功能(配 HEARTBEAT.md) |
| 持久化方式 | launchd LaunchAgent + 自定义 plist | launchd LaunchAgent + 官方 plist |
