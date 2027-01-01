---
nrhp_ref: '96000518'
name: Schultz Brothers Drug Store
state: iowa
county: Hamilton
city: Williams
address: 116 Main St.
gers_id: baadd165-9e8b-41ed-bb29-7aa74eff2456
status: held
held_reason: "Footprint short of documented 25x80 ft and chamfer orientation unverified (text: west front, SW entrance); south elevation over-windowed vs largely blank photo side."
footprint_problem: wrong-shape
lon: -93.54437485
lat: 42.48867643
eave_height_m: 7.4
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000518
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 2.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: wrong-shape
  held_reason: "Footprint 20.1x6.8 m vs documented 25x80 ft (7.6x24.4 m) corner drug store; chamfered corner entrance, storefront and awnings missing."
  review_status: "independent re-judge 2026-12-31 (W2-8 stage-5, did not sculpt); cached NPS Text+Photos viewed, render.png compared; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.54437485
  lat: 42.48867643
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000005512d907d96257c058e949f48d3e454020724408d96257c089e9e7f28b3e454093af5f0bd56257c05f6a3af18b3e4540c94ff40ad56257c0c32973f38d3e45405512d907d96257c058e949f48d3e4540
  bbox: [-93.5444966, 42.4886457, -93.5442531, 42.4887071]
publishable: false
---

# 96000518 - Schultz Brothers Drug Store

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

- 1901 Late Victorian, E.D. Curtis builder; two-story brick building, commercial space first floor, two apartments second floor (nomination summaries; pdfhost 503, photos not viewed).

## Match decision

Assumptive nearest 11.9 m; outline 20.1x6.8 m / 136 m2 is implausibly shallow for a two-story drug store + two apartments, and a 19.1x15.2 m / 283 m2 candidate sits directly south (12.6 m) which may be the main/rear mass. No reassignment without photo/street evidence: kept index GERS, modelled as footprint, held wrong-shape; anchor unverified. **footprintProblem: wrong-shape** (INDEX_SCHEMA vocabulary).

## Stages

1. Massing/roof per evidence and footprint bounds above.
2. Openings/features: regular repeated sash/storefront bays (no irregular
   overlapping windows), documented entrance/porch/tower features.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.58, 0.36, 0.27, 1], roof [0.31, 0.3, 0.29, 1], accent [0.22, 0.3, 0.36, 1], texture brick;
`baseColorFactor` set from WALL at stage 3 (verified in candidate.gltf).
Eave 7.4 m, total 8.3 m (documented storeys / photo-proportion
substitute; Overture height not trusted where it contradicts storeys).

## Gaps

- Nomination photos not viewed (NPS pdfhost 503); unseen elevations regularised.
- Footprint too shallow for documented use; adjacent larger candidate may be main mass — identity/shape unresolved, NPS photos not viewed (pdfhost 503).

## Same-agent second pass (2026-12-31, not independent)

Verdict **HELD**, mean 2.60 (massing/roof 2.5, openings/bays
3.0, features 2.5, materials/color 3.0, footprint fit 2.0);
footprint_problem: wrong-shape
detail: windows regular and evenly spaced, no over-complication; silhouette
features checked against the textual evidence above only. Independent judge
still owed once NPS photos are reachable.

## Independent judge (2026-12-31, W2-8 retry)

NPS pdfhost recovered on paced retry; Text+Photos cached and **photos viewed** — supersedes 503/not-viewed notes above. Verdict **HELD**, mean 2.70 (massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 2.5); footprint_problem: wrong-shape; status: held; publishable: false. Largest discrepancy: Text gives 25x80 ft two-storey corner building; photos show chamfered corner entrance, striped awnings/storefront, long side elevation with regular upper windows and exterior stair. Render is generic shallow brick slab, no storefront/awning/corner cut, sparse irregular openings. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Adjacent candidate checked in Overture extract: 283 m2 f6f3a53d is 20.0x15.6 m directly south across a ~7 m gap — a separate mass, rejected; current outline bbox 21.3x7.6 m matches documented 25 ft width with narrow east front / long south side. Chamfered SE corner entrance with steps, east+south storefront glazing under striped (alternating accent/trim) awnings incl. chamfer awning, regular upper windows, exterior south stair to upper door, corbelled cornice/parapet following chamfer. Outline short of documented 80 ft length (wrong-shape). Regression: windows regularised, no overlapping/irregular openings; silhouette details checked against cached nomination photos (viewed). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; judge scores above unchanged (stage-3 candidate).

## Independent Re-Judge (stage-5, 2026-12-31, W2-8)

Re-judge did NOT sculpt this building; no sculpt edits made. Cached NPS
Text+Photos (`hidden_files/iowa-2026-12-31/nps-cache/`) viewed/read,
stage-5 `render.png` compared. Verdict **HELD**, mean 3.10
(massing/roof 3.5, openings/bays 2.5, features 3.5,
materials/color 3.5, footprint fit 2.5); pass bar mean >= 3.5,
no category < 3, footprint fit >= 3 — not met. status: held;
footprint_problem: wrong-shape; publishable: false.
Largest discrepancy: Chamfered corner entrance, striped awnings, storefront and exterior stair now present. Remaining: nomination text puts front west with southwest entrance while stage-5 notes a SE chamfer, long south side in photos is largely blank brick with few small upper windows whereas render has regular large windows/storefront rhythm, and outline is short of 80 ft length.
Fixes: Verify orientation/chamfer compass against footprint and text (west front/SW entry), blank/reduce south openings to photo, footprint redraw to 7.6x24.4 m.
Regression/detail: windows/openings checked for regularity/overlap and
silhouette details (turret/spire, dormers, chimneys, porches, signage)
against text+photos; render wireframe triangulation over glazing not
counted as a geometry defect. Full review in `JUDGE.md`.
