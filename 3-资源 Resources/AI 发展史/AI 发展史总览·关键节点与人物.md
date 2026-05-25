---
title: AI 发展史总览 · 关键节点与人物
tags: [ai, 发展史, 总览, moc, 时间线]
created: 2026-05-23
aliases: [AI 编年史, 人工智能发展史, AI 史]
summary: 从 1842 到 2026,人工智能 180+ 年演进的关键节点、特征表现与关键人物总览
sources:
  - "[[AI 关键人物图谱 · 时间线 × 人物线 × 爱恨情仇]]"
  - "[[LLM 的发展历程 2017—2026]]"
  - "[[Musk、Altman 与美国 AI 巨头的前世今生]]"
  - "[[AGI 与 AI 未来展望]]"
---

# AI 发展史总览 · 关键节点与人物

> [!info] 本文定位
> 这是一份**索引型**总览,把 vault 中已有的 AI 史专题笔记串成一条主线。每个时代给出**特征 / 关键事件 / 关键人物 / 延伸阅读**四块。如需深读某段历史,沿 wikilink 进入即可。

> [!quote] 一句话概括
> AI 史不是技术堆叠史,而是**「机器能否思考」**这一哲学问题被一代代研究者用数学、算力、数据和工程逐步逼近的过程——从图灵纸笔上的猜想,到 2024 年 Hinton/Hassabis 同年摘得诺贝尔奖。

---

## 0. 全景速览

| 维度 | 数据 |
|---|---|
| 时间跨度 | 1842(Lovelace 笔记) → 2026.05(当下) |
| 核心范式更替 | 符号主义 → 联结主义 → 统计学习 → 深度学习 → 大模型 / 智能体 |
| 关键人物数量 | 28 位塑造 AI 历史的核心人物(详见 [[AI 关键人物图谱 · 时间线 × 人物线 × 爱恨情仇]]) |
| 诺贝尔奖得主 | 4 位(2024 物理 + 化学) |
| 两次大寒冬 | 1974–1980、1987–1993 |
| 拐点事件 | 1956 达特茅斯、2012 AlexNet、2017 Transformer、2022.11 ChatGPT |

```
思想准备  →  诞生期  →  寒冬期  →  深度学习革命  →  Transformer  →  GenAI  →  AGI 竞赛
1842-1950  1950-69  1970-99    2000-2016        2017-2021    2022-23   2024-2026+
```

---

## 1. 思想准备期(1842–1950)· 哲学与数学的奠基

> [!example] 时代特征
> AI 尚未作为学科存在,但**关键思想拼图**已被准备好:可计算性、形式逻辑、神经元的数学模型、博弈论。AI 还停留在哲学家与数学家的笔记里。

### 关键事件

| 年份 | 事件 | 意义 |
|---|---|---|
| 1842 | Ada Lovelace 为 Babbage 分析机写注解 | 预言机器可处理符号而非只是数字 |
| 1936 | Alan Turing 提出**通用图灵机** | 所有计算机的理论基础 |
| 1943 | McCulloch & Pitts 提出**人工神经元数学模型** | 联结主义的起点 |
| 1948 | Norbert Wiener 《控制论》出版 | 反馈、自调节的系统观 |
| 1950 | Turing 发表《计算机器与智能》,提出**图灵测试** | 首次把「机器能否思考」当作严肃科学问题 |

### 关键人物

- **Alan Turing(1912–1954)**:AI 理论之父。图灵测试 + 通用图灵机两座基石。
- **Claude Shannon(1916–2001)**:信息论之父,1956 达特茅斯会议出席者。
- **John von Neumann(1903–1957)**:博弈论 + 冯·诺依曼架构,自复制自动机思想。
- **Norbert Wiener(1894–1964)**:控制论奠基,影响了所有后续「智能」定义。

---

## 2. 诞生期(1950–1969)· AI 作为学科正式登场

> [!example] 时代特征
> 1956 年「Artificial Intelligence」一词被发明,AI 成为独立研究领域。这一时期由**符号主义**主导:用形式逻辑和搜索来模拟智能。同时,**联结主义**(神经网络)以感知机的形式短暂登场。两条路线并存,矛盾埋下。

### 关键事件

| 年份 | 事件 | 意义 |
|---|---|---|
| 1956 | 🎯 **达特茅斯会议** | AI 学科正式诞生,McCarthy 命名领域 |
| 1957 | Frank Rosenblatt 发明**感知机 Perceptron** | 第一个可训练神经网络,《纽约时报》称为「能思考的机器」 |
| 1958 | McCarthy 发明 **LISP** 语言 | 此后 30 年 AI 研究的主力语言 |
| 1959 | McCarthy + Minsky 联创 **MIT AI Lab** | 世界上最早的 AI 研究机构 |
| 1966 | Joseph Weizenbaum 写出 **ELIZA** | 第一个聊天机器人,引发「ELIZA 效应」 |
| 1969 | Minsky & Papert 出版《Perceptrons》 | 论证单层感知机无法解 XOR,联结主义被「打入冷宫」 |

### 关键人物

> [!example] 创始先驱四人组
> - **John McCarthy**(1927–2011)· AI 之父 · 命名了这个学科,发明 LISP,创立 MIT AI Lab
> - **Marvin Minsky**(1927–2016)· AI 哲学家 · MIT AI Lab 联创;《Perceptrons》一书中断神经网络研究 20 年——历史上最矛盾的人物之一
> - **Frank Rosenblatt**(1928–1971)· 神经网络殉道者 · 1958 感知机,1971 因船难早逝(43 岁),其工作 2012 后才被充分铭记
> - **Allen Newell + Herbert Simon** · 逻辑理论家(1956)、GPS(1959)· 符号主义最强战将

---

## 3. 寒冬与坚守期(1970–1999)· 黑暗中的火种

> [!example] 时代特征
> 两次 AI 寒冬之间夹着「专家系统」的小高潮和**反向传播**的关键复兴。表面上 AI 资金枯竭、研究者被嘲笑;**实质上,后来引爆深度学习的核心技术(BP、CNN、LSTM)全都在这段时间被发明出来**。

### 关键事件

| 年份 | 事件 | 意义 |
|---|---|---|
| 1969–1980 | ❄️ **第一次 AI 寒冬** | 感知机批判 + Lighthill 报告导致资金撤退 |
| 1980s | 专家系统短暂兴起(MYCIN、XCON 等) | 第一次商业化尝试,但脆弱、难维护 |
| 1986 | 🔬 Hinton/Rumelhart/Williams 发表**反向传播** | 多层神经网络可训练,深度学习曙光 |
| 1987–1993 | ❄️ **第二次 AI 寒冬** | 专家系统泡沫破裂,Lisp Machine 公司倒闭 |
| 1989 | Yann LeCun 发明 **LeNet(CNN)** | 用 BP 识别手写邮政编码,现代计算机视觉的基础 |
| 1995 | Vapnik 等人提出 **SVM** | 统计学习派一度压制神经网络 |
| 1997 | IBM **Deep Blue** 击败卡斯帕罗夫 | 棋类 AI 首次超越人类冠军 |
| 1997 | Hochreiter & Schmidhuber 发表 **LSTM** | 序列学习关键技术,RNN 实用化的钥匙 |

### 关键人物(火种保留者)

- **Geoffrey Hinton** · 在寒冬中坚持神经网络研究,后被誉为「深度学习之父」
- **Yann LeCun** · 在贝尔实验室坚持 CNN 研究
- **Yoshua Bengio** · 1990s 神经网络语言模型先驱
- **Jürgen Schmidhuber** · LSTM 共同发明人,长期游离于主流话语之外
- **Vladimir Vapnik** · 统计学习理论 + SVM,是神经网络的「最强对手」
- **Frank Rosenblatt** · 1971 早逝,直到 2012 才被重新铭记 ⚡

> [!quote] Hinton 的坚持
> 「在 1990 到 2010 年的二十年里,没有人相信神经网络。我和 LeCun、Bengio 三个人就是这个领域的全部。」

---

## 4. 深度学习革命(2000–2016)· 联结主义的全面回归

> [!example] 时代特征
> **数据(ImageNet)+ 算力(GPU)+ 算法(深度网络)** 三件齐备,联结主义二十年坚守终于爆发。从识别一只猫到下赢围棋,AI 在感知层面正式超越人类。

### 关键事件

| 年份 | 事件 | 意义 |
|---|---|---|
| 2006 | Hinton 发表 **深度信念网络 DBN** | 深度学习正式崛起,终结第二次 AI 寒冬 |
| 2009 | Fei-Fei Li 发布 **ImageNet** | 120 万张手工标注图片,花 3 年——视觉 AI 的数据基础 |
| 2011 | Andrew Ng + Jeff Dean 在 Google 创立 **Google Brain** | 无监督识别 YouTube 猫脸,深度学习进入工业界 |
| 2012 | ⚡ **AlexNet 赢得 ImageNet 竞赛**,错误率骤降 10% | 深度学习时代全面到来,GPU 训练范式确立 |
| 2014 | Goodfellow 发明 **GAN**;Google 收购 DeepMind | 生成模型奠基;DeepMind 进入 Google 体系 |
| 2015 | 🚀 **OpenAI 成立**(Altman、Musk、Brockman、Sutskever 等联创) | 10 亿美元启动,非营利定位「确保 AGI 造福全人类」 |
| 2016 | **AlphaGo** 击败李世石 | AI 在围棋上超越人类,Demis Hassabis 成全球焦点 |

### 关键人物

> [!example] 🧠 深度学习三巨头(2018 共同获图灵奖)
> - **Geoffrey Hinton**(1947–)· 深度学习之父 · 2024 诺贝尔物理学奖
>   - 立场:已转为最严厉的 AI 危险警告者
>   - 师徒链:Ilya Sutskever 的博士导师
> - **Yann LeCun**(1960–)· CNN 之父 · Meta 首席 AI 科学家
>   - 立场:乐观派,「LLM 不是通向 AGI 的路径」「AI 危险论被严重夸大」
> - **Yoshua Bengio**(1964–)· 神经网络语言模型先驱
>   - 立场:警惕派,「当前 AI 已是存在性威胁」,2023 联署 AI 暂停书
>   - 与 LeCun 同奖、立场相反,被称为「深度学习圈最大的哲学裂痕」

> [!example] ⚙️ 工程突破者
> - **Andrew Ng**(1976–)· AI 最伟大普及者;Google Brain 联创;Coursera 联创;影响 500+ 万人
> - **Fei-Fei Li**(1976–)· AI 教母;ImageNet 主导者;2024 创立 World Labs(空间智能)
> - **Jeff Dean**(1968–)· Google AI 基础架构之父;MapReduce/BigTable/TensorFlow/TPU 的底层设计者
> - **Demis Hassabis**(1976–)· DeepMind CEO · 2024 诺贝尔化学奖
>   - 12 岁国际象棋大师 → 创立 DeepMind(2010)→ AlphaGo → AlphaFold → 诺贝尔奖

> 详细人物档案见:[[AI 关键人物图谱 · 时间线 × 人物线 × 爱恨情仇]]

---

## 5. Transformer 与预训练时代(2017–2021)· 大模型范式建立

> [!example] 时代特征
> **架构统一**:Transformer 取代 RNN/CNN 成为几乎所有 AI 任务的底座。**范式确立**:预训练 + 微调成为主流,「规模定律」被验证。这是后来一切大模型故事的技术起点。

### 关键事件

| 年份 | 事件 | 意义 |
|---|---|---|
| 2017 | 📄 **《Attention Is All You Need》——Transformer 诞生** | Google Brain 8 作者(Vaswani 领衔)· 现代所有 LLM 的基础架构 |
| 2018 | BERT(Google)+ GPT-1(OpenAI);**Hinton/LeCun/Bengio 同获图灵奖** | 预训练语言模型时代开始 |
| 2019 | GPT-2 发布(OpenAI 一度「不敢发布」);微软投资 OpenAI **10 亿美元** | 完成非营利→营利转型 |
| 2020 | **GPT-3**(1750 亿参数)震惊学术界 | Dario Amodei 领导;规模定律被确认;少样本学习 |
| 2021 | 🔬 **AlphaFold 2** 解决蛋白质折叠;**Anthropic 成立** | 50 年科学难题被攻破;Dario Amodei 带 11 人出走,AI 安全路线分裂 |

### 关键人物

> [!example] Transformer 八作者
> Ashish Vaswani 领衔,与 Noam Shazeer、Niki Parmar、Jakob Uszkoreit、Llion Jones、Aidan N. Gomez、Łukasz Kaiser、Illia Polosukhin 共同署名——AI 史上引用最多的论文之一。
> 八人后来几乎全部离开 Google,创立 / 加入 Character.AI、Cohere、Adept、Essential AI 等公司。

> [!example] 🚀 OpenAI 集群(分裂前)
> - **Sam Altman**(1985–)· 从 YC 总裁转型 · OpenAI 商业化总指挥
> - **Elon Musk**(1971–)· 2015 联创,2018 争控制权失败离开
> - **Greg Brockman** · 总裁 · 工程脊梁
> - **Ilya Sutskever**(1985–)· 首席科学家 · Hinton 学生 · AlexNet 共同作者 · GPT 系列灵魂
> - **Dario Amodei**(1983–)· 研究 VP · 主导 GPT-3 + RLHF · 2021 出走创立 Anthropic
> - **Andrej Karpathy**(1986–)· 教育者 · Tesla Autopilot AI 负责人

> [!example] 🛡️ 对齐安全派初登场
> - **Paul Christiano**(1992–)· RLHF 之父 · ChatGPT 友好性的幕后设计者
> - **Jan Leike**(1987–)· Superalignment 联合负责人 · 后来的「吹哨者」

> 详见:[[RLHF 与模型对齐]]、[[向量数据库与 Embedding]]、[[模型微调与 LoRA]]

---

## 6. 生成式 AI 大爆炸(2022–2023)· AI 走向大众

> [!example] 时代特征
> AI 从研究圈、开发者圈,**5 天突破 100 万用户、2 个月破亿**——成为消费级现象。AGI 不再是科幻词汇,投资从十亿级跃升到百亿级,治理与安全冲突首次公开化。

### 关键事件

| 年份月 | 事件 | 意义 |
|---|---|---|
| 2022.04 | **DALL-E 2** 发布 | 文本生成图像进入公众视野 |
| 2022.08 | **Stable Diffusion** 开源 | 图像生成民主化 |
| 2022.11 | 🔥 **ChatGPT 发布** | AI 史的真正拐点,5 天破百万,2 月破亿 |
| 2023.03 | **GPT-4** 发布;Musk 等千人联署暂停 AI;**xAI 注册** | Musk 一边签暂停书一边建 AI 公司,争议爆发 |
| 2023.11 | ⚡ **OpenAI 董事会政变**:Altman 被开除 4 天后重返 | 详见 [[Musk、Altman 与美国 AI 巨头的前世今生]] |

### 关键人物动态

> [!quote] OpenAI 政变 4 天时间轴(2023.11.17–22)
> - **11/17 周五**:Altman 在 APEC 峰会上被告知「你被开除了」
> - **11/18 周六**:500+ 员工联署威胁集体辞职,Brockman 抗议辞职
> - **11/19 周日**:Sutskever 发推:「我为参与此事深感遗憾」——反水
> - **11/22 周三**:Altman 重返,旧董事会被换血,**Altman 权力比以前更大**

> [!example] 💻 算力与平台的崛起
> - **Jensen Huang**(1963–)· NVIDIA CEO · 1993 创立,赌 GPU 通用并行计算 · **2024 峰值市值 3.3 万亿美元**(曾为全球第一)
> - **Mark Zuckerberg**(1984–)· Meta CEO · **LLaMA 开源策略**重塑竞争格局
> - **Sundar Pichai**(1972–)· Google CEO · 2023.02 Bard 演示出错,单日蒸发 1000 亿市值(AI 史上最贵 Demo)

> 详见:[[AI 算力与基础设施]]、[[Musk、Altman 与美国 AI 巨头的前世今生]]

---

## 7. AGI 竞赛与爱恨情仇(2024–2026)· 当下进行时

> [!example] 时代特征
> **三件事同时发生**:
> 1. AI 首次获得诺贝尔奖,被科学共同体正式承认
> 2. 安全派彻底从 OpenAI 出走,行业分裂为「加速派 vs 安全派」两大阵营
> 3. 从「问答 AI」走向「智能体 AI」,从「单模型竞赛」走向「平台 + 算力 + 治理」复合战争

### 关键事件

| 年份月 | 事件 | 意义 |
|---|---|---|
| 2024.05 | Sutskever + Jan Leike 双双辞职 · Superalignment 团队解散 | Leike:「安全文化让位产品」;Sutskever 创立 **SSI**,估值 300 亿 |
| 2024.10 | 🏆 **Hinton 获诺贝尔物理学奖;Hassabis + Jumper 获诺贝尔化学奖** | AI 研究者首次摘诺奖 |
| 2025.02 | Grok 3 发布(20 万 GPU);OpenAI 完成营利化重组;Llama 4 发布(1000 万 token) | 算力军备赛白热化 |
| 2025 | **Agent / 深度研究 / 推理模型** 成为新主战场 | AI 从「回答问题」走向「替人完成任务」 |
| 2026.02 | xAI 并入 SpaceX;World Labs 完成 10 亿美元融资 | Musk 整合 AI + 航天;Fei-Fei Li 空间智能获资本认可 |
| 2026.05.18 | ⚖️ Musk vs Altman 审判:**Musk 败诉,宣布上诉** | 陪审团认定超过 3 年诉讼时效,审判不到 2 小时 |
| 2026.05.19 | 🔥 **Karpathy 加入 Anthropic Claude pre-training 团队** | OpenAI 联创再失一员;主导用 Claude 加速 Claude 自身预训练研究——AI 自举训练新范式 |

### 2024 年的诺贝尔时刻

> [!important] 物理学奖
> **Geoffrey Hinton + John Hopfield**「为通过人工神经网络实现机器学习所做的基础性发现和发明」
> Hinton 领奖感言:**「我希望我的担忧是错误的。」**

> [!important] 化学奖
> **Demis Hassabis + John Jumper**「通过 AlphaFold 解决蛋白质结构预测问题,预测超过 2 亿个蛋白质结构」
> AlphaFold 已加速数以百计药物研发项目,被称为「50 年科学难题的终结」。

---

## 8. 当前格局(2026.05)· 七大阵营

| 阵营 | 核心人物 | 代表模型 / 产品 | 战略定位 | 当前态势 |
|---|---|---|---|---|
| **OpenAI** | Sam Altman | GPT-5.5 / GPT-6 | 商业化 + AGI 竞赛 | 领跑者 |
| **Anthropic** | Dario Amodei | [[3-资源 Resources/AI Digest wiki/模型/模型_Claude_Opus_4.7\|Claude Opus 4.7]] / Sonnet 4.6 | 安全 AI 第一 | 编程 AI #1 |
| **Google DeepMind** | Hassabis / Pichai | Gemini 3.1 Ultra | 科研 + 产品双线 | 份额反弹 |
| **Meta AI** | Zuckerberg | Llama 4(1000 万 token) | 开源民主化 | 开源第一 |
| **xAI(SpaceX 旗下)** | Elon Musk | Grok 4 | 「真相 AI」 | 诉讼上诉中 |
| **NVIDIA** | Jensen Huang | H200 / Blackwell | 算力基础设施垄断 | 所有人都需要它 |
| **SSI** | Ilya Sutskever | (保密) | 纯粹安全超级智能 | 不做产品 · 300 亿估值 |

---

## 9. 五大未解冲突(2026 仍在进行)

> [!warning] 这是 AI 时代最根本的哲学分裂

| # | 冲突 | 一方主张 | 另一方主张 |
|---|---|---|---|
| ⚡ | **速度 vs. 安全** | Altman / Huang / Zuckerberg:加速是必要的,安全在迭代中完善 | Bengio / Leike / Sutskever:必须先理解才能部署 |
| 🔓 | **开源 vs. 闭源** | Zuckerberg:「开源是最好的安全策略」 | Altman:「最危险的模型不应该开源」 |
| 💰 | **商业 vs. 使命** | Altman:高强度算力需要新资本结构 | Musk:OpenAI 偏离非营利初衷,要求归还「非法所得」 |
| 🌏 | **美国 vs. 中国** | 美式领跑论 | DeepSeek 等中国模型实力获得认可,地缘政治重塑 AI 生态 |
| ⚖️ | **监管 vs. 自由** | 欧盟 AI 法案已生效 | 美国监管框架仍在讨论,中国走自己的路 |

---

## 10. 三大「爱恨情仇」剧本

> [!example] #1 · Musk vs. Altman · 从盟友到法庭
> - 2015 共同创办,Musk 捐 1 亿美元
> - 2017 Musk 提议自任 CEO 被拒
> - 2018 Musk 离开董事会,预言「OpenAI 会失败」
> - 2024 Musk 起诉 OpenAI,索回 1800 亿
> - **2026.05.18 Musk 败诉(诉讼超时效),宣布上诉至第 9 巡回法院**
> 
> 本质矛盾:两个控制欲极强的人争夺 AI 史上最重要公司的控制权。Musk 一边说 AI 最危险,一边全力建更强的 AI(xAI / Grok)。

> [!example] #2 · OpenAI 出走潮 · 安全路线决裂
> - **2021 第一波**:Dario Amodei 带 11 人出走,创立 [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic|Anthropic]]
>   - 名单:Dario、Daniela Amodei、Tom Brown(GPT-3 主作者)、Chris Olah、Sam McCandlish……
> - **2024 第二波**:Sutskever + Jan Leike 辞职,Superalignment 团队解散
>   - Sutskever → 创立 SSI(Safe Superintelligence Inc.),不做产品、不接受用户
>   - Leike → 加入 Anthropic,公开批评 OpenAI 安全文化
> 
> 当前格局:Anthropic 已成 OpenAI 在「安全 AI」领域最直接的竞争对手和批评者。

> [!example] #3 · 同门对决 · LeCun vs. Bengio · Hinton 的「叛逃」
> - **LeCun(乐观派)**:「LLM 根本不是通向 AGI 的路径,AI 危险论严重夸大风险」
> - **Bengio(警惕派)**:「当前 AI 已是存在性威胁,需立即建立监管框架」
> - **Hinton 的辞职(2023.05)**:为了能自由警告 AI 危险而离开 Google
>   - 师徒线索:Hinton 的学生 Sutskever 正是他担忧的 AI 能力推进的核心人物
>   - Hinton 80 岁感言:「我认为这是真正的危险,可能是我一生中最重要的事。」

---

## 11. 技术演进主线(2017–2026)· 七层叠加

```
架构创新 → 预训练范式 → 规模扩张 → 通用生成 → 对话交互 → 多模态理解 → 工具+RAG → 智能体执行 → 行业化·可信 AI
```

| 阶段 | 年份 | 关键能力突破 |
|---|---|---|
| 架构奠基 | 2017–2018 | Transformer / BERT / GPT-1 / 预训练 + 微调 |
| 规模扩张 | 2019–2020 | GPT-2 / GPT-3 / 1750 亿参数 / 规模定律 / 零样本 |
| 多模态探索 | 2021–2022 | CLIP / 代码模型 / ChatGPT / 指令微调 / RLHF |
| 生态爆发 | 2023–2024 | GPT-4 / LLaMA / RAG / AI Agent / 长上下文 |
| 智能体化 | 2025–2026 | 推理模型 / 多步骤智能体 / 实时多模态 / 可信 AI |

> 详细技术演进:[[LLM 的发展历程 2017—2026]]、[[第二课：大模型与生成式 AI 原理]]、[[大模型应用完整心智模型 v2]]

---

## 12. 关键人物速查表(28 人)

| 分类 | 人物 | 一句话定位 |
|---|---|---|
| 🏛 创始先驱 | John McCarthy | AI 之父,命名领域 + 发明 LISP |
|  | Marvin Minsky | AI 哲学家,既奠基又中断神经网络 20 年 |
|  | Frank Rosenblatt | 感知机发明者,神经网络殉道者 |
|  | Alan Turing | AI 理论之父,图灵测试 + 通用图灵机 |
| 🧠 三巨头 | Geoffrey Hinton | 深度学习之父,2024 诺奖,AI 危险警告者 |
|  | Yann LeCun | CNN 之父,Meta 首席,乐观派 |
|  | Yoshua Bengio | 神经网络语言模型先驱,警惕派 |
| ⚙️ 工程突破 | Andrew Ng | AI 普及者,Google Brain + Coursera 联创 |
|  | Fei-Fei Li | AI 教母,ImageNet + World Labs |
|  | Jeff Dean | Google AI 基础架构之父 |
|  | Demis Hassabis | DeepMind CEO,2024 诺奖 |
|  | John Jumper | AlphaFold 2 共同负责人,2024 诺奖 |
|  | Ashish Vaswani | Transformer 第一作者 |
| 🚀 OpenAI 集群 | Sam Altman | OpenAI CEO,全球商业化最大推手 |
|  | Elon Musk | 联创已离 / xAI / 诉讼者 |
|  | Greg Brockman | OpenAI 总裁,工程脊梁 |
|  | Ilya Sutskever | 前首席科学家 / SSI 创始人 |
|  | Dario Amodei | Anthropic CEO,出走第一波 |
|  | Daniela Amodei | Anthropic President |
|  | Andrej Karpathy | AI 教育者,Eureka Labs |
| 💻 算力·平台 | Jensen Huang | NVIDIA CEO,3.3 万亿市值 |
|  | Mark Zuckerberg | Meta CEO,开源 LLaMA |
|  | Sundar Pichai | Google CEO,Gemini 主导者 |
|  | Mustafa Suleyman | DeepMind 联创 → 微软 AI CEO |
| 🛡️ 远见·安全 | Ray Kurzweil | 奇点先知,预言 2029 AGI / 2045 奇点 |
|  | Nick Bostrom | 存在风险哲学家,《超级智能》作者 |
|  | Stuart Russell | AI 教科书作者,目标对齐理论 |
|  | Paul Christiano | RLHF 之父,ARC 创始人 |
|  | Jan Leike | AI 安全吹哨者,OpenAI → Anthropic |

> 28 人深度档案见:[[AI 关键人物图谱 · 时间线 × 人物线 × 爱恨情仇]]

---

## 13. 延伸阅读地图

> [!tip] 在 vault 中继续深读

### 大模型与技术演进

- [[LLM 的发展历程 2017—2026]] — 13 张幻灯片版的 LLM 技术编年史
- [[第二课：大模型与生成式 AI 原理]] — 高管视角的大模型机制解释
- [[AGI 与 AI 未来展望]] — AGI 路径与未来展望
- [[大模型应用完整心智模型 v2]] — 应用层完整心智模型

### 关键技术专题

- [[RLHF 与模型对齐]] — ChatGPT 友好性的核心
- [[模型微调与 LoRA]] — 模型定制的工程方法
- [[向量数据库与 Embedding]] — RAG 的底座
- [[Context Engineering 上下文工程]] — 上下文管理工程学
- [[AI 算力与基础设施]] — GPU / 数据中心 / 电力的硬约束

### 巨头与人物

- [[AI 关键人物图谱 · 时间线 × 人物线 × 爱恨情仇]] — 28 人深度档案
- [[Musk、Altman 与美国 AI 巨头的前世今生]] — 美国 AI 巨头竞争史

### 当前 AI 工程实践

- [[AI 编程系统九层模型]] — AI 编程的层次模型
- [[AI Agent 架构与设计模式]] — Agent 系统的架构模式
- [[OpenClaw 与 Hermes Agent｜两种持久化 AI 智能体的范式之争]]

### LLM Wiki 实体库

- [[index|LLMWiki 索引]] — 产品 / 模型 / 人物 / 公司 全实体库
- [[3-资源 Resources/AI Digest wiki/公司/公司_OpenAI]] · [[3-资源 Resources/AI Digest wiki/公司/公司_Anthropic]] · [[3-资源 Resources/AI Digest wiki/公司/公司_Google]] · [[3-资源 Resources/AI Digest wiki/公司/公司_Microsoft]]
- [[3-资源 Resources/AI Digest wiki/人物/人物_Sam_Altman]] · [[3-资源 Resources/AI Digest wiki/人物/人物_Andrej_Karpathy]]

---

## 14. 给学习者的 3 条提醒

> [!note] 1) 不要把 AI 史读成「技术一路向前」
> 它更像**两次寒冬之间夹着的火种**——1986 反向传播、1989 CNN、1997 LSTM 全在寒冬中诞生。坚持研究的人,比追热度的人,最终改变了世界。

> [!note] 2) 关注「人」而不仅是「模型」
> AlexNet 背后是 Hinton + Sutskever + Krizhevsky 三师徒;ChatGPT 背后是 Altman + Sutskever + Christiano 的产品 - 研究 - 对齐三角;OpenAI 分裂背后是 Dario 的 11 人小队。**AI 史的拐点几乎全是「小团队 + 长期主义」推动的**。

> [!note] 3) 当下你正活在「AGI 竞赛期」的中段
> 2026 年的故事还在写——OpenAI 治理结构争议、xAI / SpaceX 并入、SSI 的神秘项目、中国 AI 的复兴、欧盟监管落地——**5 年后回看,2024–2027 可能就是 AI 史的「第六大时代分界点」**。

---

## 📋 元信息

| 字段 | 值 |
|---|---|
| 创建日期 | 2026-05-23 |
| 数据截至 | 2026-05-20(关键人物图谱)/ 2026-05-18(诉讼判决)|
| 主要来源 | vault 内已有的 AI 课程笔记 + LLMWiki |
| 维护建议 | AI 史每 3–6 个月会有新拐点,可在「§7 AGI 竞赛与爱恨情仇」追加 |
| 关联 MOC | [[3-资源 Resources/marx ai学习课程/_INDEX]] |
