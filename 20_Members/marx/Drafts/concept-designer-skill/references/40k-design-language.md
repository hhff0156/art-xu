---
placeholder_links: true
---

# Warhammer 40K 视觉设计语言 — Concept Designer 工作参考

> 本文档由 research agent 于 2026-05-28 调研产出,作为 `concept-designer` skill 的**核心美学引擎**。
> 来源:John Blanche 访谈 / Games Workshop community 文章 / 派系 codex 艺术调研 / 各 image-model 上实际有效的 prompt 词汇。
> 用法:当用户请求 40k 级 grimdark / gothic sci-fi 视觉时,skill 必读这一篇。

---

## 1. 核心美学支柱 — 什么让一张图"读起来是 40k"

40k **不是**"带骷髅的科幻"。它是一组紧密耦合的关于配色 / 装饰 / 比例 / 材质磨损的决策,合在一起产生社区叫 **grimdark** 的感觉。**少任何一条,图就塌成 Star Wars cosplay 或 generic dark fantasy。**

### 1.1 五条不可妥协

1. **哥特巴洛克强加于科幻之上**。哥特拱、教堂尖塔、飞扶壁、肋拱——但教堂是战舰,滴水兽是 servo-skull。Warhammer Conference 论文叫这套语法 "gothic arches, excessive skulls, layered plate armour, cathedral starships, baroque insignia"。去掉任一项就丢 read。
2. **装饰密度接近 maximalism**。表面**从不**干净。armor 上嵌着 purity seals / High Gothic 字条 / 镀金双头鹰 / 章团徽 / 誓约链 / 杀敌计数刻痕。Aesdes 描述为 "details obsessively applied across all surfaces"。
3. **渺小的比例**。构图习惯性把人形缩到耸立的建筑或战争机器之下。观看者应感到 "the feeling of insignificance that overwhelms you when looking upon such grand designs"。
4. **污秽是 canon,不是 damage**。磨损不是意外——它**就是要点**。泥 / 煤烟 / 锈痕 / 油渍 / 干血 / 焦炭 / 灰烬 / 鸟粪在石头上。塑料般干净的 armor 读起来不对,**即使在 hero figure 上**。
5. **技术宏伟 = 精神腐朽**。标志性悖论:"technological advancement paradoxically signifies spiritual decay"。bolter 是宗教圣物;坦克是移动神龛;战舰内部是教堂中殿。这驱动 gold-and-grime 配色张力。

### 1.2 John Blanche / "Blanchitsu" 轴

John Blanche(GW 美术总监,1986-2023)是**最重要的**单一来源。他的个人风格——"Blanchitsu"——和 grimdark 互换使用,是现代几乎每张 40k 图的上游。

- **影响(他自述)**: 北欧大师——**Rembrandt**(chiaroscuro 和 impasto)/ **Hieronymus Bosch**(怪诞人口和地狱世界),混合 **pulp sci-fi** 和维多利亚反乌托邦。"His paintings feel like a disturbed extension of Rembrandt and Bosch combined with pulp sci-fi"。
- **配色:四色 Zorn 式有限调色板**。*yellow ochre, vermillion, ivory black, flake white*。这是 Blanchitsu 签名——有限 / 大地色 / low-key。大画扩展到 browns / muted reds / dirty creams。关键:**强调黑暗,不庆祝明亮**。
- **题材**: "mutated cultists, spiky armor, tortured religious imagery"——病态 / 草稿感 / 大气 over 干净。
- **方法词**: brutal, grim, industrial, apocalyptic, dystopian, Victorian.
- **绘画反规则**: 图应该看起来"sketchy"——未完成 / 不光滑。可见的底稿和暴露的画布纹路是**特性**。

### 1.3 另外几个必备插画师(每个有独立 lane)

| 艺术家 | 签名 | 何时召唤 |
|---|---|---|
| **Adrian Smith** | 专辑封面级野蛮。极致材质细节。Chaos / daemon / 末日场面尤其强 | 重的题材 / 密集 gore / 近战恐怖 |
| **Karl Kopinski** | 古典油画 / Rembrandt + Caravaggio chiaroscuro / 草稿铅笔 + 绘画感渲染 / 合理 armor / 真实战姿 / 角色为中心 | 命名角色肖像 / 叙事 hero moment / 不是 wide-shot 战场 |
| **Jes Goodwin** | concept-art 清晰度 / "logical armour panels" / "远距离可读的剪影"。定义了 Space Marine 和 Eldar 视觉语法 | 剪影易读重要时——sheet 设计 / profile view |
| **Wayne England** | 强势 graphic / 鲜亮 / 接近印刷海报感性 | 图腾化 / 正面 hero 镜头 |
| **David Gallagher** | "explosive compositions, visceral motion, dense grim storytelling" / 80s-90s "Heavy Metal" 杂志味 | 高动作混乱战场 / 老派 'Eavy Metal 风 |
| **Aleksi Briclot** | 暗 sci-fi/fantasy / 同心螺旋构图 / 中心戏剧光 / 分层数字纹理 | 地狱景封面 / 恶魔显形 / "英雄四周一圈火" 框 |
| **Igor Sid (Sidorenko)** | 现代超细节数字写实 on Astartes / 锐利 ceramite / 电影感 rim-light | 营销级 Primaris / 角色镜头 |

> **Prompt 应用**: 叠两位艺术家引用("by John Blanche and Adrian Smith")**几乎总是**比单一名字出更紧的 grimdark。加一个古典画家(Rembrandt / Bosch / Caravaggio)收紧**媒介**感而不稀释类型。

---

## 2. 派系视觉代码逐个解析

### 2.1 帝国(Imperium of Man)

帝国主配色 = **黑 + 骨色 + 黄铜/金 + 血红 + 羊皮纸奶色**,章团配色叠在上面。横跨所有帝国子派系的统一视觉语法 = **gothic + aquila(双头鹰)+ skull + purity seal**。

**通用帝国 tell**:
- **The Aquila** — 双头鹰,镀金,在胸甲 / 旗帜 / 门 / 剑柄上。
- **Purity seals(纯净印封)** — 羊皮纸或羊膜纸条,High Gothic 字体,**鲜红或深红蜡**盖章 aquila / 骷髅 / 章团徽。它们挂着 / 飘着 / 叠着。它们**到处都是**——armor / 武器 / 载具 / 炮塔 / 甚至 Land Raider。
- **骷髅母题** — 嵌入结构,不只是装饰。骷髅是建筑单位。
- **High Gothic 字体** — 卷轴 / 旗帜 / 船体上仿拉丁伪文字。
- **铁链和誓约蜡** — 可见铁链 / 滴蜡封印。

#### Space Marines(Adeptus Astartes)
- **剪影**: 8 英尺重甲、夸张 pauldron(一个常带章团徽 / 一个带小队角色)、双排气背包、密封头盔(大多 Mk 是骷髅脸格栅)。
- **材质**: ceramite(哑光,损伤是 chip 不是 dent,损伤时呈 "dull leaden grain"——**不要**渲染成光滑塑料)、adamantium 武器刃、镀金胸甲 aquila。
- **章团配色(canon)**: Ultramarines = 深钴蓝 + 金; Blood Angels = 饱和明红 + 金 + 黑; Dark Angels = 深森林/酒瓶绿 + 骨色 + 黑兜帽袍; Space Wolves = 不饱和蓝灰 + 青铜 + 狼皮; Salamanders = 深绿 + 火焰金; Imperial Fists = 明黄 + 黑边; Raven Guard = 近黑带骨色骷髅; Black Templars = 黑 + 骨色 + 十字军字。
- **风化**: 边缘 chip 漆 / bolter 枪口烟痕 / 誓约纸印封悬挂 / 肩膀焦痕。

#### Sisters of Battle(Adepta Sororitas)
- **剪影**: 女战修女 / 黑动力甲 / 戴帽 / 巨大有翼背包 / 虔诚握 bolter。
- **标志**: "行走的祭坛"——armor **完全**糊满 purity seals / 悬挂经文 / 链条 / 香炉 / 蜡烛 / 小神龛 / 鸢尾花。
- **配色**: 亮漆黑 + 骨白罩衣 + 血红边 + 金 filigree。挥火焰枪时火橘色。

#### Imperial Guard(Astra Militarum)
- **剪影**: 人尺寸士兵 / 泥 / flak 甲 / lasgun / 常大衣 / 常 peaked 帽或钢盔。
- **历史参考层**: WWI 战壕(Death Korps of Krieg = 字面 WWI 德军 with 防毒面具); 拿破仑战列步兵(Mordian Iron Guard); 苏联 1942(Vostroyans / Valhallans / Stalingrad-coded regiments); 越战丛林(Catachans = 涂油 Rambo 原型); 殖民骑兵(Attilan Rough Riders)。
- **美学**: "regular people in the trenches against unspeakable horrors"。泥 / 雾 / 冻伤 / 防毒面具 / 刺刀 / 固定灯笼。坦克(Leman Russ / Baneblade)是 WWI/WWII 衍生 + 螺钉上去的教堂装饰。
- **配色**: 兵团特定但永远 low-key:ochre / khaki / field-grey / grey-green / coal-black。

#### Adeptus Mechanicus
- **剪影**: 弓背 / 戴袍 / 多肢。Mechadendrites(触手般 servo-arm)从背冒出。Hood 后的脸换成红光学 / vox-grille / dataspike 植入。
- **配色**: 锈红(canonical Mechanicus / Mars 色)/ 黄铜 / 脏铜 / 油黑铁工 / 白骨义肢 / *余烬橘*齿轮光。
- **图腾**: **半机械骷髅齿轮**(Opus Machina / cog-and-skull)是他们的 aquila。**永远在场**。
- **材质**: 锻铁 / 黄铜管 / 皮带 / 暴露电缆 / 油渍 / 肋骨状软管。看起来像维多利亚 steampunk 嫁给教堂管风琴。

#### Inquisition
- **剪影**: 高度个体——没两个像。常是单个穿重风衣的人形,胸前突出 rosette 吊坠,身后带一群杂牌随从。
- **审判庭 rosette**(三叶 I 形带中心骷髅)是不变常量。
- **配色**: 暗——黑风衣 / 深紫 / 血红 sash / 金 filigree / 烛光昏暗。Blanche 自己最爱的题材。

### 2.2 混沌(Chaos)

混沌分四个神标 + undivided。每个神锁定图腾,**不能**互换。

#### Khorne(血神)
- **符号**: 风格化骷髅(常在 octed star 内,但骷髅是 read)。
- **配色**: **黄铜 + 血红 + 黑 + 古铜色**。黄铜 armor / 鲜湿血 / 焦骨。
- **形态**: 粗野 / 斧与骷髅母题 / 无细腻。Daemon(Bloodletter)红皮 / 角 / 青铜甲。
- **Tell**: 字面骷髅堆在脚下("skulls for the Skull Throne")。黄铜衣领。

#### Tzeentch(变化之主)
- **符号**: 风格化燃烧 / 扭曲之眼。
- **配色**: **亮蓝 + 粉/品红 + 金 + 虹彩紫**。这是**唯一**允许鲜艳变幻颜色的 Chaos 神。
- **形态**: 不对称 / 多臂 / 羽毛 / 火舌 / 卷轴和火焰围绕(Aleksi Briclot 同心螺旋构图是模板)。
- **Tell**: 突变肢体 / armor 上开多余眼 / 火焰即羽毛。

#### Nurgle(瘟神)
- **符号**: 三圆排成三角(生物危害感)——常作 fly-and-trinity。
- **配色**: **腐绿 + 病态奶/骨色 + 锈 + 疖子粉**。绿灰腐烂是核心。
- **形态**: 肿胀 / 膨胀 / 破裂。触手从裂开 armor 涌出。胸口长嘴。铃铛。蝇群。挂在腰带的断头。
- **Death Guard(Nurgle Chaos Marines)**: 曾经纯白绿被腐蚀成 "sickly diseased pallor"。糜烂动力甲与肉融合;溃疡渗腐液;管道从背部 plague tank 漏邪汁。
- **Tell**: 一张不该愉快的脸上**愉快的表情**。Nurgle 有父爱般温暖——塑造 "happy putrefaction"。

#### Slaanesh(放纵之子)
- **符号**: 风格化雌雄合体字形。
- **配色**: **粉彩粉 + 霓虹紫 + 黑 + 铬 + 紫罗兰**,有时全虹彩。
- **形态**: 拉长 / 雌雄同体 / 雕塑感 / 蛇腰 / 爪手。不安的优雅。常戴面具。
- **Tell**: 滑向错误的不自然美。铬和漆,不是泥。

#### Chaos Space Marines(Undivided / 混合)
- 叛教 Astartes 剪影 = Marine 动力甲扭曲成哥特怪诞:多出尖刺 / 角盔 / 剥皮战利品 / 黄铜钉 / 膝盖上雕的恶魔脸 / 链条 / 暴露血肉融合到 ceramite。
- **配色**: **骨色 + 油黑 + 动脉红 + 失光青铜**,加他们神的 accent(如果有标)。Iron Warriors = 黄黑警示条; Word Bearers = 暗红 + 骨色; Night Lords = 午夜蓝 + 闪电 + 骨色; Alpha Legion = 青蓝 + 青铜。

### 2.3 异形(Xenos)

#### Aeldari / Eldar(Craftworld)
- **剪影**: 高挑 / 苗条 / 流畅曲线。空气动力学头盔带高 plume/crest。光滑流动 armor 板——与帝国砖块状 armor 对立。
- **材质**: **wraithbone**——"crystallised psychic energy" 渲染为温暖骨/象牙白,内部微微发光。载具(Falcon / Wave Serpent / Wraithknight)是 wraithbone 船体,看起来更像长出来不像造出来的。
- **Craftworld 配色**: Ulthwé = 黑 + 骨色 + 深红; Alaitoc = 深蓝 + 骨色 + 黄; Iyanden = 骨黄 + 蓝 + 钴; Saim-Hann = 血红 + 白 + 黑; Biel-Tan = 绿 + 白 + 红。
- **Tell**: 胸甲上灵能宝石 / 符文(不是 Gothic,**Eldar 符文**——角状星型字符)/ 细长 splinter/shuriken 武器看起来像首饰。
- **Drukhari(暗灵)**: 同剪影但 **黑皮 + 铬 + 动脉红 + 酸绿**,钩状刀刃 / 剥皮旗帜 / BDSM-coded 折磨美学。

#### Tyranids
- **直接 H.R. Giger 血脉**——甲壳生物机械恐怖。Genestealer 字面上是按 Xenomorph 设计的。
- **剪影**: 弓背 / 多肢 / 镰刀爪 / 棱状外骨骼 / 没两个 bioform 一样但都明显属同 hive。
- **材质**: chitin(暗光泽 carapace)/ 板之间苍白拉伸肉 / 钩状骨刃是身体的一部分。武器是**共生生物体**——bio-plasma / devourer / fleshborer(肠子做的枪)。
- **配色**: Hive Fleet 编码。Leviathan = 骨白 carapace + 紫罗兰肉。Kraken = 蓝 + 骨色。Behemoth = 红 + 骨色。永远是硬 carapace 下温暖粉/紫肉。
- **Tell**: 孢子飘 / 黏液丝 / 世界在他们周围死去——植被枯萎 / 天空淤青。**无机械,无金属**。

#### Necrons
- **直接 埃及木乃伊 + Terminator 融合**。Adamantium 中的法老王装。
- **剪影**: 僵硬人形骨架在机械形态中 / 拉长死亡面具 + 绿光眼眶 / 王/Cryptek 的法老头饰 / 豺/圣甲虫母题。
- **材质**: **活金属(necrodermis)**——失光银/枪铁 + 轻微光泽 + 自我修复。
- **配色**: **枪铁银 + 失光青铜 + 砂石黄 + 酸/病态绿能量**。那种病态绿 gauss-glow 是**THE** Necron read——眼灯 / 武器线圈内部 / 象形蚀刻。
- **建筑**: 棱角金字塔形 tomb / monolith 板 / 象形蚀刻方尖碑。

#### Orks
- **剪影**: 弓背猿身野兽 / 突出下颌带獠牙 / 巨大前臂 / 小腿 / 武装不对称螺到身上。
- **材质/科技**: **破烂废料**。掠夺板 / 不匹配螺栓 / 暴露焊接 / 冒烟引擎 / 链条 / 铆钉 / 巨大尖钉轮。"scrap iron aesthetic"。
- **配色**: **绿皮(越大/越老的 Ork 越亮)+ 部落色**。部落色是教条:Goff = 黑白格; Evil Sunz = 鲜红("red wunz go fasta"); Bad Moons = 黄; Deathskulls = 蓝(运气/掠夺); Snakebites = 土棕/橙; Blood Axes = 暗军绿; Freebooterz = 海盗大杂烩。
- **Tell**: WAAAGH! 字形被粗暴涂在每样东西上。涂上去的加速条纹。锈痕。战损 = Ork 没费心擦的**额外 armor**。

#### T'au Empire
- **故意作为 grimdark 的美学例外**。Tau 是**干净**的——这种干净恰恰是他们在 40k 框里令人不安的部分原因。
- **剪影**: 动漫/机甲——Gundam / Patlabor / Appleseed 是明示灵感。Battlesuit(XV8 Crisis / XV88 Broadside / Riptide)有圆 carapace / 天线 / 单眼传感器 / 顶前装武器。
- **Fire Warrior**: 圆头盔 + 宽松灯笼裤——**Ashigaru(足轻)** 是明示参考。
- **配色**: **Sept 编码**。T'au Sept = 骨白 + 赭 + 暗红。Sa'cea = 暖红橙。Vior'la = 鲜红 + 黑。Bork'an = 深蓝。**关键**: 哑光陶瓷光洁度 / 不风化 / **只轻微擦痕**。
- **Tell**: 圆形 drone 旁边飘 / 表意字符(T'au 字母圆几何) / 蓝色等离子排气孔的脉冲武器。

---

## 3. 构图与光照原理

### 3.1 教堂垂直度
- 相机轻微上仰 / 垂直线主导。
- 高窄框(3:4 / 2:3 竖)常胜过宽屏。
- 一个人形应占下三分之一;天空/建筑填上三分之二。**观看者在下,看上一个巨人**。

### 3.2 旗帜 & 装饰密度
- 垂直旗帜悬挂在十字杆上 / 底部破烂 / 飘扬。它们作为构图垂直加强哥特轴。
- 前景:链条 / 香炉烟 / 悬挂经文印封。
- 中景:hero figure。
- 背景:哥特尖塔 / 教堂中殿 / 冒烟废墟 / hive-city 剪影。

### 3.3 光照 — Blanche / Kopinski / Caravaggio 传承
- **Low-key 戏剧 chiaroscuro**。图像大部分在阴影中;单一主光源塑造人形。
- **Rim / backlight 是 40k 签名**。强单一 backlight(常暖——火 / 日落 / 等离子)给人形剪影,前侧弱得多的 fill(冷——月 / 虚空蓝)。这产生 "warrior emerging from hell" read。
- **物体源光(OSL)**: 发光动力武器 / 等离子线圈 / 眼透镜 / gauss flayer / 恶魔眼投彩光到周围表面。这是 canonical——应用到任何能量武器或眼透镜。
- **体积雾**: 烟 / 香 / 雾 / 灰 / 余烬。光束(god ray)穿过教堂窗或烟。**绝不**干净大气。
- **色温对比**: 暖主光(金/火/血) + 冷环境(蓝黑虚空 / 灰石)。暖冷分裂是通用的。

### 3.4 "controlled chaos" 前景
- 余烬 / 火花 / 飘灰片 / 飞溅血滴定格 / 黄铜弹壳弹出 / 挥动 chainsword 的运动模糊。
- 这些 read 牵引眼睛穿过构图而不真的乱。

### 3.5 材质渲染规则
- **只边缘高光,绝不大面积高光**。动力甲是哑光的,直到你 hit 一个 chip 边缘——然后锐利光从 ceramite 缺口反弹。
- **磨损集中在高频区**。pauldron 边 / kneepad / 武器枪管 / gauntlet 关节。平板中央保持中间色调。
- **分层污垢**: pin-wash 加深每个凹陷 / 棕油 glaze 统一人形 / 选择性锈痕**向下**流过铆钉和螺栓。

---

## 4. 材质 & 纹理语言(使用这些词)

| 材质 | Lore 名 | Read 为 | Prompt 短语 |
|---|---|---|---|
| 陶瓷甲板 | **Ceramite** | 哑光 / chip 不是 dent / 损伤时 "dull leaden grain" | "matte ceramite power armour, edge-chipped, soot-stained" |
| 结构金属 | **Adamantium** | 暗枪铁色,近黑 / 抗刮——用于武器刃 / 载具壳 | "adamantium hull, dark gunmetal, hairline scratches" |
| 工业薄板 | **Plasteel** | 冲压 / 铆接 / 拉丝钢 under 污垢 | "riveted plasteel plating, oil-streaked" |
| Aeldari 建造 | **Wraithbone** | 白象牙 / 微透 / 长出的曲线 | "wraithbone armour, ivory-bone, soft inner glow" |
| Necron 自修复金属 | **Necrodermis / living metal** | 失光银青铜 / 微弱象形蚀刻 / 绿能量缝 | "tarnished necrodermis, glowing emerald glyph-veins" |
| Tyranid 甲壳 | **Chitin** | 光泽暗壳 / 棱状 / 苍白多肉关节 | "ribbed chitinous carapace, glossy black, raw pink flesh joints" |
| 圣纸 | **Parchment / vellum, purity seals** | 奶黄 / 手写 / 红蜡珠 / 磨破边 | "tattered parchment purity seals, red wax aquila stamp, High Gothic script" |
| 圣骨 | **Sanctified bone / saint's relics** | 奶骨色带黄铜镶嵌 / 有时镀金骷髅 | "gilded saint's skull reliquary, brass binding" |
| 镀金光洁度 | **Aquila gold** | 抛光金 filigree 在胸甲上 / 凸起 aquila 翼 | "gilt aquila chestplate, polished gold, embossed double-headed eagle" |
| 大气 | 烟 / 灰 / 香 / 虚空雾 | 体积雾 / 飘余烬 / 灰片 | "drifting ash, incense smoke, ember sparks, volumetric god-rays" |

---

## 5. 业界"魔法词" — 验证过的 prompt 词汇

这些 token 在当前 image model 上**经验性**改善 40k 一致性。**3-5 个一组**叠用,不要全倒。

### 5.1 风格锚短语(放 prompt 开头)
- `grimdark Warhammer 40k oil painting`
- `John Blanche aesthetic`
- `Blanchitsu style`
- `Games Workshop concept art`
- `'Eavy Metal cover art`(GW 自家工作室风)
- `Warhammer 40k codex illustration`
- `Black Library cover art`
- `baroque space gothic`
- `gothic sci-fi cathedral`

⚠️ **重要**: 经实测,GPT-image-2(我们的主力 model)的**安全/版权系统拒绝**这类直接商标名。skill 必须有**商标→描述**翻译层。例如:
- `Warhammer 40k oil painting` → `grimdark gothic science fiction oil painting`
- `John Blanche aesthetic` → `Rembrandt-influenced grimdark pulp sci-fi brushwork, smoky atmospheric oil painting, sketchy underdrawing visible`
- `Space Marine` → `genetically-augmented warrior-knight in heavy ceremonial armor`
- `Adeptus Mechanicus` → `ecclesiastical technocratic order with cybernetic priest-magi`

### 5.2 艺术家叠加短语(经验证组合)
- `art by John Blanche and Adrian Smith`
- `style of Karl Kopinski, oil on canvas`
- `Aleksi Briclot dark fantasy composition`
- `David Gallagher Heavy Metal magazine flavour`
- 桥到古典: `in the style of Rembrandt and Hieronymus Bosch, but Warhammer 40k`

(同上,GPT-image-2 上很多艺术家名会被过滤;用作 fallback 在 Midjourney / SDXL 路径)

### 5.3 大气 / 情绪短语
- `grimdark`, `gritty realism`, `war-torn`, `dystopian`, `apocalyptic`, `industrial decay`
- `desaturated earth-tone palette, yellow ochre vermillion ivory black flake white`(Blanche 字面 Zorn 调色板——作为颜色约束 token 效果好)
- `low-key dramatic chiaroscuro, single backlight, rim light, volumetric god rays`
- `smoke, embers, drifting ash, incense haze`
- `mud, blood, soot, rust streaks`

### 5.4 物体 / 图腾 token
- `ornate adamantium power armour, edge-chipped ceramite, gilt aquila chestplate`
- `tattered purity seals, red wax sigils, High Gothic parchment scripture`
- `oath chains, hanging banners with skull-embroidered icons`
- `gothic spires, flying buttresses, cathedral starship interior`
- `servo-skull drones, censer smoke, candle-lit shrine`

### 5.5 派系锁定短语
- Imperium: `Adeptus Astartes ceramite plate, Ultramarines blue and gold`(或章团)
- Sisters: `Adepta Sororitas, black power armour, fleur-de-lys, devotional candles`
- AdMech: `Adeptus Mechanicus tech-priest, rust-red robes, mechadendrites, cog-and-skull, red optic lenses`
- Chaos: `Heretic Astartes, daemon-fused ceramite, brass bone red, eight-pointed star of Chaos`
- Nurgle: `putrescent green plague armour, distended bloat, fly-swarm, chest mouth, rusted plague-bell`
- Tzeentch: `iridescent blue and magenta, twisting flames, feathered daemon, burning eye sigil`
- Tyranids: `chitinous bio-organic carapace, scything talons, H.R. Giger biomechanical`
- Necrons: `tarnished necrodermis, glowing emerald gauss energy, Egyptian pharaonic glyphs`
- Eldar: `Aeldari wraithbone, smooth flowing armour, aerodynamic crest, jewel-like gemstones`
- Orks: `Ork ramshackle scrap-metal armour, looted plates, red WAAAGH glyph, green skin`
- Tau: `T'au battlesuit, clean ceramic-white plating, Gundam-inspired silhouette, blue pulse glow`

### 5.6 各 model 注意
- **GPT-image / DALL-E 3(我们的 vault-media 主力)**: 响应最好的是**描述性句子**,不是关键词杂烩。开头 `"grimdark gothic science fiction oil painting depicting..."` 然后描述场景。skull/aquila/seal 密度需明说否则它会 undershoot。**避免商标词**。
- **Midjourney v6+**: 关键词堆叠 work。`--style raw` 加艺术家堆。常胜:`Warhammer 40k, grimdark, oil painting, John Blanche, baroque gothic, low-key lighting, volumetric --ar 2:3 --style raw`。
- **SDXL**: 专 LoRA 做大部分工作。社区标 LoRA = *Oldhammer-XL*(90s Blanche/Smith codex 风)、*Astartes/Space-Marine-SDXL-LoRA*(现代 Marine)、*Mechanicum XL*(AdMech) + 各兵团 LoRA。权重 1.0 标准。

---

## 6. 反模式 — 什么杀死 40k read

这些是让 AI 生成的"40k"看起来像 generic sci-fi cosplay 的失败模式。在支持的 model 上加到 negative prompt。

| 反模式 | 为什么错 | 负 prompt token |
|---|---|---|
| **干净光滑全新 armor** | 40k armor 是千年的、风化的、手工修补的。Star Wars 突击兵和 Halo Spartan 看起来这样;Marine 不是 | `clean, glossy, shiny, brand new, polished plastic, factory-fresh` |
| **现代军事写实(Call of Duty)** | 把图推向"战术操作员 with sci-fi gun"而不是"教堂甲中的宗教战士-修道士" | `modern military, tactical, realistic camo, MOLLE webbing, low-vis loadout` |
| **对称平衡构图** | 40k 构图是哥特——垂直 / 不对称 / 旗帜密集。对称读"Star Trek 舰桥" | `symmetric, balanced, centered hero shot, clean composition` |
| **动漫 / 萌系比例** | Marine 是 8 英尺巨块;人类是憔悴而严峻。动漫软化一切。例外:T'au(轻度动漫 by design) | `anime, chibi, cute, soft features, big eyes, manga proportions` |
| **明亮饱和日光** | 40k 生活在黄昏 / 虚空夜 / 火光 / 烛光。开放日光场景压扁一切 | `bright daylight, blue sky, sunlit, cheerful, high-key lighting, vibrant saturated colours` |
| **没有 40k 图腾的通用"剑士"** | 如果你不能从 armor / 旗帜 / 印封 / 武器类型识别派系,那就不是 40k | (正 prompt 修): 明确加 `aquila chestplate, purity seals, chapter sigil` |
| **缺教堂 / 工业背景** | 无特征背景的 Marine read 为 cosplay。他需要哥特尖塔 / 冒烟废墟 / 战壕 | (正): 永远指定环境 |
| **现实世界品牌文字 / 英文字母 on armor** | 标记应该是 High Gothic(伪拉丁)或派系符文,**永远不**可读英文 | `english text, modern lettering, brand logos, real-world insignia` |
| **塑料玩具"miniature on white" 框** | AI 有时生成**figurine**,不是**世界**。除非你想要 GW studio-shot 风,否则避免 | `miniature figure, plastic toy, on display stand, white background, product photography` |
| **骷髅太少** | 实话——40k 视觉密度的骷髅/aquila/印封大约是**感觉合理的 2-3 倍**。Underdoing 它 read generic | (正): 加 `skull motifs, dense ornament, layered iconography` |

---

## 7. 参考线程 & 资源(写进 skill 的 references/)

- [John Blanche — Wikipedia](https://en.wikipedia.org/wiki/John_Blanche)
- [40K Gallery — John Blanche artist page](https://40k.gallery/artist/john-blanche/)
- [What is Blanchitsu? — James of the Empyrean](http://jamesoftheempyrean.blogspot.com/2019/12/what-is-blanchitsu-how-one-art-style-is.html)
- [How to paint Blanchitsu style — Ex Profundis](https://exprofundis.com/paint-blanchitsu-style/)
- [The John Blanche Master Class — Spraygunner](https://spraygunner.com/blogs/info/the-john-blanche-master-class-by-army-painter-grimdark-guide)
- [Skulls, Gothic Futures, and the Weight of Iron — Warhammer Conference](https://warhammer-conference.com/skulls-gothic-futures-and-the-weight-of-iron/)
- [The Grim Darkness of the Far Future — Aesthetics of Design](https://www.aesdes.org/2025/01/22/the-grim-darkness-of-the-far-future-a-look-into-the-aesthetic-of-warhammer-40k/)
- [40K Gallery — Adrian Smith](https://40k.gallery/artist/adrian-smith/)
- [Karl Kopinski — official site](https://karlkopinski.com/gallery-category/games-workshop/)
- [Jes Goodwin profile — Make a Game of That](https://makeagameofthat.wordpress.com/2013/06/26/miniature-giant-shoulders-jes-goodwin/)
- [Power Armour Through the Ages — Warhammer Community](https://www.warhammer-community.com/en-gb/articles/GiwsJS6T/power-armour-through-the-ages/)
- [Civitai — Oldhammer XL LoRA](https://civitai.com/models/281371/oldhammer-xl)
- [Civitai — Mechanicum XL LoRA](https://civitai.com/models/258266/mechanicum-xl)
- [Japan IN SPACE! — eternalhunt blog (Tau influences)](https://eternalhunt.wordpress.com/2013/04/03/japan-in-space-a-look-at-the-new-tau-models/)
- [Space Marine Chapter Colour Schemes — Warhammer Guild](https://warhammerguild.com/painting/all-space-marine-chapter-colours/)

---

## 快速参考速查(直接粘到 prompt)

> **通用 40k 基础 prompt scaffold(GPT-image-2 安全词版)**:
> ```
> grimdark gothic science fiction oil painting depicting [SUBJECT in FACTION colours],
> baroque ornament density approaching maximalism,
> tattered parchment seals with red wax stamps and faux-Latin script,
> gilt double-headed eagle iconography, layered skull motifs as architectural elements,
> weathered chipped ceramic-composite plate armor with battle scoring,
> mud and soot and dried blood and oxidized brass,
> low-key dramatic chiaroscuro with single warm backlight (fire-glow or saint's halo) and cool ambient fill,
> volumetric incense smoke and drifting ember sparks, atmospheric haze,
> towering gothic cathedral spires and flying buttresses in the background,
> ash-grey overcast sky, desaturated yellow-ochre vermillion ivory-black palette,
> dense ornament covering all surfaces, painterly oil-on-canvas brushwork,
> Rembrandt-influenced chiaroscuro, sketchy underdrawing visible in places,
> cathedral scale dwarfing the human figure,
> aspect ratio 2:3 portrait orientation,
> museum-grade illustration quality
> ```
>
> **负 prompt**: `clean, glossy, shiny, polished plastic, factory-fresh, modern military, tactical, bright daylight, blue sky, cheerful, symmetric, anime, chibi, cute, big eyes, english text, modern lettering, brand logos, white background, product photography`

此 scaffold + §5.5 一个派系锁定短语 = 最小可行 40k prompt,可靠跨过 "看起来真的是 40k" 阈值在 GPT-image / MJ v6 / SDXL-with-Oldhammer-LoRA。
