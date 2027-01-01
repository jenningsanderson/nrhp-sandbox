---
nrhp_ref: '82002619'
name: Webster City Post Office
state: iowa
county: Hamilton
city: Webster City
address: 801 Willson Ave.
gers_id: 19604a2b-32c2-421c-b4b0-338186578151
status: held
held_reason: "Rectangular footprint lacks documented diagonal NE entrance cut; stage-5 mansard over-steepened vs low lucarne mansard in photos, rear canopy overscaled."
footprint_problem: wrong-shape
lon: -93.81960445
lat: 42.46826150
eave_height_m: 5.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002619.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002619.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002619
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 2.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: wrong-shape
  held_reason: "Rectangular footprint lacks documented diagonal NE entrance cut; mansard too shallow/flat, lucarnes token, diagonal entrance/eagle plaque and rear loading canopy missing."
  review_status: "independent re-judge 2026-12-31 (W2-8 stage-5, did not sculpt); cached NPS Text+Photos viewed, render.png compared; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.81960445
  lat: 42.46826150
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000003a96d28e767457c0b31df8bdf23b45407036678e767457c08d9c853ded3b4540c09d9f3d727457c0215c5c3eed3b45408afd0a3e727457c048ddcebef23b45403a96d28e767457c0b31df8bdf23b4540
  bbox: [-93.8197362, 42.4681775, -93.8194727, 42.4683455]
publishable: false
---

# 82002619 - Webster City Post Office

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

- 1909 Beaux-Arts, James Knox Taylor / Charles E. Atkinson; one-story, square in shape, SW corner Willson Ave & First St, set back both streets; cut-stone walls running bond, stone frieze/cornice/solid railing around Mansard roof, lucarnes in hipped mansard (asphalt, orig. slate), stepped window openings with carved scrolls, main entrance at diagonal cut at NE corner facing intersection with arched eagle plaque (nomination Section 7 via NPS indexed text; pdfhost 503, photos not viewed).

## Match decision

Assumptive nearest 8.0 m NE of outline = exactly the diagonal NE entrance corner; outline 21.8x18.6 m square-ish one-story mass fits, north candidate 1321 m2 rejected as oversize neighbour. Rectangle has no diagonal NE cut, held wrong-shape; anchor unverified. **footprintProblem: wrong-shape** (INDEX_SCHEMA vocabulary).

## Stages

1. Massing/roof per evidence and footprint bounds above.
2. Openings/features: regular repeated sash/storefront bays (no irregular
   overlapping windows), documented entrance/porch/tower features.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.78, 0.74, 0.66, 1], roof [0.32, 0.33, 0.35, 1], accent [0.2, 0.26, 0.32, 1], texture stone;
`baseColorFactor` set from WALL at stage 3 (verified in candidate.gltf).
Eave 5.4 m, total 8.4 m (documented storeys / photo-proportion
substitute; Overture height not trusted where it contradicts storeys).

## Gaps

- Nomination photos not viewed (NPS pdfhost 503); unseen elevations regularised.
- Footprint rectangle lacks documented diagonal NE entrance cut; NPS photos not viewed (pdfhost 503), bay count regularised.

## Same-agent second pass (2026-12-31, not independent)

Verdict **HELD**, mean 3.10 (massing/roof 3.5, openings/bays
3.0, features 3.0, materials/color 3.5, footprint fit 2.5);
footprint_problem: wrong-shape
detail: windows regular and evenly spaced, no over-complication; silhouette
features checked against the textual evidence above only. Independent judge
still owed once NPS photos are reachable.

## Independent judge (2026-12-31, W2-8 retry)

NPS pdfhost recovered on paced retry; Text+Photos cached and **photos viewed** — supersedes 503/not-viewed notes above. Verdict **HELD**, mean 2.90 (massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.5, footprint fit 2.5); footprint_problem: wrong-shape; status: held; publishable: false. Largest discrepancy: Photos/text: one-storey cut-stone block, steep hipped mansard with lucarnes behind stone railing, main entrance on diagonal NE cut with arched eagle plaque, rear loading canopy. Render mansard reads as shallow flat hip, lucarnes tiny, no diagonal entrance or canopy. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

True diagonal NE corner cut (polygon walls, foundation/frieze/cornice/railing bands follow the cut); steep bell mansard with enlarged lucarnes (1.5x1.9 m, all faces) behind solid stone railing, shallow upper hip; diagonal entrance with arched eagle-plaque field, flanking windows and steps; rear south loading canopy on posts with loading door; regular tall sash. Footprint rectangle still lacks the diagonal cut (wrong-shape). Regression: windows regularised, no overlapping/irregular openings; silhouette details checked against cached nomination photos (viewed). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; judge scores above unchanged (stage-3 candidate).

## Independent Re-Judge (stage-5, 2026-12-31, W2-8)

Re-judge did NOT sculpt this building; no sculpt edits made. Cached NPS
Text+Photos (`hidden_files/iowa-2026-12-31/nps-cache/`) viewed/read,
stage-5 `render.png` compared. Verdict **HELD**, mean 2.90
(massing/roof 2.5, openings/bays 3.0, features 3.0,
materials/color 3.5, footprint fit 2.5); pass bar mean >= 3.5,
no category < 3, footprint fit >= 3 — not met. status: held;
footprint_problem: wrong-shape; publishable: false.
Largest discrepancy: Diagonal cut, entrance, lucarnes and rear canopy now present, but render mansard is a tall steep bell roughly equalling wall height, whereas photos show a low mansard with small round lucarnes behind stone railing; dormer boxes protrude where lucarnes should be flush, and loading canopy dominates its elevation.
Fixes: Lower/shallow mansard to photo proportion, replace protruding dormers with flush round lucarnes, shrink canopy; footprint redraw for diagonal corner.
Regression/detail: windows/openings checked for regularity/overlap and
silhouette details (turret/spire, dormers, chimneys, porches, signage)
against text+photos; render wireframe triangulation over glazing not
counted as a geometry defect. Full review in `JUDGE.md`.
