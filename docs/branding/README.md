# Kogical Skills brand kit

Kogical Skills is a set of Agent Skills for coding agents, published under Kogical: most teach Roblox game development, and some work in any codebase. The mark is an isometric building brick whose stud is a Kogical cog, with a spark beside it. The brick stands for what gets built, the cog for Kogical, and the spark for the agent doing the building.

## Logo
- `logos/svg/kogical-skills-logotype-on-dark.svg`: main logotype, the mark plus "Kogical Skills" in Fraunces Semibold (opsz 72). The caps are centred on the brick.
- `logos/svg/kogical-skills-logotype-on-light.svg`: logotype for light backgrounds. The wordmark turns soot and the spark uses spark-deep so it holds up on white.
- `logos/svg/kogical-skills-mark-on-dark.svg` / `-on-light.svg`: the brick and sparks alone, on a transparent background. The brick has the same colours in both; only the spark changes.
- `logos/svg/kogical-skills-app-icon-square.svg` / `-rounded.svg` / `-squircle.svg`: the mark on soot. Rounded uses the Kogical corner radius (111 on 512); squircle is a true superellipse (n = 5).
- `logos/svg/kogical-skills-mark-small.svg`: compact art for 48 px and below, with a bigger brick and one spark. The favicon is built from it.
- `logos/favicon.ico`: 16, 32 and 48 px.
- Raster exports (PNG marks, icons and logotypes) are not committed; render them from the SVGs at the size you need.
- All text is outlined paths, so no font is needed to render anything. To change a word, outline it from the same fonts at the same size and baseline: the wordmark is Fraunces 600 (opsz 72) at 104 px in the banners, 96 px in the social card and 122 px in the logotype; taglines are JetBrains Mono 500 at 22 px; links are JetBrains Mono 400 at 17 px.

## Banners
1280×400, flat vector: a small build on a studded baseplate, with one brick hovering above its slot. The slot is drawn as a dashed amber outline, with drop guides showing where the brick will land. The agent is shown in the middle of placing it.
- `banners/svg/kogical-skills-banner-links.svg`: tagline plus GitHub and kogical.com links. For the README and the website.
- `banners/svg/kogical-skills-banner-roblox.svg`: tagline, no links or URLs. For Roblox (DevForum, groups), where off-platform links aren't allowed.
- `banners/svg/kogical-skills-banner-clean.svg`: wordmark only, no tagline or links.
- Raster exports are not committed; render them from the SVGs at the size you need.

## Social preview
- `social/svg/kogical-skills-social-preview.svg` → `social/png/kogical-skills-social-preview-1280x640.png`: GitHub's social preview card (Settings → General → Social preview). It shows the same scene with the wordmark, tagline and links.

## Typography (Google Fonts, SIL OFL)
| Role | Family | Weights | Used for |
|---|---|---|---|
| Display | Fraunces (opsz 72, SOFT 0, WONK 0) | 600 | wordmark, headings |
| Body | IBM Plex Sans | 400, 500 | body text |
| Mono | JetBrains Mono | 400, 500 | taglines, links, meta lines |

These are the same families as the Kogical, Charon and Styx kits.

## Colors
oklab is the source of truth; hex is the sRGB equivalent. Warm brick and amber keep this kit apart from Kogical's cobalt and the violet and gold that Charon and Styx share.

| Token | Hex | Role |
|---|---|---|
| soot | `#120e0d` | background, icon field |
| char | `#1e1715` | baseplate, raised panels |
| ash | `#3a2d29` | drafting-grid dots, plate studs, hairlines |
| cream | `#f4ece3` | wordmark on dark |
| ink-soft | `#b9aba2` | links and meta text on dark |
| brick | `#e5533d` | brick left face |
| brick-light | `#ff7d61` | brick top face |
| brick-dark | `#a8351f` | brick right face, stud sides |
| brick-deep | `#5e1c11` | stud bore |
| stud | `#ff9a80` | cog stud top, front-edge highlight |
| coral | `#ffab96` | mono taglines |
| spark | `#ffc53d` | the agent: sparks, ghost slot, drop guides |
| spark-light | `#ffe7a3` | spark core |
| spark-deep | `#e39500` | spark on light backgrounds |

Full values are in `tokens/kogical-skills.css` and `tokens/kogical-skills.json`.

## Rules of thumb
- Light comes from the top left: the top face is lightest, the left face is mid and the right face is darkest. Keep that order on every brick you add.
- Every stud is a cog. Don't use plain round studs on Kogical Skills bricks.
- Amber belongs to the agent: sparks, the ghost slot and the drop guides. Bricks are never amber, and sparks are never brick red.
- No Roblox logos, no Roblox tilted-square shapes, and no Roblox fonts. The tagline is the only place Roblox is named.
- Flat vector, not pixel art. Shapes have no outlines; the only stroke is the dashed amber ghost.
- For anything 48 px or smaller, use `mark-small`.
- Taglines say what the skills do, in plain words. No middle-dot separators, and go easy on em dashes.
