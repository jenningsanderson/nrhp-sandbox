---
nrhp_ref: '84000708'
name: Gonzales-Martinez House
state: arizona
county: maricopa
city: Tempe
address: 320 W. 1st St.
gers_id: d82c70fb-742b-44a4-aaaf-6c392f88ef53
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.94333962
lat: 33.42980114
eave_height_m: 3.1
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000708.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000708.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000708
sculpt: sculpt.py
anchor:
  lon: -111.94333962
  lat: 33.42980114
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008824c4a65ffc5bc045c82f7205b74040101c3cb860fc5bc09eb70c9304b74040935cb4b65ffc5bc0536eec2301b740400b653ca55efc5bc0f97e0f0302b740408824c4a65ffc5bc045c82f7205b74040
  bbox:
  - -111.9434033
  - 33.4297223
  - -111.9432767
  - 33.4298537
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000708 — Gonzales-Martinez House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

NPS inventory Section 7 + Photos 1 viewed; City of Tempe substitute update cited: single-story adobe 20x12ft two rooms central entry facing south double-pitched shingled roof, 10ft-deep rear frame/stucco sleeping-porch/kitchen extension gently pitched shingles, 12x10ft pitched addition west, plaster-covered adobe; modern 1985 additions removed 2023, stabilization 2026.

## Match decision

Chosen GERS `d82c70fb-742b-44a4-aaaf-6c392f88ef53` v2, score 11.7, dist 28.3 m,
area 86.9 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED: nearest 612m2 h13.2 modern block rejected; chosen 87m2 h3.3 north of 1st St score11.7 dist28.3, documented ~9.8x6.7m historic dims shrunk within footprint (modern additions since removed). identity_held.
Anchor = footprint ring vertex-mean (-111.94333962, 33.42980114), never the NRHP point
(-111.94342615699998, 33.429476273000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -6.3..6.3,
   v -4.2..4.2 m, u at 27°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: openings shrunk to tiny adobe scale (windows 0.55 m, door 0.85 m, fewer rear openings); chimney top 4.55 -> 4.35 m within total 4.4 m, narrower; west addition roof lowered/separated; viga ends in roof material. Reassignment cap unchanged.

Palette WALL [0.88, 0.82, 0.7, 1] / ROOF [0.45, 0.38, 0.32, 1] / ACCENT dark glass [0.2, 0.18, 0.16, 1], TEXTURE stucco,
from documented materials above. Heights eave 3.1 m / total 4.4 m:
Eave 3.1/total 4.4m single-story adobe + double-pitched shingle roof. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 84000708 Gonzales-Martinez House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3/2.5/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: oversized openings and chimney on the tiny documented 20x12 ft adobe; reassigned footprint (score 11.7, 28.3 m) with historic dims shrunk within it after modern additions were removed
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Central south entry, double-pitched shingled roof, rear sleeping-porch/kitchen extension, west pitched addition and viga ends are present, and plaster-adobe palette is right. But front windows/door are far too large for the small two-room house in the photo, west addition merges into the main gable, and chimney top 4.55 m exceeds stated total 4.4 m. Reassignment/shrink caps footprint at 2.

## Regression / detail check
Regression/detail: openings regular in spacing but wrong scale is a detail regression; chimney height inconsistency noted, no invented ornament.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: reassigned footprint (score 11.7, 28.3 m) with historic 20x12 ft dims shrunk within it caps footprint fit
footprintProblem: too-small
Critique: Openings shrunk to tiny adobe scale (0.55 m windows, 0.85 m door, fewer rear openings), chimney narrowed and top 4.35 m within total 4.4 m, west addition roof lowered/separated, viga ends in roof material. Central south entry, double-pitched shingle roof, rear extension and plaster-adobe palette retained. Reassignment/shrink caps footprint at 2.
Regression/detail check: vs stage-3: opening-scale and chimney-height regressions corrected (tri count down), spacing regular, no invented ornament.
