---
nrhp_ref: 84003228
name: Franklin Block
state: new-hampshire
county: rockingham
city: Portsmouth
address: 75 Congress St.
gers_id: cf183f7e-0637-4133-a04b-36e73da17fe7
overture_version: 2
second_gers_id: eaa9f49c-ae76-45a8-84c3-87b357f0aafa
second_overture_version: 1
status: finished
lon: -70.75887935
lat: 43.076739538
eave_height_m: 12.5
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003228
sculpt: sculpt.py
anchor:
  lon: -70.75887935
  lat: 43.076739538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e5bf9bc992b051c0e53cadeccc894540e07e654a90b051c0cb36267acf894540eadb93d192b051c02e2c6e92d58945402bc24d4695b051c0beaa0e14d3894540e5bf9bc992b051c0e53cadeccc894540
  bbox:
  - -70.759111
  - 43.0765663
  - -70.7586375
  - 43.0769164
publishable: true
held_reason: null
footprint_problem: unsure-match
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

# 84003228 — Franklin Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Identity: assumptive identity_held split-footprint.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1879 massive 3-story Victorian brick commercial block, Congress St south main facade, Vaughan Mall west, Fleet east; ground shops altered, central Congress entrance carved stone pilasters, paired arched windows 3rd story, single/paired arched 2nd, granite lintels west, corbelled cornice, plain brick parapet with Franklin 1879 plaque (pediments removed post-1920), U-shaped rear wings/vent shaft. Photo1 west+Congress viewed.

## Match decision

REJECTED top baf1d9df J.J.Newberry 2080m2 merged ML footprint north/east overlapping rear; Franklin fills southerly block facing Congress. Chosen cf183f7e (36.8,3.2m,356m2,ht13.8) + eaa9f49c (27.4,12.6m,399m2) adjacent halves forming 31x23m block, assumptive identity_held (split footprint).
Anchor = footprint ring vertex-mean (-70.75887935, 43.076739538), never the NRHP point (-70.75910789099999, 43.07679071900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 34.6deg, 31x23m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/dormers as documented; lettering not modelled.

Heights eave 12.5 m / total 13.2 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Fix round (`rounds/stage-5.gltf`, addressing judge largest discrepancy): U-plan rear built: front block + two rear wings with open ventilation shaft between (was solid 31x23m block), rear/shaft elevations fenestrated; Congress fenestration paired 3rd-story arches and alternating paired/narrower-single 2nd story, sides paired/single; centre shopfront removed so door no longer overlaps.

## Judge reviews

# Judge review — 84003228 Franklin Block
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 3/3/3/4/3 = 3.20
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Solid 31x23 m block omits the U-shaped rear wings/ventilation shaft, and uniform single arches replace paired 3rd-story and alternating single/paired 2nd-story windows.
footprintProblem: complex

Massive 3-story brick block, parapet/cornice bands, plaque panel, central Congress entrance pilasters and shopfronts are present.
Fenestration is over-regularised: 9 identical arched bays on Congress and 7 on each side, losing the paired/narrower-single pattern in text and photo.
Center ground-floor shop window overlaps the central door; rear elevation is blank despite the U-plan rear wings.
Brick palette and 12.5/13.2 m heights suit the block and Overture height.
Identity assumptive split footprint (two GERS halves) after rejecting the merged Newberry footprint; rear U-plan unverified in model.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Split-footprint identity remains assumptive and the model underfills the combined footprint by ~1.5 m at each side; trim bands bridge the ventilation-shaft mouth.
footprintProblem: complex
Improvement vs prior 3.20: U-plan rear wings with open fenestrated shaft replace the solid block, Congress paired 3rd/alternating 2nd-story arches restored, centre door/shopfront overlap removed.
No regression: paired/single rhythm is documented, not irregular complexity. Plaque panel, pilasters, brackets and brick palette read correctly.
