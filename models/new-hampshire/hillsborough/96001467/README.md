---
nrhp_ref: 96001467
name: Building at 418--420 Notre Dame Ave.
state: new-hampshire
county: hillsborough
city: Manchester
address: 418--420 Notre Dame Ave.
gers_id: bb8e3806-5b01-48f9-8eca-323ecf3a289d
overture_version: 1
status: held
lon: -71.475838587
lat: 42.993291462
eave_height_m: 10.6
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001467.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001467.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001467
sculpt: sculpt.py
anchor:
  lon: -71.475838587
  lat: 42.993291462
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bfe2ba7372de51c0105a0f5f267f454035f33f5475de51c05e256948267f45409a73959375de51c0f88d0af7257f45406474401276de51c010d0d8f2257f4540645d370076de51c07eace0b7217f4540192b20a372de51c06c9d13d6217f4540d769a4a572de51c08fcf1a72227f45403d49ba6672de51c0955e40d4227f4540bfe2ba7372de51c0105a0f5f267f4540
  bbox:
  - -71.4759565
  - 42.9932165
  - -71.4757325
  - 42.9933585
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-7): assumptive reassigned footprint
  dist 16.4m score 23.6 (top merged-neighbor candidate rejected), footprint fit 3
  (JUDGE stage-5 re-judge)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-7): assumptive reassigned
    footprint dist 16.4m score 23.6 (top merged-neighbor candidate rejected), footprint
    fit 3 (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001467 — Building at 418--420 Notre Dame Ave.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1907 Classical Revival 3-story apartment, granite foundation, rectangular, flat asphalt roof, vinyl/clapboard, grand 3-story curved formal porch pair 16ft Corinthian columns granite bases arcing between two bay-window arrangements, curved railings, grand entrance, secondary south-end entrance small gable portico pair 8ft Ionic columns, ornate entablature cornice/dentil/modillion, 2/1 sash, stained-glass sidelights. Now America's Credit Union Museum.

## Match decision

assumptive reassignment: REJECTED top 330fd8d7 (16.0m, 378.8m2, 29m deep merged southern neighbor, h6.2); chose bb8e3806 (16.4m, score 23.6, 265.5m2, class apartments, 15.7m front x 18.2m deep matches photo, anchor at published museum coordinates); identity_held. Chosen GERS `bb8e3806-5b01-48f9-8eca-323ecf3a289d` v1, score 23.6,
dist 16.4 m, area 265.5 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.475838587, 42.993291462), never the NRHP
point (-71.47554345599997, 42.993195866000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at -90°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/dormers, porch/steps, parapets as documented; lettering not modelled.
4. Judge gate: 3/3/3/3/3 = 3.00, HELD. Largest discrepancy: grand porch straight slabs between rectangular bays; bay windows flat.
5. Fix round: grand porch rebuilt as a true arc (segmented curved deck, three curved slabs, curved railing chords) arcing between the bays, Corinthian pair re-seated on the arc; both bay arrangements rebuilt angled/three-face with sash on the angled faces each floor; grand entrance centred under porch with stained-glass sidelights. Saved as `rounds/stage-5.gltf`; awaiting re-judge (JUDGE.md untouched).

Heights eave 10.6 m / total 11.3 m. Eave 10.6/total 11.3m parapet: 3 stories + entablature photo; 16ft porch columns corroborate story scale.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 96001467 Building at 418--420 Notre Dame Ave.
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Grand porch is straight slabs between rectangular bays; curve the porch/railings and angle the bay windows as in Photo 1.
footprintProblem: unsure-match
Three-story flat-roof block with two front bay arrangements and entablature has the right overall mass.
Bay windows are single flat panes per floor and side/rear windows are invented regular grids.
Pair of tall columns, porch rails, secondary gabled portico and brackets present; curved railings and stained glass absent.
Identity scrutiny: reassignment away from merged neighbour is well argued (apartments class, 15.7x18.2 m, museum coordinates) but still assumptive; capped at 3.

## Re-judge after stage 5
Re-judge scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Side/rear windows remain an invented regular grid and granite/clapboard materials are weak (near-white bases); differentiate elevations and palette.
footprintProblem: unsure-match
Grand porch is now a true segmented arc with curved slabs/railing chords between angled three-face bays with sash on every face; centred entrance with stained-glass sidelights lands.
Minor defect: railing chords sit just under each slab rather than on the porch floors; curved complexity is documented, no window regression, improvement from prior mean 3.00 but below pass bar.
