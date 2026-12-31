---
nrhp_ref: '83002992'
name: Gibbes, Carter W., House
state: arizona
county: maricopa
city: Phoenix
address: 2233 N. Alvarado
gers_id: 2f38eb48-fad0-4b8d-ba35-4ba3646ebf40
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07040379
lat: 33.47222533
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002992.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002992.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002992
sculpt: sculpt.py
anchor:
  lon: -112.07040379
  lat: 33.47222533
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f9c6c67281045cc0cb48bda772bc4040b1cc11e882045cc0cb48bda772bc4040998a43ec82045cc0c136e2c96ebc40401d9da9c681045cc0f1ba7ec16ebc40401d9da9c681045cc0f086342a70bc4040d04d51e47f045cc0200bd12170bc404000d2eddb7f045cc06bd8ef8975bc40401109956e81045cc03b54539275bc4040f9c6c67281045cc0cb48bda772bc4040
  bbox:
  - -112.0704909
  - 33.47213
  - -112.0703039
  - 33.472338
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002992 — Gibbes, Carter W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

NPS Text Section 7 + Photos 1-5 viewed. L-plan Period Revival: main west-facing block two stories, tufa stone first story, half-timber/plaster second, north wing 1.5 stories half-timber/red brick, English clay tile roofs, two-story leaded diamond bay on west facade, gabled portcullis passage in north wing, rear courtyard.

## Match decision

Chosen GERS `2f38eb48-fad0-4b8d-ba35-4ba3646ebf40` v2, score 31.1, dist 8.9 m,
area 262.4 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED: nearest 68m2 west ancillary rejected; chosen 262m2 L-shaped footprint 8.9m score31.1 fits L-plan/main+north wing convergence. identity_held.
Anchor = footprint ring vertex-mean (-112.07040379, 33.47222533), never the NRHP point
(-112.07039410799996, 33.472052931000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -8.4..9.6,
   v -10.8..12.8 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix (judge largest discrepancy): material zoning restored — tufa stone first story (wall/stone texture), half-timber/plaster second (trim plaster + roof-mat timber studs/rail), half-timber/red-brick north wing (roof-mat brick + trim framing); west bay widened/deepened with wide leaded lights and flat trim diamond glazing; window hidden behind bay removed. Accent = dark glass only. Identity cap unchanged.

Palette WALL [0.82, 0.76, 0.66, 1] / ROOF [0.45, 0.32, 0.24, 1] / ACCENT dark glass [0.16, 0.18, 0.2, 1], TEXTURE ashlar,
from documented materials above. Heights eave 6.2 m / total 9.0 m:
Eave 6.2/total 9.0m from two-story main block + steep tile roof in photos; Overture h4.7 not used. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83002992 Gibbes, Carter W., House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: single ashlar palette erases the tufa first story / half-timber-plaster second / half-timber-red-brick north wing zoning, and the two-story leaded-diamond west bay reads as a narrow flat projection
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
L-plan massing is right: two-story main block, lower 1.5-story north wing, gabled portcullis passage with arch, chimneys and half-timber studs/sill rail are present in front and opposite renders. Openings are regular and panelized with proud trim. But English clay tile is a flat brown hip/gable, the focal bay is underscaled, and identity is reassigned (nearest 68 m2 ancillary rejected, chosen 262 m2 at score 31.1), capping footprint fit at 2.5.

## Regression / detail check
Regression/detail: window rhythm regular, no irregular overlap; silhouette chimneys seated, portcullis arch legible, no statue/spire confusion. Detail loss is material zoning and diamond glazing, not added complexity.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity reassignment caps footprint fit; north wing now reads solid red-brown rather than half-timber over red brick, merging wall and clay-tile roof
footprintProblem: none
Critique: Stage-5 zoning is real in front/opposite renders: tufa/stone-textured first story, plaster second with timber studs/rail, widened two-story west bay with trim diamond glazing, portcullis arch and chimneys retained. Sculpt palette WALL stone-texture/ROOF clay/ACCENT glass only (README palette line is stale vs sculpt.py). Reassigned 262 m2 footprint (score 31.1, nearest ancillary rejected) caps footprint at 2.5 as before.
Regression/detail check: vs stage-3: no window-rhythm regression, hidden bay window removed; added zoning is evidence-based, though north-wing brick is over-saturated. Silhouette chimneys/portcullis seated, no spire/statue confusion.
