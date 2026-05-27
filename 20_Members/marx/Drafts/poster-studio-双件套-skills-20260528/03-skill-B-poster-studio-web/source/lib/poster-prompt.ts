/**
 * Poster prompt builder.
 *
 * Implements the Ideogram-derived 7-block schema (summary / subject / action /
 * secondary / setting / lighting / framing) + a bilingual genre × director
 * anchor table that resolves to (palette / lighting / visual-anchor / typography).
 *
 * The mental model:
 *   user fills a form (Chinese OK) →
 *   buildPrompt(brief) → returns a final English prompt for GPT-image-2 +
 *   a structured breakdown for the live PromptPreview component.
 *
 * Knowledge source: vault Drafts/02-skill-A-movie-poster-maker/references/.
 * This module is the canonical machine-readable port of those references.
 */

// ---- Genre × Director anchor table -----------------------------------------

export interface DirectorAnchor4Tuple {
  palette: string;
  lighting: string;
  visualAnchor: string;
  typography: string;
}

export const GENRES = [
  "现代心理-赌徒",
  "现代独立-青年焦虑",
  "现代悬疑-审问",
  "现代都市-港夜",
  "现代谍战-逃亡",
  "古装-武侠",
  "古装-宫廷史诗",
  "古装-江南文戏",
  "古装-武侠现代化",
  "古装-黑色奇幻-仙侠",
  "古装-水墨",
  "民国-谍战",
  "民国-文戏",
  "民国-港式黑帮",
  "港风-警匪",
  "港风-市井文戏",
  "港风-喜剧",
  "科幻-硬核",
  "科幻-赛博朋克",
  "奇幻-黑色童话",
  "奇幻-东方神话",
  "恐怖-心理惊悚",
  "爱情-文艺",
  "公路片",
  "独立-作者电影",
  "动画-3D",
  "动画-2D日漫",
  "动画-中国剧场",
] as const;
export type Genre = (typeof GENRES)[number];

export const DIRECTORS = [
  "毕赣 + PTA",
  "是枝裕和 + Lynne Ramsay",
  "伯格曼 + 蔡明亮",
  "王家卫",
  "Villeneuve + Nolan",
  "徐克 + 王家卫",
  "张艺谋",
  "侯孝贤 + 是枝裕和",
  "王家卫 + 杜可风",
  "徐克 + 陈凯歌",
  "张艺谋 + 蔡明亮",
  "王晶 + 徐克",
  "侯孝贤 + 王家卫",
  "王晶 + 杜琪峰",
  "杜琪峰",
  "王家卫 + 陈果",
  "周星驰 + 王晶",
  "Villeneuve",
  "雷德利·斯科特 + 王家卫",
  "蒂姆·伯顿 + 吉尔莫·德尔托罗",
  "Aronofsky + Cronenberg",
  "是枝裕和 + Sofia Coppola",
  "大卫·林奇 + Wim Wenders",
  "Cassavetes + 是枝裕和",
  "Pixar + 宫崎骏",
  "新海诚 + 押井守",
  "上海美影厂 + 不思凡",
  "Wes Anderson",
  "Tarantino",
  "Kurosawa",
] as const;
export type Director = (typeof DIRECTORS)[number];

/**
 * Suggested directors per genre. UI uses this to highlight likely pairings.
 */
export const RECOMMENDED_DIRECTORS: Record<Genre, Director[]> = {
  "现代心理-赌徒": ["毕赣 + PTA"],
  "现代独立-青年焦虑": ["是枝裕和 + Lynne Ramsay"],
  "现代悬疑-审问": ["伯格曼 + 蔡明亮"],
  "现代都市-港夜": ["王家卫"],
  "现代谍战-逃亡": ["Villeneuve + Nolan", "Villeneuve"],
  "古装-武侠": ["徐克 + 王家卫", "张艺谋"],
  "古装-宫廷史诗": ["张艺谋"],
  "古装-江南文戏": ["侯孝贤 + 是枝裕和"],
  "古装-武侠现代化": ["王家卫 + 杜可风"],
  "古装-黑色奇幻-仙侠": ["徐克 + 陈凯歌"],
  "古装-水墨": ["张艺谋 + 蔡明亮"],
  "民国-谍战": ["王晶 + 徐克"],
  "民国-文戏": ["侯孝贤 + 王家卫"],
  "民国-港式黑帮": ["王晶 + 杜琪峰"],
  "港风-警匪": ["杜琪峰"],
  "港风-市井文戏": ["王家卫 + 陈果"],
  "港风-喜剧": ["周星驰 + 王晶"],
  "科幻-硬核": ["Villeneuve + Nolan", "Villeneuve"],
  "科幻-赛博朋克": ["雷德利·斯科特 + 王家卫"],
  "奇幻-黑色童话": ["蒂姆·伯顿 + 吉尔莫·德尔托罗"],
  "奇幻-东方神话": ["徐克 + 陈凯歌"],
  "恐怖-心理惊悚": ["Aronofsky + Cronenberg"],
  "爱情-文艺": ["是枝裕和 + Sofia Coppola"],
  公路片: ["大卫·林奇 + Wim Wenders"],
  "独立-作者电影": ["Cassavetes + 是枝裕和"],
  "动画-3D": ["Pixar + 宫崎骏"],
  "动画-2D日漫": ["新海诚 + 押井守"],
  "动画-中国剧场": ["上海美影厂 + 不思凡"],
};

/**
 * Full 4-tuple table. Keyed by `genre|director` so the same director with
 * different genre gives different palette/lighting (e.g. 王家卫 in
 * 现代都市 vs 古装-武侠现代化).
 */
export const TUPLES: Record<string, DirectorAnchor4Tuple> = {
  "现代心理-赌徒|毕赣 + PTA": {
    palette:
      "warm 3200K sodium amber, deep sapphire blue 2700K (Bi Gan ghost-blue reference), black",
    lighting:
      "color-temperature break — sodium 3200K rim on subject from camera-left, sapphire blue 2700K ambient fill, deep shadows in right third (Paul Thomas Anderson high-contrast reference), no VFX, naturalistic practical lighting only",
    visualAnchor:
      "object-worship close-up of the key item; wet asphalt reflecting both light temperatures; rooftop or 24h convenience store or narrow corridor; one cracked detail on the key item",
    typography: "condensed display gothic for Latin, classical Heiti for Chinese, ample white space, bottom-center placement",
  },
  "现代独立-青年焦虑|是枝裕和 + Lynne Ramsay": {
    palette: "untemperatured white (Ramsay white-that-has-no-temperature), neutral gray, pale gold, cream",
    lighting:
      "flat overcast diffused 5500K daylight, no harsh shadows, no fill light, Showa-era melancholy quietness (Koreeda reference)",
    visualAnchor:
      "object-worship still life of an everyday item (coffee cup / running shoes / school uniform); empty corridor or domestic interior; subject standing or lying still",
    typography: "small clean serif, Japanese-restrained scale, upper-corner or lower-left placement",
  },
  "现代悬疑-审问|伯格曼 + 蔡明亮": {
    palette: "black, white, cool fluorescent green 3500K with green tint, occasional blood red accent",
    lighting:
      "hard fluorescent overhead key from above, deep cast shadows, subject's face split half-bright half-shadow (Bergman reference), no fill on shadow side, claustrophobic single-source",
    visualAnchor:
      "extreme face close-up; infinite corridor or narrow room with vanishing-point perspective; near-monochrome treatment",
    typography: "bold sans-serif title block, upper-center, restrained spacing",
  },
  "现代都市-港夜|王家卫": {
    palette:
      "neon pink, violet, teal, yellow taxi light, saturated 90s nostalgia",
    lighting:
      "hazy neon, intentional 2-color split (warm subject vs cool environment), atmospheric soft focus, color filter haze",
    visualAnchor:
      "street, taxi, stairwell, public phone booth; cigarette in hand; wet pavement reflecting neon; mid-90s Hong Kong",
    typography: "hand-drawn slab serif, dynamic off-center placement, slight rotation",
  },
  "现代谍战-逃亡|Villeneuve + Nolan": {
    palette: "muted ochre, dusty cyan, neutral cool, no warm pop",
    lighting:
      "overcast diffused, cool key + warm rim, IMAX-scale atmospheric haze, sublime quiet (Villeneuve Dune reference)",
    visualAnchor:
      "tiny human figure against monumental architecture or landscape; one geometric monolith dominating frame",
    typography: "brutalist condensed bold, full-width stretched across bottom edge",
  },
  "现代谍战-逃亡|Villeneuve": {
    palette: "muted ochre, dusty cyan, neutral cool, no warm pop",
    lighting:
      "overcast diffused, cool key + warm rim, IMAX-scale atmospheric haze",
    visualAnchor: "tiny figure dwarfed by sublime brutalist environment",
    typography: "brutalist condensed bold full-width",
  },
  "古装-武侠|徐克 + 王家卫": {
    palette: "moonlight silver, dark crimson, mountain mist gray-blue, occasional gold",
    lighting:
      "moonlight 4500K cool key from top-right, atmospheric haze in middle distance, motion-blurred robe/weapon edges, dramatic backlight rim",
    visualAnchor:
      "jianghu warrior mid-leap across rooftop tiles; long sword or whip in arc motion; ink-wash distant mountain silhouette",
    typography: "classical Kaiti or Song-script vertical, ample negative space, left-edge placement",
  },
  "古装-武侠|张艺谋": {
    palette: "blood red, ink black, snow white, gold — bold monochrome",
    lighting:
      "epic high-key sun from doorway, deep red ambient bouncing off lacquered surfaces, monochromatic high-saturation",
    visualAnchor:
      "symmetric heroic stance; sword raised; ranks of attendants in geometric formation",
    typography: "massive brush calligraphy occupying full upper-third",
  },
  "古装-宫廷史诗|张艺谋": {
    palette: "deep crimson, jet black, snow white, gold — bold monochrome",
    lighting:
      "epic high-key, golden top-down sun from massive doorway, god-ray silhouette, deep red ambient bounce",
    visualAnchor:
      "vast symmetrical hall, hundreds of attendants kneeling in formation, towering palace columns",
    typography: "giant Chinese brush calligraphy, full upper-third",
  },
  "古装-江南文戏|侯孝贤 + 是枝裕和": {
    palette: "cream, jade green, dusty blue, blush pink — low saturation pastels",
    lighting:
      "natural overcast 6000K diffused, soft, no shadows, mist filling middle ground, qi-empty-space dominant",
    visualAnchor:
      "Suzhou garden, moon gate, koi pond, distant pavilion in mist; petals drifting; subject small in landscape",
    typography: "Classical Xingkai cursive, small refined upper-left vertical, subtle ink-wash",
  },
  "古装-武侠现代化|王家卫 + 杜可风": {
    palette: "saturated emerald, deep crimson, royal blue, hot yellow — neon-historical重彩",
    lighting:
      "Wong-Christopher-Doyle filter haze, dynamic motion smear, oversaturated 90s-vintage processing",
    visualAnchor:
      "wuxia tavern / oiled paper umbrella / sword + neon-historical mismatch elements",
    typography: "disordered modern calligraphy, off-grid placement",
  },
  "古装-黑色奇幻-仙侠|徐克 + 陈凯歌": {
    palette: "dark crimson, jet black, ghost-blue, fog white, silver",
    lighting:
      "ethereal silver moonlight from above, golden inner-glow from artifact, ground mist (ghost-blue), drifting light spots like fireflies, mystical low-key with selective highlights",
    visualAnchor:
      "immortal or demon-hunter mid-incantation, floating sword or talisman, mythical creature silhouetted",
    typography: "carved-stamp aesthetic, ancient stylized blackletter Chinese, small lower-right",
  },
  "古装-水墨|张艺谋 + 蔡明亮": {
    palette: "ink black, graded gray, paper white, optional single vermilion accent",
    lighting:
      "high-key minimal evenly diffused, ink-wash texture across all surfaces, 60-70% negative space (留白)",
    visualAnchor:
      "tiny calligraphic figure in vast landscape; single brush-stroke river; bamboo or pine cluster",
    typography: "Classical Kaiti or Lishu title with red seal-stamp, upper-right",
  },
  "民国-谍战|王晶 + 徐克": {
    palette: "Republican-era olive ochre, qipao crimson, brass gold, cigarette amber",
    lighting:
      "single tungsten 2900K warm key from below frame, smoke curling, deep shadows occupying half frame, hard rim from bare bulb, intentional grain",
    visualAnchor:
      "qipao or three-piece suit; revolver or pocket watch concealed; 1930s Shanghai bund colonial buildings; ashtray and baijiu glass",
    typography: "Old Shanghai calendar-girl display gothic, gold-edge stroke, upper-left",
  },
  "民国-文戏|侯孝贤 + 王家卫": {
    palette: "moonlight white, pale cream, slate blue, faded plum — low saturation",
    lighting:
      "natural overcast soft 5500K, washed teal/dusty gold tone, Wong-style atmospheric haze, period film grain",
    visualAnchor:
      "shikumen alleyway, hanging laundry, single bicycle, distant rickshaw; scholar in robe at window",
    typography: "Republican-era Song script vertical right edge, small refined",
  },
  "民国-港式黑帮|王晶 + 杜琪峰": {
    palette: "jet black, dark gold, blood red, smoke blue",
    lighting:
      "tungsten + neon mixed lighting, deep cast shadows, dramatic backlight rim, oppressive amber-and-black",
    visualAnchor:
      "twin pistols, long trench coat, qipao, cigarette, alleyway or rooftop",
    typography: "Hong Kong style gold-edged extruded bold black, explosive layout",
  },
  "港风-警匪|杜琪峰": {
    palette: "steel blue, jet black, caution yellow, dark blood red",
    lighting:
      "single hard tungsten 3200K key from side, mirror-flat highlights, deep geometric shadows (To Kei Fung still-noir reference), very cool background ambient",
    visualAnchor:
      "rooftop or empty overpass, twin pistols, severe stance, parked car headlights, no motion blur",
    typography: "Hong Kong gold-edged 3D extruded display bold, upper-third",
  },
  "港风-市井文戏|王家卫 + 陈果": {
    palette: "neon pink, teal, hot yellow, working-class warm tungsten",
    lighting:
      "hazy tungsten + flickering fluorescent mix, oversaturated greens and pinks leaking through window, cigarette smoke catching light beams",
    visualAnchor:
      "1990s Hong Kong public housing flat, narrow kitchen, family photos, CRT TV, weathered hands",
    typography: "handwritten slab serif, slightly tilted lower-left",
  },
  "港风-喜剧|周星驰 + 王晶": {
    palette: "high-saturation primaries, clashing hues, gaudy contrast",
    lighting:
      "flat high-key with hard shadows, paper-doll aesthetic, no subtlety",
    visualAnchor:
      "ensemble mid-shot, exaggerated expressions, prop comedy, sight gags",
    typography: "old-school 3D extruded outline display, explosive layout",
  },
  "科幻-硬核|Villeneuve + Nolan": {
    palette: "monochromatic dust ochre OR cold cyan OR muted teal — single dominant hue only",
    lighting:
      "overcast diffused 6500K daylight from above, IMAX-scale atmospheric haze, soft shadows, sublime quietness",
    visualAnchor:
      "brutalist alien monolith dwarfing tiny human; geometric scale-defying structure dominating 80% of frame",
    typography: "brutalist condensed bold display, full-width along bottom",
  },
  "科幻-硬核|Villeneuve": {
    palette: "single dusty cyan or ochre dominant",
    lighting: "overcast diffused, IMAX haze, soft shadows",
    visualAnchor: "tiny figure vs colossal architecture",
    typography: "brutalist condensed bold full-width bottom",
  },
  "科幻-赛博朋克|雷德利·斯科特 + 王家卫": {
    palette: "neon blue, hot pink, deep violet, jet black, occasional acid yellow",
    lighting:
      "neon + rain + steam, high-density LED pollution, lens flare, motion-blurred passing lights",
    visualAnchor:
      "high-density megacity, flying vehicles, holographic ads in Chinese characters, rain on asphalt",
    typography: "cyber monospace, glitch displacement, scanline overlay",
  },
  "奇幻-黑色童话|蒂姆·伯顿 + 吉尔莫·德尔托罗": {
    palette: "cake pink, sickly green, deep black, silver",
    lighting:
      "high-contrast theatrical, hard rim-light from above, silhouettes, deep shadows",
    visualAnchor:
      "Gothic architecture, ornate puppet-like character, peculiar creature, asymmetric staging",
    typography: "Gothic blackletter or vintage display serif, ornate frame",
  },
  "奇幻-东方神话|徐克 + 陈凯歌": {
    palette: "imperial vermilion, deep black, ghost-blue, antique gold",
    lighting:
      "celestial mist + firelight, drifting light spots, atmospheric particles, low-key with selective highlights",
    visualAnchor:
      "mythical creature, magical weapon, billowing celestial robes; clouds and constellations",
    typography: "ancient stylized blackletter Chinese, carved-stamp aesthetic",
  },
  "恐怖-心理惊悚|Aronofsky + Cronenberg": {
    palette: "sterile white, sickly green 3500K with green tint, deep black, occasional blood red",
    lighting:
      "low-key single light source from above, hard cast shadows, half-face in shadow, uncanny stillness, no graphic injury (restraint)",
    visualAnchor:
      "hospital or domestic bathroom, mirror, IV bag; subject in still pose hinting at off-screen wrongness",
    typography: "Gothic bold black display, slight letter-spacing distress, top-center",
  },
  "爱情-文艺|是枝裕和 + Sofia Coppola": {
    palette: "pale peach, dusty blue, cream, pale gold",
    lighting:
      "golden hour 3500K warm key, lens flare drifting across frame, low contrast, soft focus background",
    visualAnchor:
      "two figures separated by negative space, never touching; flower / letter / camera held",
    typography: "handwritten italic serif, intimate upper-center small",
  },
  公路片: {
    palette: "indigo, magenta, gas-station amber, dust ochre",
    lighting:
      "dusk + mixed sources (warm fluorescent + cool moonlight + headlights catching dust), Lynchian uncanny color clash",
    visualAnchor:
      "endless highway to vanishing point; lone parked car; gas station fluorescent; lone tree silhouette",
    typography: "vintage neon-style 3D outlined display, lower-right small",
  },
  "公路片|大卫·林奇 + Wim Wenders": {
    palette: "indigo, magenta, gas amber, dust ochre",
    lighting:
      "dusk + mixed sources, Lynchian uncanny color clash, headlights catching particles",
    visualAnchor:
      "vanishing point highway, gas station, lone parked car, lone tree silhouette",
    typography: "vintage neon 3D outline lower-right",
  },
  "独立-作者电影|Cassavetes + 是枝裕和": {
    palette: "neutral gray, beige, dust",
    lighting:
      "natural daylight from window, low contrast, no fill, no styling, slight grain, observational",
    visualAnchor:
      "modest domestic interior, real-life clutter, unposed mid-routine pose",
    typography: "minimal small clean sans-serif, lower-left",
  },
  "动画-3D|Pixar + 宫崎骏": {
    palette: "high-saturation bold blocking, sunlit primaries",
    lighting:
      "high-key high-contrast, clean edges, color-script accents, no painterly haze",
    visualAnchor:
      "main character full-body, clear expressive face, landmark setting",
    typography: "rounded sans, large, playful",
  },
  "动画-2D日漫|新海诚 + 押井守": {
    palette: "soft sky blue, pink, warm orange, fresh green",
    lighting:
      "natural daylight + lens flare, cherry-blossom or sunset glow, picture-perfect Japan",
    visualAnchor:
      "character looking up, vast sky with character; train tracks, school rooftop, river bank",
    typography: "Japanese title Heiti or rounded large modern",
  },
  "动画-中国剧场|上海美影厂 + 不思凡": {
    palette: "ink wash + vermilion / jade / cinnabar",
    lighting:
      "flat 2D illustration, paper-cut layered depth, no gradient shading, stylized ink atmosphere",
    visualAnchor:
      "stylized Chinese character with large eyes; bamboo / pavilion / waterfall / lotus; paper-cut motion lines",
    typography: "国风 Kaiti or stylized brush, red seal stamp, vertical right edge",
  },
};

/** Lookup helper with fallback to whichever director the user picked. */
export function resolveTuple(genre: Genre, director: Director): DirectorAnchor4Tuple {
  const key = `${genre}|${director}`;
  if (TUPLES[key]) return TUPLES[key];
  // Fallback: try same genre with the first recommended director
  const recs = RECOMMENDED_DIRECTORS[genre];
  if (recs && recs[0]) {
    const fallbackKey = `${genre}|${recs[0]}`;
    if (TUPLES[fallbackKey]) return TUPLES[fallbackKey];
  }
  // Last resort: cinematic generic
  return {
    palette: "muted cinematic palette, controlled contrast",
    lighting:
      "cinematic key + rim, deliberate contrast, atmospheric depth, no flat fill",
    visualAnchor: "subject and key object framed for poster intent",
    typography: "cinematic condensed display, bottom-center safe zone",
  };
}

// ---- 7-block prompt structure ----------------------------------------------

export interface SevenBlocks {
  summary: string;
  subject: string;
  action: string;
  secondary: string;
  setting: string;
  lighting: string;
  framing: string;
}

export interface BuildBriefInput {
  story_title: string;
  logline: string;
  tagline?: string;
  genre: Genre;
  director_anchor: Director;
  key_object: string;
  setting_hint?: string;       // e.g. "Hong Kong rooftop, 1990s"
  subject_hint?: string;       // e.g. "weathered Asian man late 40s"
  aspect: PosterAspect;
  typography?: {
    title?: string;
    case?: "all-caps" | "title-case" | "mixed";
    named_style?: string;
    placement?: string;
  };
}

export type PosterAspect = "1:1" | "2:3" | "16:9" | "9:16";

export interface AspectSpec {
  size: "1024x1024" | "1024x1536" | "1536x1024";
  description: string;        // for the framing slot
  titlePlacement: string;     // for typography sub-clause
  useCase: string;            // human-readable
  tag: string;                // gallery tag
}

export const ASPECT_SPECS: Record<PosterAspect, AspectSpec> = {
  "1:1": {
    size: "1024x1024",
    description:
      "square framing, medium shot, subject centered, balanced negative space top and bottom",
    titlePlacement: "title at top-center or bottom-center, single line max",
    useCase: "Social square (Instagram / Weibo / WeChat Moments)",
    tag: "1:1-social",
  },
  "2:3": {
    size: "1024x1536",
    description:
      "vertical cinematic one-sheet portrait composition, subject in left or right third, ample lower negative space for title",
    titlePlacement: "bold title positioned at bottom-center safe zone (lower 12% of frame)",
    useCase: "Classic one-sheet movie poster",
    tag: "2:3-one-sheet",
  },
  "16:9": {
    size: "1536x1024",
    description:
      "cinemascope wide landscape composition, subject in right third, environment occupies left two-thirds, plenty of horizontal sky for title overlay",
    titlePlacement: "title positioned at left-third vertical band or across top-third horizontal band",
    useCase: "Streaming banner / hero key visual",
    tag: "16:9-banner",
  },
  "9:16": {
    size: "1024x1536",
    description:
      "vertical mobile portrait composition, subject vertically centered, environment cropped tight on both sides, safe zones at top and bottom for caption overlays",
    titlePlacement: "title at top-third (above subject head), single line",
    useCase: "TikTok / 抖音 / Stories vertical",
    tag: "9:16-story",
  },
};

/**
 * Assemble the final English prompt + structured breakdown.
 */
export function buildPrompt(input: BuildBriefInput): {
  prompt: string;
  blocks: SevenBlocks;
  tuple: DirectorAnchor4Tuple;
  aspect: AspectSpec;
  estimatedTokens: number;
} {
  const tuple = resolveTuple(input.genre, input.director_anchor);
  const aspect = ASPECT_SPECS[input.aspect];

  // ---- Slot 1: summary
  const summary = `${input.story_title} — ${input.logline}`;

  // ---- Slot 2: subject
  const subject =
    input.subject_hint ??
    "the protagonist as suggested by the logline, period-and-genre-accurate clothing, expressive but restrained";

  // ---- Slot 3: action
  const action = inferActionFromLogline(input.logline);

  // ---- Slot 4: secondary — pull from tuple's visualAnchor + key_object
  const secondary = `${input.key_object} treated with object-worship lighting — held in clear focus, narrative weight emphasized. ${tuple.visualAnchor}`;

  // ---- Slot 5: setting
  const setting =
    input.setting_hint ?? deriveSettingFromGenre(input.genre);

  // ---- Slot 6: lighting
  const lighting = `${tuple.lighting}. Palette: ${tuple.palette}.`;

  // ---- Slot 7: framing + typography
  let typoClause = "";
  if (input.typography?.title) {
    const t = input.typography;
    const titleText = t.title!;
    const caseMode = t.case ?? "title-case";
    const namedStyle = t.named_style ?? tuple.typography;
    const placement = t.placement ?? aspect.titlePlacement;
    typoClause = ` Bold ${caseMode === "all-caps" ? "all-caps" : "title-case"} title "${titleText}" rendered in ${namedStyle}, ${placement}.`;
    if (input.tagline) {
      typoClause += ` Below the title, small clean tagline area reserved (Chinese: "${input.tagline}").`;
    }
  } else if (input.tagline) {
    typoClause = ` Reserved small clean tagline area for the line "${input.tagline}".`;
  }
  const framing = `${aspect.description}, deliberate negative space for poster type matter.${typoClause} ${aspect.size.replace("x", "×")} ${input.aspect} aspect.`;

  const blocks: SevenBlocks = {
    summary,
    subject,
    action,
    secondary,
    setting,
    lighting,
    framing,
  };

  // Capitalize first letter of each block, end each block with a period (Ideogram joins via period+space)
  const parts: string[] = [];
  for (const k of Object.keys(blocks) as (keyof SevenBlocks)[]) {
    const v = blocks[k].trim();
    if (!v) continue;
    let s = v[0].toUpperCase() + v.slice(1);
    if (!/[.!?]$/.test(s)) s += ".";
    parts.push(s);
  }
  const prompt = parts.join(" ");
  const estimatedTokens = Math.ceil(prompt.length / 4); // rough heuristic

  return { prompt, blocks, tuple, aspect, estimatedTokens };
}

/** Default action inference based on logline keywords. Best-effort, can be overridden. */
function inferActionFromLogline(logline: string): string {
  const s = logline.toLowerCase();
  if (/jump|leap|fly|跳|飞/.test(logline)) {
    return "frozen mid-leap, robe and accessories billowing, body half-turned to camera";
  }
  if (/fall|drop|落|输|输掉|输出去/.test(logline)) {
    return "frozen at the moment of loss, hand opening, object falling in slow motion, gaze drifting inward";
  }
  if (/run|跑|奔|逃/.test(logline)) {
    return "captured mid-stride, motion blur on the trailing edge of clothing, breath visible";
  }
  if (/wait|stand|站|等|守/.test(logline)) {
    return "standing perfectly still, weight settled on one foot, gaze toward the middle distance";
  }
  if (/love|wait|约会|分手|送/.test(logline) || s.includes("love")) {
    return "two figures held in suspended moment of unspoken connection, never touching, gaze averted";
  }
  if (/kill|fight|刺|杀|打/.test(logline)) {
    return "captured in the instant before action, weapon raised, intent visible in the eyes";
  }
  return "frozen in a single deliberate moment that condenses the story's emotional core, posture telling the viewer everything";
}

/** Default setting derivation when user doesn't provide one. */
function deriveSettingFromGenre(genre: Genre): string {
  if (genre.startsWith("古装")) {
    if (genre.includes("江南")) return "classical Suzhou garden, moon gate, koi pond, distant pavilion in mist";
    if (genre.includes("武侠")) return "traditional Chinese rooftops, distant ink-wash mountains, moonlit fog";
    if (genre.includes("宫廷")) return "vast symmetrical imperial hall, towering palace columns, deep red banners";
    if (genre.includes("水墨")) return "vast ink-wash landscape with graded mountain silhouettes and single brush-stroke river";
    return "period-accurate Tang or Song dynasty interior or landscape";
  }
  if (genre.startsWith("民国")) {
    if (genre.includes("谍战")) return "1930s Shanghai bund colonial architecture, neon Chinese signs in window reflections";
    if (genre.includes("文戏")) return "Old Shanghai shikumen alleyway, hanging laundry, single bicycle, distant rickshaw";
    return "Republican-era Shanghai cityscape with period-accurate details";
  }
  if (genre.startsWith("港风") || genre.includes("港夜")) {
    if (genre.includes("警匪")) return "Hong Kong rooftop or empty highway overpass at 3 AM, distant city lights";
    if (genre.includes("市井")) return "Mid-90s Hong Kong public housing flat, narrow kitchen, family photos";
    return "1990s Hong Kong night street with neon signs and wet asphalt";
  }
  if (genre.startsWith("科幻")) {
    if (genre.includes("赛博朋克")) return "high-density cyberpunk megacity with holographic ads, neon-lit rain";
    return "monumental alien architecture, geometric brutalist monolith, sublime scale";
  }
  if (genre.startsWith("奇幻")) {
    if (genre.includes("东方")) return "floating celestial palace in clouds, mythical creatures silhouetted in mist";
    return "Gothic theatrical interior with ornate set dressing";
  }
  if (genre.includes("恐怖")) return "sterile hospital corridor or domestic bathroom, single overhead fluorescent";
  if (genre.includes("爱情")) return "soft pastel setting — train platform, sunny apartment, golden-hour park";
  if (genre.includes("公路")) return "endless straight highway disappearing into vanishing point, distant motel sign or gas station";
  if (genre.includes("独立") || genre.includes("文戏")) return "modest domestic interior with real-life clutter, ordinary lived-in detail";
  if (genre.includes("动画")) return "stylized animated environment matching the chosen art direction";
  // Default modern
  return "atmospheric urban setting with cinematic depth and period-and-genre appropriate detail";
}

// ---- Motion poster presets --------------------------------------------------

export interface MotionPreset {
  id: string;
  label_zh: string;
  label_en: string;
  prompt_en: string;
  best_for: string;
}

export const MOTION_PRESETS: MotionPreset[] = [
  {
    id: "static-breath",
    label_zh: "静止呼吸",
    label_en: "Subtle Breathing",
    prompt_en:
      "The subject barely moves — only the chest rises and falls in a single slow breath cycle. Background atmosphere remains completely static. Camera holds dead still. Subtle hair micro-movement from ambient air. No camera move, no zoom, no environmental motion. Cinematic 5-second seamless loop.",
    best_for: "心理悬疑 / 文艺片 / 独立片",
  },
  {
    id: "slow-dolly",
    label_zh: "轻推近",
    label_en: "Slow Dolly-In",
    prompt_en:
      "Camera slowly dollies forward by 5% over the full 5 seconds, subject and key objects gradually filling more of the frame. Composition stays balanced — no tilt, no pan, no roll. Background parallax barely visible. Subject stays still aside from one subtle breath. 5-second seamless cinematic loop.",
    best_for: "现代都市 / 港风",
  },
  {
    id: "atmosphere-particles",
    label_zh: "烟雾粒子",
    label_en: "Atmospheric Particles",
    prompt_en:
      "The subject remains completely still. Atmospheric haze and fine particles drift slowly across the frame — sodium-light dust, fog wisps, occasional small embers if scene supports it. Camera holds static, no dolly, no zoom. Only the atmosphere moves. Cinematic, low-frequency motion. 5-second seamless loop.",
    best_for: "古装 / 武侠 / 仙侠 / 民国谍战",
  },
  {
    id: "drifting-light",
    label_zh: "光斑游移",
    label_en: "Drifting Light",
    prompt_en:
      "Subject stays still. Soft bokeh and lens-flare circles drift slowly across the frame from one edge to the other. Stained-glass or god-ray light spots gently shift on the subject and surrounding surfaces. Camera holds still. The only motion is light — no people move, no objects move. Cinematic dreamy quality. 5-second seamless loop.",
    best_for: "王家卫 / 是枝裕和 / 文艺片",
  },
  {
    id: "pull-back-reveal",
    label_zh: "镜头拉远",
    label_en: "Slow Pull-Back Reveal",
    prompt_en:
      "Camera slowly pulls back by 10% over the full 5 seconds, revealing more of the surrounding environment. Subject stays still or barely moves. The reveal emphasizes scale — environment context grows around the subject. No tilt, no pan, no roll. Background parallax very subtle. 5-second seamless cinematic loop.",
    best_for: "终极 reveal teaser / 科幻 / 古装宫廷",
  },
];

export function motionPresetById(id: string): MotionPreset | undefined {
  return MOTION_PRESETS.find((p) => p.id === id);
}
