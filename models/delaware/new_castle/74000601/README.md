---
nrhp_ref: '74000601'
name: La Grange
state: delaware
county: new_castle
city: Glasgow
address: Near jct. of U.S. 40 and DE 896
gers_id: 80c3441c-7de0-4c90-a9fc-e638f1f84bda
overture_version: 2
status: finished
lon: -75.7484107117647
lat: 39.60621059411765
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000601.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000601.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000601
anchor:
  lon: -75.7484107117647
  lat: 39.60621059411765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000d1d4a189e6ef52c076c3b64599cd4340efa2f9ade7ef52c03bd9171a99cd43409b768c86e7ef52c000b3316596cd43401fa0fb72e6ef52c0d761968796cd43406c6b555ce6ef52c0d74d29af95cd434085b0bf91e5ef52c07e78f1d995cd4340deca129de5ef52c0ad10fba996cd4340b520efb0e4ef52c0e3c798bb96cd4340f60f7dd2e4ef52c04d5eae8f98cd434014cd0358e4ef52c0d613a7a498cd4340bb0ed594e4ef52c0bc3b32569bcd4340de3d40f7e5ef52c0b1d52f229bcd4340d2ee46d5e5ef52c08229b97999cd4340d261742fe6ef52c07cf6b75f99cd43401f44d72ae6ef52c0d613a7a498cd4340c69cb179e6ef52c0351ce09398cd4340d1d4a189e6ef52c076c3b64599cd4340
  bbox:
  - -75.7485156
  - 39.6061305
  - -75.748312
  - 39.606303
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000601 — La Grange

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate (verified by
`cmp` after final render fixes; stages regenerated from the same script).
Status held, pending independent judge. No Mapillary used; NPS photos sufficient.

## Match decision
Identity confidence: confident — exact name, point-in-footprint. Chosen GERS 80c3441c-7de0-4c90-a9fc-e638f1f84bda v2,
score 115.0, dist 0.0 m, area 198.8 m2,
Overture height 4.435475826263428, name 'La Grange', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'La Grange'"].
NRHP point [-75.74839612999995, 39.60613789800004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7484107117647, 39.60621059411765), unverified.

## Evidence
"a familiar Delaware five-bay center hall plan" with attached dependencies; "south facade ... laid in flemish bond ... simple box cornice"; entry "arched surround with reeding and a keystone, surmounted by a semicircular light" under "a one-story Roman Doric portico"; rear dependencies "raised to a two-and-a-half story gabled structure" (Text Sec.7); Photos p.1 south front viewed.

## Model / stages
1. Massing: Five-bay two-storey main block (eave 6.4, ridge 9.2), Doric portico on footprint protrusion, NE dependency block (eave 5.8, ridge 8.4, centre chimney), low connector; dark shutters, painted brick.
2. Openings/features: bays/doors/windows per Sec.7 + photos; unseen elevations follow documented rhythm.
3. Materials/refinement: palette/texture, cornices/bands, chimneys/dormers/portico details as documented; render checked, obvious errors fixed (porch/roof/bracket fixes before stage-3 was saved).

Heights: eave 6.4 m, total 9.2 m (see sculpt.py SPEC note).

## Uncertainties
West (smokehouse) dependency is subsumed in the footprint connector notch and not separately volumed — flagged complex; dependency bay rhythm inferred; anchor unverified.

## Judge reviews

# Judge NJ9 — 74000601 La Grange (separate critical judge, did not sculpt)

Final scores: 3.5/4.0/3.5/4.0/3.0 = 3.6
Verdict: PASS
Largest discrepancy: Only one of the two documented rear dependencies is volumed — the west smokehouse dependency is subsumed in the connector notch, leaving a single near-main-sized NE dependency block.
footprintProblem: merged

Justification: Massing/roof 3.5 — five-bay two-storey gabled main block with lower gabled rear dependency matches Text Sec.7 and Photo p.1 proportions; dependency mass is heavy and the second dependency is missing as a volume. Openings/bays 4.0 — regular five-bay south front with shuttered windows both floors and arched centre entry, as photographed; rear/dependency rhythms are inferred but regular. Features 3.5 — four-column one-storey portico, box cornice band and three chimneys present; portico pediment reads muddled/hip-like in the render and the semicircular fanlight is not distinct. Materials/color 4.0 — pale painted brick, dark roof and dark shutters match the photo. Footprint fit 3.0 — point-in-footprint named match and model stays within the outline, but the complex/merged dependency area is approximated.
Identity confidence: confident — exact name "La Grange", point-in-footprint, score 115. Evidence: cached Text Sec.7 and Photos p.1 facade; candidate rendered to judge-scratch-NJ9/74000601-render.png and viewed.
