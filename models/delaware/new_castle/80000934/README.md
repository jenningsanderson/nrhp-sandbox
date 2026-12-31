---
nrhp_ref: '80000934'
name: Fleming House
state: delaware
county: new_castle
city: Smyrna
address: NE of Smyrna on DE 9
gers_id: bfa4e6a8-6c19-4cfb-a077-fa99e0228fc0
overture_version: 1
status: finished
lon: -75.55086743
lat: 39.3547131
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000934.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000934.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000934
anchor:
  lon: -75.55086743
  lat: 39.3547131
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006db87eb042e352c09a25016a6aad4340c6d2d1bb42e352c01911d61066ad4340cc1f782142e352c067dc2ffa65ad4340d23b702942e352c055b9f53f65ad43405c53c5f940e352c0ea4aba1c65ad43405c53c5f940e352c0d8f335cb65ad434074982f2f40e352c0a23c98b965ad434074982f2f40e352c07de47beb68ad43400e886b1041e352c0472dded968ad4340b56d180541e352c0c4769c476aad43406db87eb042e352c09a25016a6aad4340
  bbox:
  - -75.5509481
  - 39.3546482
  - -75.5507925
  - 39.35481
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 4.5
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

# 80000934 — Fleming House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos facade viewed. Quoted: 'five-bay, single-pile, two-and-a-half story center hall plan frame structure with a two-story frame wing, both sheathed with clapboard'; 'gable roof of the main section has two interior end chimneys, a box cornice with bed moulding, and dormers on the facade'; 'Greek revival gable dormers... ornate pilasters'; '1/1 double hung sashes'; 'frame facade porch has trabeated Greek revival posts'; outbuildings NOT modelled.

Identity confidence: confident. Chosen GERS bfa4e6a8-6c19-4cfb-a077-fa99e0228fc0 v1,
score 44.3, dist 20.7 m, area 193.9 m2,
Overture height None, sources ['OpenStreetMap'], name "Fleming House",
evidence ['dist 20.7m', "name-sim 1.00 'Fleming House'"]. NRHP point [-75.55117803699994, 39.35485220900006] (never the anchor).
Match decision: Accept top candidate (score 44.3, exact name 'Fleming House', dist 20.7 m). Note second candidate b7b5b400 (score 38.3, dist 1.7 m, 99 m2, unnamed) is closer to the NRHP point but unnamed/smaller; exact-name footprint with main+wing plan is the defensible identity, recorded here. Footprint merged main+wing+porches: main read u-6.9..6.45, v-5.1..5.67 (facade south v=-5.1), wing north-west u-6.7..2.05, v5.67..10.7, low south porch strip v-7.2..-5.1.
Anchor = footprint ring vertex-mean (-75.55086743, 39.3547131), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

2.5-storey clapboard 5-bay centre-hall house, gable roof, facade dormers, Greek Revival porch posts, 2 end chimneys, 2-storey rear wing.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.6 m. Eave 6.4/ridge 9.2 m, chimneys 9.6 m from 2.5-storey facade photo proportions; Overture height null.
Uncertainties: unseen elevations follow the documented bay rhythm;
footprint_problem=merged — merged/oversize footprint portions are
modelled as lower inferred wings/extensions and flagged, not asserted as
nomination fabric. Render fix: merged south strip reduced from a walled shed (double porch roof in render) to porch deck only; stages re-saved, stage-3 = candidate. Status held pending independent judge.

## Judge reviews

Final scores: 3.0/3.5/3.5/4.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: The documented single-pile main section is modelled 10.8 m deep (13.35x10.77 m), reading as a deep double-pile block rather than a single-pile farmhouse.
footprintProblem: merged

Independent critical judge NJ14 (did not sculpt). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Renderer beige walls not penalised; materials judged from palette/baseColor/texture in sculpt.py (clapboard WALL [0.90,0.88,0.82], TEXTURE=clapboard, roof [0.32,0.33,0.35]) — white clapboard is right.

Justification: Borderline pass. Five-bay centre-hall facade, 2.5-storey gable main section with box cornice, two interior end chimneys, centre-three-bay trabeated-post porch and two-storey rear wing all match Sec.7 and the facade photo. Weaknesses: main-block depth (above) from the merged main+wing+porch footprint reading; three facade dormers are asserted where the photo clearly shows one (right side tree-obscured, text says "dormers" plural — count unverified); panelled/louvered shutters and dormer pilasters absent. Openings are regular with no regression artefacts.

Identity: Confident on exact Overture name "Fleming House" and main+wing plan, noting the recorded caveat that an unnamed 99 m2 candidate sits closer (1.7 m) to the NRHP point; the exact-name footprint is the defensible identity.
