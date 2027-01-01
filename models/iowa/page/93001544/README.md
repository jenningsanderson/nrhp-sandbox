---
nrhp_ref: '93001544'
name: White, W. T. S., House and Carriage House
state: iowa
county: Page
city: Clarinda
address: 400 N. 16th St.
gers_id: b54427af-f341-4c11-929a-af38dc576eda
status: held
held_reason: "Independent re-judge stage-5: house improved (dormers/attic bands/porch detail) but contributing carriage house not modelled; mean below pass bar."
footprint_problem: one-of-several
lon: -95.03825310
lat: 40.74169956
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001544
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: one-of-several
  held_reason: "Independent re-judge stage-5: house improved (dormers/attic bands/porch detail) but contributing carriage house not modelled; mean below pass bar."
  review_status: "independent re-judge (not sculptor), 2026-12-31 stage-5"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.03825310
  lat: 40.74169956
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000bf3b438273c257c07a11b754ef5e44407d7ac78473c257c050acae9eee5e44403edcc47f70c257c04a79ad84ee5e44405b23827170c257c0fb873e69f25e44408f13cbd273c257c0bff9c385f25e4440b38d89de73c257c0cd0f1258ef5e4440bf3b438273c257c07a11b754ef5e4440
  bbox: [-95.038322, 40.741654, -95.038113, 40.741776]
publishable: false
---

# 93001544 - White, W. T. S., House and Carriage House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (fix round = candidate; stage 4 was
the judge gate, no model). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held, HELD** — stage-5 fix applied,
held pending independent re-judge (stage-3 scores below unchanged, not re-scored). Nomination Text+Photos PDFs fetched cache-first, sequentially paced
from NPS pdfhost (no 429), read/viewed; Mapillary not needed.

## Evidence (nomination description read; photos viewed)

- Section 7: 1906, 2-1/2 story wood-frame Colonial Revival/Queen Anne, main block 40x40 ft, clapboard, saddleback/cross-gabled shingled roof, east front porch across entire front on ten Tuscan columns with dentil cornice and brick piers, hipped gable with cameo leaded window above porch, south bay each level with balcony railing, north stained-glass bay, diamond-light second-storey sash, attic window bands, two gabled dormers east slope, two brick chimneys; carriage house west, 2 story 25x30 ft, hipped roof, tin cupola. Photo: white cross-gabled house, columned wrap porch, grouped columns, steep gables.

## Match decision

Assumptive candidate b54427af score 23.8 dist 16.2 m, 225.4 m2; size matches 40x40 ft main + east/west porches + side bays, accepted as house. Carriage house separate. **footprint_problem: one-of-several** (vocab only). Anchor unverified.

## Stages

1. Massing: principal volumes/roof forms per evidence above, rooted in the
   Overture footprint frame (anchor = ring vertex-mean).
2. Openings/features: doors, windows, bays, tower/monitor/porch features.
3. Materials/refinement: bands/cornice/trim, palette below. Judged stage 3, HELD (JUDGE.md).
4. Judge gate (no geometry change). 5. Fix round per JUDGE.md largest discrepancy = candidate, held pending re-judge.

## Palette / heights

Wall [0.93, 0.91, 0.86, 1], roof [0.32, 0.31, 0.3, 1], accent [0.2, 0.24, 0.26, 1], texture clapboard.
Eave 7.6 m, total 11.4 m (documented size / photo proportion).

## Gaps

- Carriage house not modelled (one-of-several); roof intersection simplified to two crossing gables; porch column count grouped as photographed.
- Footprint covers the house only (17.6x13.5 m incl. porches/bays); the contributing 25x30 ft carriage house west on the lot is a separate building not in this outline and is not modelled.

## Same-agent self-review (2026-12-31, sculptor; independent judge owed)

Verdict **HELD**, mean 3.40 (massing/roof 3.5, openings/bays 3.5,
features 3.5, materials/color 3.5, footprint fit 3.0);
footprint_problem: one-of-several; status: held; publishable: false.
Largest discrepancy: Footprint covers the house only (17.6x13.5 m incl. porches/bays); the contributing 25x30 ft carriage house west on the lot is a separate building not in this outline and is not modelled.
Regression/detail: openings kept regular per nomination bay counts; silhouette
features checked against text/photos (no invented spires/statues/signage).

## Stage-5 fix (2026-12-31, per independent JUDGE.md; held pending re-judge)

East-slope dormer pair relocated/enlarged (w=1.5,h=1.95 at east eave; partly occluded in isometric render); cameo replaced by grouped attic sash (3) plus east/south attic window bands; porch dentil cornice, Tuscan capitals, ten columns grouped at corners. Contributing carriage house still not modelled (one-of-several, separate footprint) — held reason stands.

Rebuilt `candidate.gltf` (= `rounds/stage-5.gltf`), re-rendered `render.png`
and visually verified against the judge's largest discrepancy / NPS cache
photos. No new scores claimed; status held, publishable false. NPS cache
only, no Overpass, no index/county files touched.

## Independent Re-Judge — 2026-12-31 stage-5 (not sculptor)

Judge viewed stage-5 `render.png` (candidate = rounds/stage-5.gltf verified),
README evidence, and NPS nomination photo/text from cache
`iowa-2026-12-31/nps-cache/` (cache-first, no fetch, no Overpass).
Pass bar: mean ≥3.5, no category <3, footprint fit ≥3.

- Scores: massing_roof 3.5, openings_bays 3.5, features 3.5, materials_color 3.5, footprint_fit 3.0
- Mean: 3.40
- Verdict: **HELD**; status: held; publishable: false
- footprint_problem: one-of-several
- Held reason: Independent re-judge stage-5: house improved (dormers/attic bands/porch detail) but contributing carriage house not modelled; mean below pass bar.
- Largest discrepancy: Cross-gabled house, grouped-column porch, attic sash/bands read well; east dormer pair still only partly legible in render and 25x30ft carriage house absent.
- Regression/detail: Windows regular/tall, balcony and dentil/Tuscan porch detail present, diamond lights not legible. No invented spire/statue; no regression vs stage-3.
- Review status: independent re-judge (judge was not sculptor)
