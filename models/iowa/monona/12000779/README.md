---
nrhp_ref: '12000779'
name: Ingemann Danish Evangelical Lutheran Church and Cemetery
state: iowa
county: Monona
city: Moorhead
address: 32044 Cty. Rd. E54
gers_id: dce1d70a-3ae0-43f1-8450-dc2b543e3daa
status: finished
held_reason: null
footprint_problem: none
lon: -95.92683044
lat: 41.93855915
eave_height_m: 3.4
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000779.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000779.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000779
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31 Iowa W3-13 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.92683044
  lat: 41.93855915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (iowa-2026-12-31)
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000090000003688201851fb57c06c9d13d621f84440bfb3e2c050fb57c07218cc5f21f844408a89175550fb57c066f4482822f84440bf9cd9ae50fb57c05fa7a2c222f84440839b317150fb57c047ef0a3323f844406b2519de51fb57c0a0a4654925f84440d0b9dbf552fb57c0bef15aae23f84440f422c96251fb57c0f59ac35a21f844403688201851fb57c06c9d13d621f84440
  bbox: [-95.9269385, 41.9385179, -95.9267781, 41.9386379]
publishable: true
---

# 12000779 - Ingemann Danish Evangelical Lutheran Church and Cemetery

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

1884 white frame church 36x24ft facing southeast, front-gabled asphalt roof, parged brick foundation, horizontal wood siding, four 1/1 double-hung windows each side. 1904 oversized three-story frame entry tower at front gable: clapboard, steeply pitched four-sided spire flaring at eaves clad in silver-painted metal shingles, round-arched belfry openings with bell and turned balustrade, circular rose windows front and south below belfry, front-gabled entry projection, four-panel double doors, concrete stoop with two steps, single 1/1 windows flanking entry. Brick chimney pierces east roof slope. Cemetery east/southeast not modelled (building only). Photo 1: white tower with rose windows rising over cemetery, nave behind trees.

## Match decision / footprintProblem

Candidate dce1d70a score 37.2 dist 32.8m area 92.2m2 named Ingemann Church, polygon-overlap 1.00; diagonal NW-SE outline matches 36x24ft nave plus SE tower. footprintProblem none.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.94, 0.93, 0.9, 1], roof [0.32, 0.3, 0.28, 1], accent [0.35, 0.42, 0.48, 1], trim baseColorFactor patched in sculpt.py to cool silver-grey [0.8, 0.84, 0.87, 1] (silver-painted metal-shingle spire; writer trim is fixed warm cream), texture clapboard.
Eave 3.4 m, total 12.0 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Tower/nave heights from photo proportion (no heights in nomination); rose-window coloured panes simplified to accent discs; cemetery excluded.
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
| Materials/color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.40** |

Verdict: **HELD** — ships with quality noted, held below bar; stage-5 fix round required, then independent re-judge.
footprint_problem: none

Largest discrepancy: Belfry openings render as a rectangular blue panel, not the round-arched belfry openings with bell/balustrade in the nomination; spire reads warm tan/cream rather than silver-painted metal shingles and is an oversized plain pyramid.

Stage-5 fix list:
1. Rebuild belfry as round-arched openings on front/sides with visible bell and simple turned-balustrade rail; keep rose windows below.
2. Recolour spire to cool silver-grey metal-shingle tone and sharpen flared eaves; check tower/nave height ratio against Photo 1.
3. Verify four regular 1/1 windows per nave side and single 1/1 windows flanking entry render as clean rectangles (regression/detail pass).

## Stage-5 fix round (2026-12-31, held pending re-judge)

Belfry rebuilt as dark round-arched openings (stepped-arch solid panels proud of the wall, no fan/bowtie geometry) on front and both sides — east side meets the nave roof — each with a visible bell and balustrade rail/balusters; rose windows below retained as stepped-disc panels. Spire recoloured from warm tan/cream to cool silver-grey via trim `baseColorFactor` patch in `sculpt.py`, narrowed, with a flared eave skirt; tower/nave proportions retained from Photo 1. All windows/doors rebuilt as regular rectangular box panels proud of the walls: four 1/1 windows per nave side and single 1/1 windows flanking the entry verified in render. Chimney changed from white wall material to dark brick/roof material. Outward-normal reference set to building centre. Regression/detail: bay rhythm unchanged, no irregular openings; silhouette spire/belfry/rose/chimney checked.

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
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.50** |

Verdict: **PASS** — status: finished; publishable: true.
footprint_problem: none

Largest discrepancy: Stage-5 fixes verified in fresh render: belfry is now a dark round-arched opening with visible bell and balustrade (not a blue rectangle), spire is cool silver-grey with flared skirt, rose window below, entry double doors and dark chimney legible; white clapboard/dark nave roof match nomination. Remaining limits: rose reads as a stepped dark disc rather than leaded circular window, spire skirt makes a double-pyramid silhouette, and nave side 1/1 windows are barely verifiable from this head-on diagonal render viewpoint.

Next fixes: Optional polish only: soften spire flare, make rose more circular; no footprint or massing change needed.
