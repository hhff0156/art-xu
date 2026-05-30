# 把 worker 设为开机自启服务

5+1 机器都是 Windows 11（联想拯救者 7000K 默认），所以主路径走 Windows。Linux 同事走 systemd 兜底。

## Windows 11 (推荐：任务计划程序)

1. `Win+R` → `taskschd.msc`
2. **创建任务**（不是创建基本任务）：
   - **名称**：`ComfyUI-Worker`
   - **触发器**：登录时（或开机时——但建议登录时，因为 NVIDIA 驱动在用户会话里更稳）
   - **操作**：
     - 程序/脚本：`C:\comfyui-worker\start_worker.bat`
     - 起始于：`C:\comfyui-worker\`
   - **设置**：
     - ✅ 允许按需运行
     - ❌ 不要勾"如果任务失败，按以下频率重新启动"——脚本里 ComfyUI 自带 watchdog
3. 测试：右键任务 → 运行
4. 验证：从另一台机器
   ```
   curl http://<this-ip>:8188/queue
   curl http://<this-ip>:8189/health
   ```

### 可选：用 NSSM 包装为真·Windows 服务

```powershell
# 下载 nssm.exe https://nssm.cc/download
nssm install ComfyUI-Worker "C:\comfyui-worker\ComfyUI\.venv\Scripts\python.exe" "C:\comfyui-worker\ComfyUI\main.py --listen 0.0.0.0 --port 8188"
nssm install ComfyUI-Agent  "C:\comfyui-worker\ComfyUI\.venv\Scripts\python.exe" "C:\comfyui-worker\ComfyUI\mcp_agent.py"
nssm set ComfyUI-Worker Start SERVICE_AUTO_START
nssm set ComfyUI-Agent  Start SERVICE_AUTO_START
nssm start ComfyUI-Worker
nssm start ComfyUI-Agent
```

## Linux (systemd)

`/etc/systemd/system/comfyui-worker.service`：

```ini
[Unit]
Description=ComfyUI Worker
After=network.target

[Service]
Type=simple
User=YOUR_USER
WorkingDirectory=/opt/comfyui-worker/ComfyUI
ExecStart=/opt/comfyui-worker/ComfyUI/.venv/bin/python main.py --listen 0.0.0.0 --port 8188
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

`/etc/systemd/system/comfyui-agent.service`：

```ini
[Unit]
Description=ComfyUI MCP Agent (sidecar)
After=network.target

[Service]
Type=simple
User=YOUR_USER
WorkingDirectory=/opt/comfyui-worker/ComfyUI
ExecStart=/opt/comfyui-worker/ComfyUI/.venv/bin/python mcp_agent.py
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now comfyui-worker comfyui-agent
sudo systemctl status comfyui-worker
```

## 防火墙开放

Windows：
```powershell
New-NetFirewallRule -DisplayName "ComfyUI 8188" -Direction Inbound -Protocol TCP -LocalPort 8188 -Action Allow
New-NetFirewallRule -DisplayName "ComfyUI Agent 8189" -Direction Inbound -Protocol TCP -LocalPort 8189 -Action Allow
```

Linux (ufw)：
```bash
sudo ufw allow 8188/tcp
sudo ufw allow 8189/tcp
```

⚠️ 这两个端口**只在 LAN 暴露**，不要做端口映射到公网。MCP 入口 (`:9000`) 才是对内统一入口，外部访问走 MCP 服务 + Bearer 鉴权。

## 健康检查

每台 worker 装好后，从核心机：
```bash
for ip in 51 52 53 54 55; do
  echo "== W$ip =="
  curl -s http://192.168.1.$ip:8188/queue | head -c 200
  echo
  curl -s http://192.168.1.$ip:8189/health
  echo
done
```

5+1 都返回 200 才能开 MCP 服务。
