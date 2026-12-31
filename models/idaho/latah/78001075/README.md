---
nrhp_ref: '78001075'
name: Lieuallen, Almon Asbury, House
state: idaho
county: latah
city: Moscow
address: 101 S. Almon St.
gers_id: 048f7f11-2f90-4e71-9660-85e761f37227
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.0044388
lat: 46.733443
eave_height_m: 6.9
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001075
sculpt: sculpt.py
anchor:
  lon: -117.0044388
  lat: 46.733443
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c74043a44b405dc0dfa5d425e35d4740c74043a44b405dc00bd5cdc5df5d4740e82917cf45405dc00bd5cdc5df5d4740e82917cf45405dc0dfa5d425e35d4740c74043a44b405dc0dfa5d425e35d4740
  bbox:
  - -117.0046168
  - 46.7333915
  - -117.0042608
  - 46.7334945
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001075 — Lieuallen, Almon Asbury, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1884 two-and-one-half-story Mansard-roofed frame house, symmetrical facade two-story angular bays flanking centered entry, Mansard porch (1885) full facade width wooden Doric columns porch roof as second-story deck, bracketed porch/house roofs, slender peaked dormers, new siding. Photo front from east: three dormers, full porch, tall chimney.

## Match decision

Point-in-footprint score90 but 309m2/27m-long outline too big for house+porch; house inset at east/front portion, west tail treated as merged fabric not modelled. Chosen 048f7f11-2f90-4e71-9660-85e761f37227 v2, score 90.0, dist 0.0 m,
area 309.3 m2. Anchor = footprint ring vertex-mean (-117.0044388, 46.733443),
never the NRHP point (-117.00446695599999, 46.73346643200006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 6.9 m / total 10.1 m from nomination form, documented
dimensions and photo proportion. Wall [0.92, 0.9, 0.86, 1], roof [0.36, 0.34, 0.33, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 309m2/27m outline too long, house inset at front portion; two-story angular bays flanking entry flattened, Mansard reads gambrel
footprintProblem: too-big
