---
nrhp_ref: '82000257'
name: Zurcher Apartments
state: idaho
county: ada
city: Boise
address: 102 S. 17th St.
gers_id: f4273f62-1dbf-4b93-aa86-a0b4a92db045
overture_version: 2
status: finished
held_reason: null
lon: -116.21404931666666
lat: 43.62074009166667
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000257.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000257.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000257
sculpt: sculpt.py
anchor:
  lon: -116.21404931666666
  lat: 43.62074009166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000003ab187f6b10d5dc09f5b430477cf45400a1346b3b20d5dc069b812cb77cf4540c15a1025b50d5dc0bf6cf1df72cf454098c7f54ab40d5dc05b1d4afe71cf454045566dedb30d5dc02b7f08bb72cf4540d49d279eb30d5dc03128d36872cf45406ed51aefb30d5dc0d2393fc571cf4540fec0b057b30d5dc01948612871cf454076148cefb00d5dc00b5aed0676cf454034396ba6b10d5dc0707b82c476cf4540c96b6f01b20d5dc088d7f50b76cf4540f246414bb20d5dc005b1225976cf45403ab187f6b10d5dc09f5b430477cf4540
  bbox:
  - -116.2141812
  - 43.6206408
  - -116.2139243
  - 43.6208433
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 82000257 — Zurcher Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

two-story brick with stone trim on triangular lot bounded by Seventeenth, Main and Fairview, pairs of two-story frame porches outset at either end, two units each floor through outset entry porch centred between shallow slightly outset bays, three-element ABA sitting-room window groups each level each bay with denticulated stone sills, continuous upper lintel band, narrow attic lights with peaked lintels, parapet drawn into low gable-like peak over each bay, blocky brick porch piers, side porches now low shed roofs. Photo view from northeast.

## Match decision

Chosen f4273f62 named The Zurcher Building dist30.5 area205m2 20.7x10.6m with porch notches; nearer 7a98e6e5/3a6bd91f rejected as buildings north across Main/Fairview, Bush/Watercooler apartments rejected. NRHP point is offset from triangular lot. Hence none. Extant, noted in 2019 West Downtown plan.
Anchor = footprint ring vertex-mean (-116.21404931666666, 43.62074009166667), never the NRHP point
(-116.21431126899995, 43.62102956500007).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 54.1 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.4 m / total 8.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.56, 0.34, 0.26, 1], roof [0.42, 0.4, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Triangular lot not modelled; ABA groups as plain wide sash, no invented grids.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000257 Zurcher Apartments (stage-3)
Scores: 3/2/2/4/3 = 2.80
Verdict: HELD
Largest discrepancy: ABA sitting-room groups are oversized dark slabs, outset entry/end porches barely read, and end walls are blank.
footprintProblem: none
Evidence: NPS/photo: two-story brick stone trim triangular lot, pairs of two-story frame porches at either end, centred outset entry between shallow bays, ABA window groups denticulated sills, upper lintel band, attic lights peaked lintels, parapet peaks over bays. Render: brick mass, parapet peaks and band present; attic lights token slits, porch piers absent. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: parapet peaks over the bays and peaked attic lintels remain token behind a flat dark roof slab
footprintProblem: none
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (brick mean [0.54,0.32,0.24]) at az45/225 against the NPS photo. Two-storey brick block, ABA sitting-room groups with lintel band, centred outset entry and two-storey end porches all read against the nomination.
