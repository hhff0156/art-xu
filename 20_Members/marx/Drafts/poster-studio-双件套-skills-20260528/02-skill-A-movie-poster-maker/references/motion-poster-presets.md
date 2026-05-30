---
placeholder_links: true
---

# 运动海报预设(5 个)

> 让静态海报"动起来"。AI Motion Poster Generator / Loopa Studio 的核心 UX = **不让用户写自由 prompt,只给 5 个具名预设**。我们在 Seedance 2.0 (`image_to_video`) 上实现同模式。

## 为什么不让自由 prompt

1. **构图敏感**:海报的精心构图(主角左 1/3 + 筹码黄金分割点 + 鬼蓝水洼)很容易被"自由 prompt"破坏——模型理解"slow zoom"可能就缩到主角脸特写,海报感没了
2. **非确定性**:image-to-video 是赌博,固定 prompt 至少能复现差异;自由 prompt 出来一团乱
3. **用户体验**:90% 用户不知道怎么写视频 prompt,选下拉框更省心

## 5 个预设(完整 spec)

### 预设 1:静止呼吸 / Subtle Breathing

**何时用**:
- 心理悬疑 / 文艺片 / 独立片
- 主体是单人脸 close-up
- 想表达"安静里的张力"

**Seedance prompt**(英文,固定):
```
The subject barely moves — only the chest rises and falls in a single slow breath cycle. Background atmosphere remains completely static. Camera holds dead still. Subtle hair micro-movement from ambient air. No camera move, no zoom, no environmental motion. Cinematic 5-second seamless loop.
```

**参数**:
- duration: 5
- resolution: 480p(海报先优先 360-480p,够 social 用)
- ratio: 与原海报一致(2:3 用 `1:1` 或 `4:3` 凑近;真 2:3 Seedance 不原生支持,会自动 letterbox)

---

### 预设 2:轻推近 / Slow Dolly-In

**何时用**:
- 现代都市 / 港风
- 主体在中景或全景
- 想表达"渐入故事"

**Seedance prompt**:
```
Camera slowly dollies forward by 5% over the full 5 seconds, subject and key objects gradually filling more of the frame. Composition stays balanced — no tilt, no pan, no roll. Background parallax barely visible. Subject stays still aside from one subtle breath. 5-second seamless cinematic loop.
```

**参数**:
- duration: 5
- resolution: 480p
- ratio: 16:9 或 2:3

---

### 预设 3:烟雾粒子 / Atmospheric Particles

**何时用**:
- 古装 / 武侠 / 仙侠
- 民国谍战(烟雾感)
- 想表达"江湖气韵 / 神秘氛围"

**Seedance prompt**:
```
The subject remains completely still. Atmospheric haze and fine particles drift slowly across the frame — sodium-light dust, fog wisps, occasional small embers if scene supports it. Camera holds static, no dolly, no zoom. Only the atmosphere moves. Cinematic, low-frequency motion. 5-second seamless loop.
```

**参数**:
- duration: 5
- resolution: 480p
- ratio: 与原海报一致

---

### 预设 4:光斑游移 / Drifting Light

**何时用**:
- 王家卫 / 是枝裕和 / 文艺片
- 主体周围有窗 / 树叶 / 水面
- 想表达"时间流动 / 内心波动"

**Seedance prompt**:
```
Subject stays still. Soft bokeh and lens-flare circles drift slowly across the frame from one edge to the other. Stained-glass or god-ray light spots gently shift on the subject and surrounding surfaces. Camera holds still. The only motion is light — no people move, no objects move. Cinematic dreamy quality. 5-second seamless loop.
```

**参数**:
- duration: 5
- resolution: 480p
- ratio: 与原海报一致

---

### 预设 5:镜头拉远 / Slow Pull-Back Reveal

**何时用**:
- 终极 reveal teaser
- 主体处于巨大场景中(科幻 / 古装宫廷)
- 想表达"渺小 vs 宏大"

**Seedance prompt**:
```
Camera slowly pulls back by 10% over the full 5 seconds, revealing more of the surrounding environment. Subject stays still or barely moves. The reveal emphasizes scale — environment context grows around the subject. No tilt, no pan, no roll. Background parallax very subtle. 5-second seamless cinematic loop.
```

**参数**:
- duration: 5
- resolution: 480p
- ratio: 16:9(横向最显宏大)或 2:3

---

## 调用流程(模型自己)

```
1. 用户说"为这张海报做运动版" 或 "做个 motion poster"
2. 如没指定预设,按调性推荐:
   - 心理悬疑 / 文艺 → 静止呼吸
   - 古装 / 武侠 → 烟雾粒子 / 光斑游移
   - 现代都市 → 轻推近
   - 终极 reveal → 镜头拉远
   反问用户:"建议用'静止呼吸',或者你想要别的预设?"
3. 拿到静态海报 COS URL(从画廊 / 用户给 / 重新生成)
4. 压缩参考图(避免 nginx 413):
   - 下载 URL 到 /tmp
   - longest-side 640, JPEG q=60(Pillow Python 跨平台,见 CLAUDE.md)
   - base64 编码
5. 调 vault-media MCP `image_to_video`:
   - image_base64: 上面编出的
   - prompt: 选中预设的固定英文 prompt
   - duration: 5
   - resolution: 480p
   - ratio: 与原稿尽量一致
6. 等约 30-180s(Seedance 异步)
7. 拿到 mp4 COS URL
8. 回复:
   `<video controls poster="原静态海报URL" src="新视频URL" width="640"></video>`
   ⚠️ **本会话内可以加 poster=,跨会话引用旧视频不要加**(CLAUDE.md §媒体工作流)
9. 追加进 `视频URL.md` 登记表
```

## 多个变体

非确定性是 Seedance 的天性。如果用户对第一稿不满意:
- **不要换预设**(预设是对的,只是这次抽到了不好的随机)
- **用同一预设再生成 1-2 次**,挑最好的

3 次都不满意 → 才换预设或回去检查源图是不是构图本身有问题。

## 预设之外:用户自定义

允许,但**强烈劝阻**自由 prompt。如果用户坚持:
- 把他的中文描述翻成英文
- 加固定后缀 "Subject stays still or barely moves. Cinematic, low-frequency motion. 5-second seamless loop."
- 提示用户:"自由 prompt 出图概率随机性更大,3 次以内能稳定就接受,否则回到 5 预设"

## 与 image-to-video 工作流的硬性约束(CLAUDE.md)

1. 参考图必须压缩(longest 640, JPEG q=60)否则 nginx 413
2. 调用同步阻塞 30-240s,客户端 timeout ≥ 600s
3. 返回 mp4 COS URL,**永久公读**,可直接 `<video src="URL">` 嵌入
4. `poster=` 属性:**仅在本会话内、源图就是本次调用入参时**才加;跨会话引用一律去掉
5. `text_to_video` 永远不加 poster(没有源图)—— 但本 skill 只用 `image_to_video`

## 已知上游限制(2026-05-28 实测)

### Seedance privacy filter — 真人脸特写会被拒

```
error: InputImageSensitiveContentDetected.PrivacyInformation
"The request failed because the input image may contain real person."
```

火山方舟 / Seedance 对**含有逼真真人脸**的图片拒绝生成视频。这是上游策略,我们改不了。

**触发场景**:
- 写实风格(photoreal)单人 close-up / medium close-up
- 主角脸清晰可见,五官清晰

**不触发(可安全做 motion poster)**:
- 风景 / 静物 / 纯环境
- 主角背影 / 远景剪影 / 极远景
- 古装 / 武侠 / 仙侠 / 奇幻 / 动画 stylized 风格
- 物体崇拜级特写(只拍道具 — 筹码 / 跑鞋,人不入镜或只露半身)

**实战建议**:
1. **静态海报**:正常出图(含真人脸 OK,GPT-image-2 没有此过滤)
2. **运动海报**:如果静态海报含真人脸,**单独生成一张运动用源图**:同 brief,但 prompt 改成"subject from behind / silhouette / extreme distance / face obscured by shadow"。这张源图给 Seedance 用。
3. 或:动画 / stylized 类型直接通过(本来就没真人)

写进 web app UI:运动 tab 检测到错误后,自动给用户提示"换张无真人脸或剪影的源图重试"
