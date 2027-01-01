---
nrhp_ref: '96000057'
name: Zitterell, William J. and Hattie J., House
state: iowa
county: Hamilton
city: Webster City
address: 821 Division St.
gers_id: 9105948a-9737-4f69-bb42-d7768274b576
status: held
held_reason: "Assumptive match unverified; stage-5 turret/gazebo/gables improved but rear wing oversized, turret undersized vs photos, bay windows/brackets token."
footprint_problem: unsure-match
lon: -93.82466747
lat: 42.46784039
eave_height_m: 6.9
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000057
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "Assumptive match; turret modelled full-height/oversized vs documented 5 ft second-floor turret behind gazebo porch, four roof gables/cresting missing, rear wing plain oversized."
  review_status: "independent re-judge 2026-12-31 (W2-8 stage-5, did not sculpt); cached NPS Text+Photos viewed, render.png compared; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.82466747
  lat: 42.46784039
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000b000000f3f972b0c87457c0573ecbf3e03b4540a5bbeb6cc87457c099ff46f1e03b454076374f75c87457c029644227df3b45409542c5ddc57457c02331410ddf3b4540dc0830d1c57457c0b05582c5e13b45405f5a796ec67457c0575238cce13b45409afffc63c67457c00234000ae43b4540bebb3a6cc77457c0fc2e1114e43b45400b9e9d67c77457c0a972350de53b4540c963bc9cc87457c061acca19e53b4540f3f972b0c87457c0573ecbf3e03b4540
  bbox: [-93.8247491, 42.4677445, -93.8245738, 42.4679291]
publishable: false
---

# 96000057 - Zitterell, William J. and Hattie J., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **held, HELD**. NPS cache-first: no cached PDFs for this ref and
pdfhost returned 503 (paced attempts 2026-12-31, no 429); evidence below is
from NPS indexed nomination text/captions and labelled substitute summaries.
**Photos not viewed** — do not treat as photo-reviewed.

## Evidence

- 1901 Queen Anne (Free Classic), builder W.J. Zitterell; two-story frame/weatherboard, sandstone foundation, asphalt roof; three porches, balcony, corner tower with conical roof, gazebo-like projection on wrap-around porch, main block hipped roof with four gables; blue-grey with white trim in recent listing description (nomination categories + summaries; pdfhost 503, photos not viewed).

## Match decision

Assumptive nearest 9.7 m south of irregular 14.5x20.4 m / 230 m2 outline; size/irregularity fit a large Queen Anne with porches/tower and published coords fall at its south edge, neighbours smaller/regular. Front taken as south (Division St side, NRHP point side); tower/porch placement inferred, held unsure-match; anchor unverified. **footprintProblem: unsure-match** (INDEX_SCHEMA vocabulary).

## Stages

1. Massing/roof per evidence and footprint bounds above.
2. Openings/features: regular repeated sash/storefront bays (no irregular
   overlapping windows), documented entrance/porch/tower features.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.48, 0.56, 0.62, 1], roof [0.3, 0.31, 0.34, 1], accent [0.22, 0.28, 0.34, 1], texture wood;
`baseColorFactor` set from WALL at stage 3 (verified in candidate.gltf).
Eave 6.9 m, total 11.6 m (documented storeys / photo-proportion
substitute; Overture height not trusted where it contradicts storeys).

## Gaps

- Nomination photos not viewed (NPS pdfhost 503); unseen elevations regularised.
- Assumptive match and inferred tower/porch placement; NPS photos not viewed (pdfhost 503).

## Same-agent second pass (2026-12-31, not independent)

Verdict **HELD**, mean 3.10 (massing/roof 3.5, openings/bays
3.0, features 3.5, materials/color 3.0, footprint fit 2.5);
footprint_problem: unsure-match
detail: windows regular and evenly spaced, no over-complication; silhouette
features checked against the textual evidence above only. Independent judge
still owed once NPS photos are reachable.

## Independent judge (2026-12-31, W2-8 retry)

NPS pdfhost recovered on paced retry; Text+Photos cached and **photos viewed** — supersedes 503/not-viewed notes above. Verdict **HELD**, mean 2.70 (massing/roof 2.5, openings/bays 3.0, features 3.0, materials/color 2.5, footprint fit 2.5); footprint_problem: unsure-match; status: held; publishable: false. Largest discrepancy: Photos/text: steep hip with four main gables+cresting, wrap porch with round gazebo, 5 ft diameter turret protruding from second floor behind gazebo with conical roof. Render has full-height corner tower, detached-looking gazebo drum, flat hip, large blank rear gable wing. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Turret shrunk to documented 5 ft diameter (r0.78 m), second floor only, behind integrated round gazebo porch (round deck, gazebo columns, conical porch roof) on the wrap porch; four large roof gables (S/E/W/N) on steep hip with ridge cresting + finials; gabled entry portico; rear wing reduced and given regular windows on all faces; pale blue-grey weatherboard. Match still assumptive (unsure-match). Regression: windows regularised, no overlapping/irregular openings; silhouette details checked against cached nomination photos (viewed). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; judge scores above unchanged (stage-3 candidate).

## Independent Re-Judge (stage-5, 2026-12-31, W2-8)

Re-judge did NOT sculpt this building; no sculpt edits made. Cached NPS
Text+Photos (`hidden_files/iowa-2026-12-31/nps-cache/`) viewed/read,
stage-5 `render.png` compared. Verdict **HELD**, mean 3.00
(massing/roof 3.0, openings/bays 3.0, features 3.5,
materials/color 3.0, footprint fit 2.5); pass bar mean >= 3.5,
no category < 3, footprint fit >= 3 — not met. status: held;
footprint_problem: unsure-match; publishable: false.
Largest discrepancy: 5 ft second-floor turret behind integrated round gazebo, four gables and cresting now present. Remaining: turret is small/low vs prominent witch's-cap turret in photos, rear gable wing still large and plain, three full-height bay windows and porch brackets/scallops only token, match/orientation still assumptive.
Fixes: Verify match/orientation against footprint/address; enlarge/raise turret with five windows, reduce rear wing, model bay windows and porch detail.
Regression/detail: windows/openings checked for regularity/overlap and
silhouette details (turret/spire, dormers, chimneys, porches, signage)
against text+photos; render wireframe triangulation over glazing not
counted as a geometry defect. Full review in `JUDGE.md`.
