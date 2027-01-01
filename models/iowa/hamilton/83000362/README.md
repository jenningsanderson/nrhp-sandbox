---
nrhp_ref: '83000362'
name: State Bank of Stratford
state: iowa
county: Hamilton
city: Stratford
address: 801 Shakespeare St.
gers_id: 1dc07e00-6ff2-4653-b527-6597fe26f500
status: held
held_reason: "Footprint 11.0x12.2 m covers only east part of elongated bank block; stage-5 24 m model extends beyond footprint, south bay rhythm/portico pediment still approximate."
footprint_problem: too-small
lon: -93.91759235
lat: 42.27060120
eave_height_m: 7.6
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000362
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-small
  held_reason: "Footprint 11.0x12.2 m covers only part of long two-storey bank block in photos (narrow east front, long south elevation); model square vs elongated block."
  review_status: "independent re-judge 2026-12-31 (W2-8 stage-5, did not sculpt); cached NPS Text+Photos viewed, render.png compared; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.91759235
  lat: 42.27060120
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 3
  footprint_wkb_hex: 01030000000100000005000000e21bafe5ba7a57c0b9c72d41a1224540e96e8dbeb87a57c08a439149a1224540c50bd8c4b87a57c06a7a9adda4224540beb8f9ebba7a57c09afe36d5a4224540e21bafe5ba7a57c0b9c72d41a1224540
  bbox: [-93.9176588, 42.2705461, -93.9175259, 42.2706563]
publishable: false
---

# 83000362 - State Bank of Stratford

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

- 1917-18 Georgian/Colonial Revival, Boyd & Moore; two-story brick bank block with storefronts/offices/apartments; pedimented entrance portico, elliptical arched windows, brick quoining at corners, dentilated cornice; nomination photo captions: main entrance east elevation, south/west elevations secondary (NPS indexed captions + summaries; pdfhost 503, photos not viewed).

## Match decision

Assumptive nearest 18.2 m east (in Shakespeare St frontage); outline 11.0x12.2 m / 131 m2 is plausible for the bank block but small for all documented uses and Overture height 3.0 m contradicts two stories; 464 m2 NW candidate rejected as neighbouring commercial mass. Identity not proven, held unsure-match; anchor unverified. **footprintProblem: unsure-match** (INDEX_SCHEMA vocabulary).

## Stages

1. Massing/roof per evidence and footprint bounds above.
2. Openings/features: regular repeated sash/storefront bays (no irregular
   overlapping windows), documented entrance/porch/tower features.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.56, 0.34, 0.26, 1], roof [0.3, 0.29, 0.28, 1], accent [0.2, 0.26, 0.32, 1], texture brick;
`baseColorFactor` set from WALL at stage 3 (verified in candidate.gltf).
Eave 7.6 m, total 8.5 m (documented storeys / photo-proportion
substitute; Overture height not trusted where it contradicts storeys).

## Gaps

- Nomination photos not viewed (NPS pdfhost 503); unseen elevations regularised.
- Assumptive match: footprint small for documented mixed-use block, height contradicts two stories; NPS photos not viewed (pdfhost 503).

## Same-agent second pass (2026-12-31, not independent)

Verdict **HELD**, mean 2.90 (massing/roof 3.0, openings/bays
3.0, features 3.0, materials/color 3.0, footprint fit 2.5);
footprint_problem: too-small
detail: windows regular and evenly spaced, no over-complication; silhouette
features checked against the textual evidence above only. Independent judge
still owed once NPS photos are reachable.

## Independent judge (2026-12-31, W2-8 retry)

NPS pdfhost recovered on paced retry; Text+Photos cached and **photos viewed** — supersedes 503/not-viewed notes above. Verdict **HELD**, mean 2.70 (massing/roof 2.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.0); footprint_problem: too-small; status: held; publishable: false. Largest discrepancy: Photo 2 shows elongated block: narrow east elevation with pedimented portico+storefront, long south elevation with arched ground windows and paired upper windows. Render is near-square, quoin blocks protrude oddly on side walls, storefront absent. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Adjacent footprint checked in Overture extract (`overture-iowa-w123.json`): 464 m2 candidate b5539125 is 29.5x27.8 m NW across the street — not this building, and no west footprint exists. Modelled elongated 24x12.2 m block westward from the footprint east front: pedimented portico, east storefront with sign band, tall arched window, paired upper windows; long south elevation with six regular arched ground bays + paired upper windows; flush east-corner quoins. Footprint covers only the east part (too-small). Regression: windows regularised, no overlapping/irregular openings; silhouette details checked against cached nomination photos (viewed). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; judge scores above unchanged (stage-3 candidate).

## Independent Re-Judge (stage-5, 2026-12-31, W2-8)

Re-judge did NOT sculpt this building; no sculpt edits made. Cached NPS
Text+Photos (`hidden_files/iowa-2026-12-31/nps-cache/`) viewed/read,
stage-5 `render.png` compared. Verdict **HELD**, mean 3.10
(massing/roof 3.5, openings/bays 3.0, features 3.0,
materials/color 3.5, footprint fit 2.5); pass bar mean >= 3.5,
no category < 3, footprint fit >= 3 — not met. status: held;
footprint_problem: too-small; publishable: false.
Largest discrepancy: Elongated two-storey brick block, east storefront and long south arched elevation now read correctly vs Photo 2. Remaining: model extends well beyond the too-small footprint, south upper paired-window rhythm is sparse/uneven vs photos, and portico reads flat-canopied rather than pedimented with columns.
Fixes: Rematch/redraw footprint to full elongated block; regularise south paired upper bays to photo count, give portico a true triangular pediment.
Regression/detail: windows/openings checked for regularity/overlap and
silhouette details (turret/spire, dormers, chimneys, porches, signage)
against text+photos; render wireframe triangulation over glazing not
counted as a geometry defect. Full review in `JUDGE.md`.
