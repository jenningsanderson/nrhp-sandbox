---
nrhp_ref: '12000403'
name: Akron Opera House
state: iowa
county: Plymouth
city: Akron
address: 151 Reed St.
gers_id: 73a571bc-d4e9-4c68-b424-eadc414db28c
status: held
held_reason: "Below bar (mean 3.10): footprint covers only SE portion (116.7 m2 vs documented 46x90 ft/384 m2), footprint fit 2.0; west/north common red brick not visible in render (stage-house east wall reads tan) and sign lettering illegible ticks."
footprint_problem: too-small
lon: -96.5599495
lat: 42.83055
eave_height_m: 14.6
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000403
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.0, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: "Below bar (mean 3.10): footprint covers only SE portion (116.7 m2 vs documented 46x90 ft/384 m2), footprint fit 2.0; west/north common red brick not visible in render (stage-house east wall reads tan) and sign lettering illegible ticks."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31 Iowa W3-13 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.5599495
  lat: 42.83055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (iowa-2026-12-31)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000f818ac38d52358c0d17af832516a4540b6db2e34d72358c0d17af832516a4540b6db2e34d72358c08b36c7b94d6a4540f818ac38d52358c08b36c7b94d6a4540f818ac38d52358c0d17af832516a4540
  bbox: [-96.56001, 42.830497, -96.559889, 42.830603]
publishable: false
---

# 12000403 - Akron Opera House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, FOOTPRINTS with gersId/version/outline,
anchor = footprint ring vertex-mean). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here (only this building directory).
Status: **held pending independent judge** — no judge scores yet, none fabricated.
Nomination Text+Photos fetched paced sequentially 2026-12-31 (no 429), cached
in iowa-2026-12-31/nps-cache, read/viewed; Mapillary not used.

## Evidence (nomination Section 7 read; photos viewed)

1905-06 Late 19th/20th Century Revival opera house/commercial block, NW corner Reed and 2nd, rectangular three stories 46x90ft, front height 48ft, flat roof with two-foot corbelled cornice. Street walls south and east tan/pressed brick, west/north common red brick (west later stucco). Round windows, brick quoining, commercial storefronts large glass, cast-iron columns, flat brick arches. First floor two commercial spaces entered from front, storefront entry south and east; grand central staircase/box office. Photos in Text PDF (Photos PDF not digitized): south front six tall second-floor windows, three round third-floor windows, sign band 'Ye Olde Opera House', storefronts; east side tall windows, round windows, fire escape to balcony/second floor, taller blank stage house at north rear.

## Match decision / footprintProblem

Assumptive candidate 73a571bc score 22.5 dist 17.5m area 116.7m2 rectangle 9.9x11.7m vs documented 14.0x27.4m (384m2): footprint covers only SE portion. Modelled at documented size with SE corner on footprint corner, extending north-west toward NRHP point. footprintProblem too-small.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall tan/pressed brick south+east [0.72, 0.6, 0.45, 1], accent common red brick west/north [0.5, 0.27, 0.21, 1], roof/glass/fire-escape dark [0.34, 0.32, 0.3, 1], trim baseColorFactor patched to tan stone [0.85, 0.76, 0.6, 1], texture brick.
Eave 14.6 m, total 16.0 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- West/north red-brick vs tan street walls not distinguished (single wall material); fire escape simplified to platforms/rails; sign lettering not modelled; stage-house height from photo.
- Independent judge still owed; regression/detail pass to be done by judge against nomination/photos.

## Independent Judge

Independent judge (did not sculpt these; prior judge attempt wrote no verdicts),
2026-12-31, Iowa W3-13, agent cbf17f1c-6e8d-44cd-b7c3-661f00c158dd. Scored stage-3 candidate render +
sculpt.py against NPS nomination Text/Photos evidence in README and cache
`iowa-2026-12-31/nps-cache/` (all six Text+Photos already cached; no fetch,
no 429, no Overpass). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Regression/detail pass: checked opening regularity/bay rhythm and silhouette
details (tower/spire/castellation/dormers/fire escape/chimney) against
nomination description and photos; fragmented/shard openings and wrong
silhouette details scored as defects below.

| Category | Score |
|---|---|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.90** |

Verdict: **HELD** — ships with quality noted, held below bar; stage-5 fix round required, then independent re-judge.
footprint_problem: too-small

Largest discrepancy: Footprint covers only SE portion (116.7 m2 vs documented 46x90 ft / 384 m2); model extends NW from footprint corner at documented size. East fire escape renders as a dark blob obscuring tall/round windows; west/north common red brick vs tan street walls not distinguished; sign lettering absent.

Stage-5 fix list:
1. Rebuild east fire escape as open platforms/rails/stair that does not obscure east tall and round windows.
2. Distinguish tan/pressed brick south+east street walls from common red brick west/north (west stucco) and strengthen brick quoining, flat arches, corbelled cornice.
3. Clean storefront glass/cast-iron columns and six tall + three round south windows as regular shapes; sign band lettering only if legible without texture cheating.
4. Footprint: keep too-small; mapping task to extend footprint to full 46x90 ft block including taller north stage house.

## Stage-5 fix round (2026-12-31, held pending re-judge)

East fire escape rebuilt open — edge beams, deck slats, two rails, posts and a stepped open stair flight, no solid deck — so east tall and round windows read through it. Tan/pressed-brick south+east street walls now distinguished from common red brick west/north (red-brick overlay panels on west and north, including taller stage house; west later stucco noted in evidence). Alternating brick quoins at street corners, corbel dentil rows under the two-foot cornice on south/east, flat-arch trim heads/sills on regular rectangular window panels proud of the walls: clean storefront glass with cast-iron columns, six tall second-floor + three round third-floor south windows, east tall/round windows. Sign band now south-front only in dark material with simplified pale lettering ticks (no texture lettering). Footprint kept `too-small` (SE portion only; model at documented 46x90 ft extending NW; mapping task to extend footprint incl. stage house still owed). Regression/detail: regular bays, stage-house silhouette retained.

Saved `rounds/stage-5.gltf` (= `candidate.gltf`), re-rendered `render.png` and visually checked; standalone rebuild verified with `~/.local/bin/uv run python sculpt.py` from the building directory. Status remains **held** pending independent re-judge; judge scores/verdict above unchanged, none fabricated. Only this building directory touched; no index/county README edits.

## Independent Re-Judge — stage 5

Independent re-judge (did not sculpt/fix this building), 2026-12-31, Iowa
W3-13 held. Verified `candidate.gltf` identical to `rounds/stage-5.gltf`
(md5) and `render.png` fresh for stage 5 (re-rendered in-dir only where
stale). Viewed render, README evidence and `sculpt.py`; NPS Text/Photos
cache-first in `iowa-2026-12-31/nps-cache/` (all cached, no fetch, no 429,
no OSM Overpass). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Regression/detail pass: window regularity/bay rhythm (no bowtie/shard
openings counted from render triangulation alone), silhouette details
(spire/castellation/dormers/fire escape/chimney/cross finials) checked
against nomination text/photos.

| Category | Score |
|---|---|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **3.10** |

Verdict: **HELD** — status: held; publishable: false.
footprint_problem: too-small

Largest discrepancy: East fire escape is now open slats/rails/stair and no longer obscures tall windows; six tall + round south windows, storefronts, quoins/cornice and taller stage house are regular and legible, tan street brick correct. Gate failure is SE-only footprint with model extending NW at documented size; red-brick west/north distinction cannot be verified in this south/east render and stage-house side reads tan, sign band lettering is illegible ticks.

Next fixes: Mapping task to extend footprint to full 46x90 ft block incl. stage house; verify red west/north walls in a NW-facing render; keep sign band plain rather than illegible ticks if lettering cannot be legible.
