---
nrhp_ref: 83001127
name: Gilmanton Academy
state: new-hampshire
county: belknap
city: Gilmanton
address: Province Rd.
gers_id: 87458a7c-941c-447b-99ce-17c76f959276
overture_version: 2
status: finished
held_reason: null
lon: -71.41346744166667
lat: 43.425135391666664
eave_height_m: 7.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001127
sculpt: sculpt.py
anchor:
  lon: -71.41346744166667
  lat: 43.425135391666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000098f15b1979da51c064682be56bb645402e58aa0b78da51c0e98601a667b64540c995d5cf76da51c071f4424b68b64540a6ed04a076da51c024157c8967b64540e8b7544a74da51c0003961c268b645407dd34f9374da51c0a6a5a8e969b64540efedf19d73da51c09a25016a6ab6454000112c5874da51c05d2ff2576db645404d63207475da51c00a794ec46cb645402357a0cc75da51c04b06802a6eb6454051007b3b78da51c022e92ee46cb6454099afdc1c78da51c0abe6de686cb6454098f15b1979da51c064682be56bb64540
  bbox:
  - -71.4136413
  - 43.4250347
  - -71.4133067
  - 43.425237
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 91abef9a-2b42-41ac-b9f7-b2bf939eaa31
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001127 — Gilmanton Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Colonial Revival wooden academy, near-cruciform: hip-roof main block 2 stories, lower gable pavilion west, hip rear wing east 3 stories same height, open octagonal belfry on low square base center, 2-story projections flanking pavilion with low hip roofs + balustrades; clapboard, granite/brick foundation, box cornice/frieze; west pedimented entry monumental pilasters 3 bays, recessed glazed double doors Queen Anne transom, round window above, 12/2 first + 12/12 second side bays; main north/south 4 windows/story; 2 tall brick chimneys west roof slope. Photo 1 west viewed.

## Match decision

CONFIDENT candidate 87458a7c score105.4 point-in-footprint dist0 area388.7m2 named Gilmanton Town Offices (academy reuse); church candidate rejected (83001125).
Anchor = footprint ring vertex-mean (-71.41346744166667, 43.425135391666664), never the NRHP point
(-71.41341225699995, 43.425106705000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 110°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/steps as documented;
   lettering/sign text not modelled.

Heights eave 7.5 m / total 13.0 m. Eave 7.5/total 13.0m belfry dome from Photo 1 proportion.
Gaps/inference flagged in match decision; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83001127 Gilmanton Academy
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Detail monumental pilasters/balustrades and open octagonal belfry dome profile.
footprintProblem: none
Near-cruciform hip main block, west gable pavilion and east rear wing match point-in-footprint academy reuse.
West three-bay entry, round window and regular side sash follow photo/Section 7.
Octagonal columned belfry, rails and two tall chimneys capture silhouette.
Confident named footprint; clapboard palette and proportions pass.
