---
nrhp_ref: '07001223'
name: Hickert, Henry Building
state: kansas
county: cheyenne
city: Bird City
address: 104 W 4th
gers_id: 0eb1057a-8faa-409a-86b6-c5b99f56fb2b
overture_version: 1
status: finished
held_reason: null
lon: -101.53305306
lat: 39.74987504
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001223.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001223.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001223
sculpt: sculpt.py
anchor:
  lon: -101.53305306
  lat: 39.74987504
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000cc24ea051f6259c0d2110a5bfddf43409d8944fc1e6259c081c93269f8df4340d360bfcc1c6259c0ec095c68f8df434033f6ca611c6259c0ce1ec3bef8df43404b38995d1c6259c0ddfb0a88ffdf4340cd58349d1d6259c0067bb889ffdf43402c78769e1d6259c0a8925c59fddf4340cc24ea051f6259c0d2110a5bfddf4340
  bbox:
  - -101.5331435
  - 39.7497683
  - -101.5329813
  - 39.7499859
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 51cdd608-4c7e-4f34-97d0-eb1f9e9a299d
  judge_agent: 720ef408-ccf7-4751-ab30-250230a175cb
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001223 — Hickert, Henry Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement), `stage-5.gltf` (fix round, = candidate).
Status held: judged HELD; fix round stage-5 awaiting re-judge; no judge scores claimed.

## Evidence

1920 two-story red-brick (red mortar) Commercial Style corner building, NW corner facing Fourth St (south) and Bird Avenue (east), two first-floor businesses forming L-shaped interior, angled SE corner bank entrance with brick pilasters, cast-stone base/capital/steps, triangular pediment, 1920 BANK inscription, blue/white transom; large storefront glass with metal awnings S/E, original 1/1 second-floor windows (four pairs south, smaller pair over corner), cast-stone sills, brick parapet with cement cap and rectangular brick pattern/coursing below parapet and above upper windows, flat asphalt roof. Photos PDF not digitized; text-only evidence, no Mapillary used.

## Match decision

Named east half 0eb1057a score 53.9 dist 4.2m area 277.3m2 name-sim 0.73; west half f8381c44 score 90.0 point-in-footprint area 289.5m2. The two adjacent footprints are the two documented business halves of one corner building (shared edge, combined 25.4x25.5m, SE chamfer on east half); both embedded in FOOTPRINTS, primary GERS is the named east half. Rejecting either half would truncate the documented south/east facades. Identity confident as combined building; split-footprint flagged.
Anchor = primary footprint ring vertex-mean (-101.53305306, 39.74987504),
never the NRHP point [-101.53319285299995, 39.74991688700004].

## Model / stages / palette / heights

1. Massing rooted in footprint axes (u=east, v=north), explicit dimensions in sculpt.py.
2. Openings/features per Section 7/photos as above.
3. Refinement: bands/cornices/columns/marquee/crosses/steps as documented; lettering not modelled.

Heights eave 7.6 m / total 8.4 m. Palette wall [0.55, 0.25, 0.19, 1],
roof [0.35, 0.33, 0.32, 1], accent [0.22, 0.3, 0.38, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used.

## Fix round (stage 5)

Rectangular parapet pattern is now red-brick relief (wall material) with cast-stone lines, not a solid blue accent band; paired 1/1 upper windows separated (pair centres 1.1 m apart, 0.75 m wide, no overlap) on south/east and as a true pair over the corner; metal awnings in roof-grey instead of cream slabs; corner pediment stepped triangular. Split-footprint identity unchanged.
Regression check vs stage-3: no complexity added without evidence; changes above only.

## Judge reviews

# Judge — 07001223 Hickert, Henry Building (independent judge, did not sculpt)

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: The rectangular brick pattern below the parapet is rendered as a solid blue accent band on all elevations, and the paired 1/1 upper windows overlap into single wide units, losing the documented red-brick patterning and pair rhythm.
footprintProblem: complex

Evidence checked: Section 7 text in cache-ks1-4 (Photos PDF not digitized, text-only); candidate.gltf render. Wall colour is carried by texture, so the renderer's tan default is not scored against the red-brick palette.
Critique: Massing/roof 4 — two-storey flat-roof corner block combining both footprint halves with SE chamfer. Openings/bays 3 — storefront glass, corner bank door and smaller corner window present, but south pairs overlap and east upper pairs are unverified by the text summary. Features 3 — awnings, pilasters, steps and inscription band present; triangular pediment simplified to a block. Materials/color 3 — red brick/cement cap specified, but blue parapet band and cream awning slabs misstate materials. Footprint fit 4 — combined split footprint (two GERS halves) matches the documented single corner building; identity confident, hence complex rather than wrong.
Regression/detail check: Overlapping paired windows are a regularity defect; no invented chimneys/dormers; BANK lettering correctly omitted rather than faked, signage band present.

## Re-judge after stage-5 fix (independent, did not sculpt/fix)

Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: East upper-window pairs and corner pediment remain simplified/unverified (text-only evidence, photos not digitized), though the blue band and overlapping pairs are cured.
footprintProblem: complex

Re-judge (independent, did not sculpt/fix): stage-5 render + README fix + Section 7 evidence. Parapet pattern now red-brick relief with cast-stone lines, not solid blue; paired 1/1 windows separated with clear gaps south/east/corner; awnings roof-grey; pediment stepped-triangular. Massing/roof 4, openings 3.5, features 3.5, materials 3.5, footprint 4 (split two-GERS halves of one corner building). Regression/detail: window pairs regular, no overlap regression, no invented chimneys/dormers, BANK lettering omitted not faked.
