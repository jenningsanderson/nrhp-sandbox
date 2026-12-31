---
nrhp_ref: '75000624'
name: Miller, Henry, House
state: idaho
county: blaine
city: Bellevue
address: S of Bellevue off U.S. 93
gers_id: 2a8d37de-9e3a-42d2-9593-6f0864f50677
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.25565367499999
lat: 43.446285599999996
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000624
sculpt: sculpt.py
anchor:
  lon: -114.25565367499999
  lat: 43.446285599999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f9a1eb95a905cc0144a157b1eb945404dfeddf15c905cc0418ef7f422b94540115322895e905cc0e962d34a21b94540ad4ece505c905cc0bc1ef1d01cb945401f9a1eb95a905cc0144a157b1eb94540
  bbox:
  - -114.25577
  - 43.4461919
  - -114.2555373
  - 43.4463793
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000624 — Miller, Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Large three-story wood-frame Victorian stick-style mansion, white painted, multiplicity of angles, Eastlake jigsaw brackets/gable ornaments, Queen Anne windows with colored-glass border panes, rusticated stone foundation, wraparound porch with turned posts, cross gables with finials, bay window. Photos: looking southwest, front detail looking west.

## Match decision

Nearest candidate 27.4m (score 12.6) 18.7x9.6m rectangle; assumptive flag beyond 25m - rural site south of Bellevue off US-93, no competing named candidate; larger 275m2 block 36m away rejected as likely outbuilding/barn scale without identity evidence. Confidence low-medium; judge should verify identity.
Confidence: low-medium (assumptive). Candidate score 12.6, dist 27.4m,
area 180.1m2, Overture height 4.822587966918945.
Anchor = footprint ring vertex-mean (-114.25565367499999, 43.446285599999996), never the NRHP point
(-114.255201409, 43.44621245600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 36°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 7.0 m / total 10.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.92, 0.9, 0.85, 1], roof [0.42, 0.38, 0.34, 1], accent [0.85, 0.8, 0.7, 1], texture clapboard.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Stick/Eastlake identity strengthened: wraparound porch (front+west return) with turned posts and bracket rows on both faces, cross-gable/multi-angle massing, Queen Anne arched coloured-glass lights with trim borders, regular side sash (no near-blank walls); cylindrical bay replaced by seated polygonal bay with sash on all faces and hipped cap (s.cyl verified unused here), finials seated on ridge ends and capped at documented total, stone foundation band; plain dark sash, wall baseColorFactor. IDENTITY CAP UNCHANGED: footprint identity unverified/assumptive — rematch/field verification still needed, no scores claimed.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 75000624 Miller, Henry, House

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 3
- materials/color: 4
- footprint fit: 2.5
- mean: 3.0

## Verdict
FAIL

## Largest discrepancy
Stick/Eastlake brackets, Queen Anne colored-glass windows, wraparound porch and multiplicity of angles are largely absent; a cylindrical bay and floating finials substitute for documented detail, side walls near-blank.

## footprintProblem
true — MILLER IDENTITY NOT VERIFIED: nearest candidate 27.4 m, plain 18.7x9.6 m rectangle, Overture height 4.8 m against a large three-story mansion; larger 275 m2 block 36 m away rejected without identity evidence. Rural moved-house site (1914, south edge of Bellevue west of US-93) does not by itself prove this footprint. Assumptive, footprint capped below 3; rematch/field or imagery verification needed before trusting anchor.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 4
- footprint fit: 2.5
- mean: 3.4

## Verdict
FAIL

## Largest discrepancy
Wraparound porch, polygonal bay, arched coloured-glass lights and side sash improve on stage-3 with no regression, but Stick/Eastlake brackets remain unreadable, rear wall near-blank and roof overscaled.

## footprintProblem
true — MILLER IDENTITY NOT VERIFIED: nearest candidate 27.4 m plain rectangle, Overture height 4.8 m vs three-story mansion; assumptive, footprint capped below 3 (Miller cap); rematch/field verification needed.
