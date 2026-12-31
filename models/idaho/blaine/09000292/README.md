---
nrhp_ref: 09000292
name: Chase, Eben S. and Elizabeth S., House
state: idaho
county: blaine
city: Hailey
address: 203 E. Bullion St.
gers_id: 6d615d05-d35e-455e-90a0-e2d668248aa7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.31375290714286
lat: 43.52315727857143
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000292
sculpt: sculpt.py
anchor:
  lon: -114.31375290714286
  lat: 43.52315727857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000043d9a55714945cc0eae34636fcc24540e92b483316945cc0f74f81ddfac245404fb2d5e514945cc00bb37515f7c24540acdcb01218945cc0e85894c8f4c2454053c5f94017945cc0d1089167f2c24540d795e01e15945cc03c4382f3f3c24540e95f92ca14945cc00d7d66fff2c24540cdc2e80313945cc0f4d83b48f4c2454020065f3d13945cc0a6c52aeff4c2454014a3f84212945cc03b6b5ca4f5c2454008c4904113945cc0047a3c88f8c2454043c5387f13945cc034d0c65bf8c245404f7056e913945cc09276a38ff9c245407f81c58613945cc0fd12f1d6f9c2454043d9a55714945cc0eae34636fcc24540
  bbox:
  - -114.3139693
  - 43.5230226
  - -114.3136146
  - 43.5233219
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000292 — Chase, Eben S. and Elizabeth S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story gable-front vernacular house c.1885, main section 26'5"x35'5", balloon frame/adobe infill, lap siding, medium-pitched metal gable roof, offset one-story ell wing at northeast, asymmetrical south facade with wrap-around porch (metal shed roof, turned supports, gabled entry extension), offset door with fanlight, paired windows, 1/1 sash with shutters. Photos: facing NE/SE/E through trees, porch entry facing north.

## Match decision

Nearest candidate 19.9m complex outline area 418m2 north of Bullion St point (house set back behind trees/fence); assumptive flag, merged outline - historic main block modelled at documented 8.0x10.8m scale inset, ell demoted. Rejected 74167c00 south across Bullion (see Masonic Lodge rejection).
Confidence: medium (assumptive, merged). Candidate score 20.1, dist 19.9m,
area 418.4m2, Overture height 5.408340930938721.
Anchor = footprint ring vertex-mean (-114.31375290714286, 43.52315727857143), never the NRHP point
(-114.31357886499995, 43.52290864400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 29°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 6.2 m / total 8.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.92, 0.9, 0.85, 1], roof [0.5, 0.52, 0.55, 1], accent [0.3, 0.32, 0.3, 1], texture clapboard.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Ell demoted from blank block to fenestrated one-story wing; wrap porch rebuilt with front+east return, seated deck/beam/turned supports and gabled entry extension (not a long flat shed); paired/shuttered sash and fanlight restored on front, regular side sash, plain dark sash with wall baseColorFactor; roof pitch lowered to medium (model eave 5.8 m/ridge 7.8 m, chimney capped there). Openings offset from model/ell centres, not merged-envelope centroid. Footprint identity cap unchanged.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 09000292 Chase, Eben S. and Elizabeth S., House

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
Roof pitch/massing exaggerated, one-story ell is a large blank block, wrap porch becomes a long flat shed, and paired/shuttered sash are sparse.

## footprintProblem
true — Assumptive merged outline (418 m2 vs 8.0x10.8 m main block inset); footprint capped below 3. Rejection of south-across-Bullion candidate is consistent with Masonic analysis but identity remains unproven.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3
- openings/bays: 3
- features: 3.5
- materials/color: 4
- footprint fit: 2.5
- mean: 3.2

## Verdict
FAIL

## Largest discrepancy
Wrap porch with gabled entry and fenestrated ell improve on stage-3 with no regression, but roof pitch/massing remain exaggerated, rear wall near-blank and paired/shuttered sash sparse.

## footprintProblem
true — Assumptive merged outline (418 m2 vs 8.0x10.8 m main block inset); footprint capped below 3. Identity remains unproven.
