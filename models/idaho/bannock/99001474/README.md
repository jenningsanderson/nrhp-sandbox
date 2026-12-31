---
nrhp_ref: '99001474'
name: L.D.S. Ward Building
state: idaho
county: bannock
city: Lava Hot Springs
address: 187 S. 2nd Ave.
gers_id: 6d500719-18ab-4a99-a35b-6f22f53f6aba
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01508880000002
lat: 42.6178264
eave_height_m: 5.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001474
sculpt: sculpt.py
anchor:
  lon: -112.01508880000002
  lat: 42.6178264
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ee43de72f5005cc07ea99f37154f4540bebf417bf5005cc0cf6740bd194f454003d0285dfa005cc02e7079ac194f45403354c554fa005cc0f60d4c6e144f454034a2b437f8005cc0c689af76144f45404be48233f8005cc0b686527b114f454059e02bbaf5005cc0567e198c114f4540419e5dbef5005cc07fdde9ce134f4540ff942a51f6005cc0ae6186c6134f4540ff942a51f6005cc07ea99f37154f4540ee43de72f5005cc07ea99f37154f4540
  bbox:
  - -112.015281
  - 42.617721
  - -112.014981
  - 42.617973
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001474 — L.D.S. Ward Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story Tudor Revival L-plan, random-coursed ashlar limestone, high concrete foundation, clipped gable cedar-shingle roof, half-timber/plaster gable panels, limestone chimney inner courtyard, Tudor-arch 12/12 sash (plain dark), east primary: chapel wing 3 dormered windows + door/steps, central gabled entry vestibule double doors/stair, flat crenelated projection, north amusement wing clipped gable 3 windows + paired attic + vent, north 4 flat windows, west/south clipped gables circular windows, rear vestibule. Photos NE/entry.

## Match decision

Point-in-footprint 6d500719 score90, L polygon 24.4x27.7m modelled as its two wings.
Candidate score 90.0, dist 0.0m, area 538.0m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.01508880000002, 42.6178264), never the NRHP point [-112.01500621399998, 42.61773961400007].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0.5deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 5.6 m / total 9.6 m from nomination stories/dimensions and photo proportion.
Wall [0.66, 0.6, 0.5, 1], roof [0.4, 0.34, 0.28, 1], accent [0.88, 0.84, 0.74, 1], texture stone — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), flush half-timber/plaster gable panels with dark battens, three chapel dormers, Tudor-arch rhythm all wings, circular gable windows, crenelated flat projection. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 99001474 L.D.S. Ward Building

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2
- features: 2.5
- materials/color: 3.5
- footprint fit: 4
- mean: 3.00

## Verdict
HELD

## Largest discrepancy
Half-timber/plaster gable panels render as floating slabs, chapel dormered windows and Tudor-arch 12/12 rhythm missing, central gabled entry/crenelated projection weak vs NE/entry photos.

## footprintProblem
none — point-in-footprint L polygon 24.4x27.7 m modelled as two wings

L-plan limestone wings, clipped-gable cedar roofs and inner chimney broadly match.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 3.00). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/2.5/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: Half-timber gable panel still a floating cross slab; chapel dormers are tiny triangles and side arched row is invented
footprintProblem: none
