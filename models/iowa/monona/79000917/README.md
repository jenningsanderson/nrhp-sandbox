---
nrhp_ref: '79000917'
name: Onawa Public Library
state: iowa
county: Monona
city: Onawa
address: Iowa Ave. and 7th St.
gers_id: 197c2781-64d5-478a-a712-2ade16c32818
status: held
held_reason: "Below bar (mean 2.80): footprint is merged 1,345 m2 mass vs documented 63x43 ft (252 m2) library (footprint fit 1.5); tile hip roof reads same reddish-brown as brick walls and north entrance is not legible in render."
footprint_problem: too-big
lon: -96.09349489
lat: 42.02612704
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000917
quality:
  verdict: HELD
  score: 2.80
  mean: 2.80
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 1.5}
  footprint_fit: 1.5
  footprint_problem: too-big
  held_reason: "Below bar (mean 2.80): footprint is merged 1,345 m2 mass vs documented 63x43 ft (252 m2) library (footprint fit 1.5); tile hip roof reads same reddish-brown as brick walls and north entrance is not legible in render."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31 Iowa W3-13 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.09349489
  lat: 42.02612704
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (iowa-2026-12-31)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000013000000f20baf24f90558c01ed9017c5c034540745df8c1f90558c0b398d87c5c034540df9d21c1f90558c0f28f6390600345402b29c12cfe0558c0b1cee7926003454054a86e2efe0558c073f7393e5a0345408abb3088fe0558c073f7393e5a0345401f7b0789fe0558c0f07a7ab65803454095d97b4cff0558c0f07a7ab658034540bf58294eff0558c0ffca4a9352034540138e6a22fd0558c06b0b749252034540deedd522fd0558c0354069a8510345404a37d3cefa0558c00cc1bba65103454080d767cefa0558c0dc508c87520345406fe877abf80558c04791b586520345404569caa9f80558c097491e995803454097303fdcfa0558c02c09f5995803454097303fdcfa0558c049ee55d059034540bc6b1a25f90558c01f6fa8ce59034540f20baf24f90558c01ed9017c5c034540
  bbox: [-96.0937076, 42.0259293, -96.0933022, 42.0263847]
publishable: false
---

# 79000917 - Onawa Public Library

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

1916-17 Prairie School library, rectangular 63x43ft, two stories, main floor several feet above grade, south side of Iowa Avenue facing north. Mottled reddish-brown paving brick over reddish Sioux Falls granite random-rubble basement to first-floor sills, white limestone watertable. Wide centre entrance, limestone frame curving up, double door with side/toplights in round-arched frame, suspended canopy, three-step stoop. Corner buttress piers curving from watertable to near second floor. Broad round-arched reading-room windows either side of entrance and along sides, three lights, dark-brown frames, coloured leaded glass. Second-story rectangular windows grouped in twos and threes, limestone sills, heads under widely overhanging eaves. Highly pitched hipped tile roof to a ridge; brick chimney at rear (photo). Photo 5 exterior: hip roof, arched ground windows, grouped upper windows.

## Match decision / footprintProblem

Candidate 197c2781 score 90.0 point-in-footprint but area 1345m2, bbox 33.5x50.3m vs documented 19.2x13.1m (252m2): footprint merges library with large masses to south/east/west (additions/neighbours). Library modelled at documented size in north block against Iowa Ave frontage; merged southern mass not modelled. footprintProblem too-big.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.46, 0.29, 0.23, 1], roof/basement granite [0.56, 0.33, 0.25, 1], accent dark-brown frames/leaded glass [0.15, 0.12, 0.1, 1], trim baseColorFactor patched to limestone [0.93, 0.91, 0.85, 1], texture brick.
Eave 7.4 m, total 10.6 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Exact position within merged footprint inferred from north frontage + NRHP point in north block; merged southern mass identity unmodelled; eave rings omitted; leaded-glass colour not distinguished.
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
| Openings/bays | 2.0 |
| Features | 2.5 |
| Materials/color | 3.0 |
| Footprint fit | 1.5 |
| **Mean** | **2.50** |

Verdict: **HELD** — ships with quality noted, held below bar; stage-5 fix round required, then independent re-judge.
footprint_problem: too-big

Largest discrepancy: Openings are illegible in render: broad round-arched reading-room windows and grouped second-story windows fragment into white shards; footprint is a merged 1,345 m2 mass vs documented 63x43 ft (252 m2) library.

Stage-5 fix list:
1. Rebuild all openings as clean regular shapes: broad round-arched three-light windows flanking entrance and on sides, second-story windows grouped in twos/threes under eaves, no shard/fragment geometry.
2. Make centre entrance legible: white limestone curving frame, round-arched double door with side/toplights, suspended canopy, three-step stoop.
3. Soften corner buttress piers (curving profile watertable to near second floor) and strengthen limestone watertable over granite-rubble basement.
4. Footprint: keep too-big flag; do not model merged southern mass as library; coordinator/mapping task to split footprint.

## Stage-5 fix round (2026-12-31, held pending re-judge)

All openings rebuilt as regular solid panels proud of the walls (stepped tiers for round arches; no fan/shard geometry): broad three-light round-arched reading-room windows flanking the entrance and on both sides, second-story windows grouped in twos with a centre group of three under the eaves, limestone sills. Centre entrance made legible: limestone round-arched frame/toplight, double door proud of the arch panel, sidelights, suspended canopy on hanger rods, three-step stoop (north facade; render viewpoint shows south/east, entrance geometry verified in script). Corner buttress piers rebuilt with stepped/curving profile from watertable to near second floor with limestone caps; limestone watertable strengthened over the reddish granite-rubble basement (basement now red-brown roof material, not dark accent). Outward-normal reference set to building centre — south-face openings/bands previously flipped toward the footprint centroid. Footprint kept `too-big`: merged southern mass still not modelled as library; coordinator/mapping split still owed. Regression/detail: regular bay rhythm, hip roof/chimney retained.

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
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 1.5 |
| **Mean** | **2.80** |

Verdict: **HELD** — status: held; publishable: false.
footprint_problem: too-big

Largest discrepancy: Openings are now clean dark regular panels — broad arched reading-room windows and grouped upper windows no shard fragmentation, buttress piers/watertable/basement and chimney legible — but footprint remains merged 1,345 m2 vs documented 63x43 ft library, modelled only in north block; hip tile roof is same hue as mottled brick so roof/wall separation is weak, and centre limestone entrance/canopy (north) cannot be verified in this south/east render.

Next fixes: Coordinator/mapping split of merged footprint to documented library; differentiate tile roof tone from brick; verify north entrance in a north-facing render. Do not model merged southern mass as library.
