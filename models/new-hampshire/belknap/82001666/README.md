---
nrhp_ref: 82001666
name: Kimball Castle
state: new-hampshire
county: belknap
city: Gilford
address: Locke's Hill Rd.
gers_id: 53cd1295-edc4-4eec-99da-33385907da36
overture_version: 2
status: finished
held_reason: null
lon: -71.37934491666667
lat: 43.5835908
eave_height_m: 9.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001666.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001666.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001666
sculpt: sculpt.py
anchor:
  lon: -71.37934491666667
  lat: 43.5835908
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000089c855d144d851c0b5c6fbccb4ca454070c2ce5e47d851c0798e6dbeb6ca4540f3cb608c48d851c0e6acf47fb3ca4540bee94c9047d851c0570cb2c0b2ca4540f358333248d851c00beb6b02b1ca454077e162a046d851c0d6c33cd0afca454089c855d144d851c0b5c6fbccb4ca4540
  bbox:
  - -71.379428
  - 43.5834904
  - -71.3792003
  - 43.5837019
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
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

# 82001666 — Kimball Castle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story random-rubble stone Medieval Revival main house north, 1-story connector, 2-story kitchen wing south; cut-stone stepped parapets hiding shallow hips, large corner chimneys with metal caps; buttressed 2-story west entrance porch, open arched first story, copper-walled upper sitting room with battlements and west oriel; 3-bay north/east facades, large arches below double windows above; kitchen wing segmental-arch first-floor and double arched second windows, south doors under shingled overhang. Photo 2 (west/south) viewed; aerial Photo 1 viewed. Service buildings/gazebo not modelled (matched castle only).

## Match decision

CONFIDENT exact-name candidate 53cd1295 score55, polygon-overlap 1.00, name-sim 1.00, area233m2 (dist80.1m is to NRHP complex point, not building); other candidates are service buildings, rejected by name/size.
Anchor = footprint ring vertex-mean (-71.37934491666667, 43.5835908), never the NRHP point
(-71.37875400785312, 43.582890086860886).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/steps as documented;
   lettering/sign text not modelled.
5. Stage-5 fix (`rounds/stage-5.gltf` = candidate): stepped parapets rebuilt as three shrinking stone tiers per edge (not flat bands), corner chimneys reduced from eight to three large stone chimneys with caps, copper oriel/upper porch/battlement merlons in verdigris copper (accent=copper, glass dark), stepped stone buttresses, kitchen segmental/double-arched windows differentiated; 3-bay rhythm kept regular.

6. Stage-6 fix (`rounds/stage-6.gltf` = candidate): copper-green kitchen-door regression fixed — doors modelled explicitly in dark roof material with stone lintel (the `door` kind is hard-wired to accent=verdigris copper); kitchen segmental windows made wide/low with transom bar vs paired narrow-tall double arches with centre stone mullion; main/kitchen hip ridges raised to clear stepped parapets.

Heights eave 9.0 m / total 11.5 m. Eave 9.0/total 11.5m from 2.5-story form, parapet/chimney proportion in Photo 2; Overture height 13.36 not used directly.
Gaps/inference flagged in match decision; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001666 Kimball Castle
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Model stepped parapets as stone steps (not bands plus eight corner chimneys) and copper oriel/battlements in copper color.
footprintProblem: complex
Main house, connector and kitchen wing blocks follow exact-name footprint, but shallow hips read as flat roofs behind parapets.
Three-bay arched openings are regular; kitchen south doors and double/segmental windows are simplified to generic arches.
Oriel is a white accent box, battlements/buttresses absent, and corner chimneys are multiplied beyond documented large chimneys.
Identity confident by name/polygon overlap; complex service buildings correctly excluded.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Fix copper-colored kitchen doors (shared accent) and differentiate kitchen segmental/double windows more clearly.
footprintProblem: complex
Stepped parapets now read as shrinking stone tiers, corner chimneys are reduced to three large stone stacks, and copper oriel/battlements/buttresses improve the silhouette; 3-bay arched rhythm is regular. Regression: accent material makes kitchen doors copper-green, and shallow hips still read flat behind parapets. Improvement from prior mean 3.20, still below bar.

## Re-judge after stage 6
Re-judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Stepped parapet tiers still read as thin rails and shallow hips as flat dark slabs; random-rubble stone texture absent.
footprintProblem: complex
Stage 6 fixes the stage-5 regression: kitchen doors are now dark timber with stone lintels, copper is confined to oriel/battlements, and wide/low segmental windows with transom are clearly differentiated from paired narrow double arches with centre mullion. Raised hip ridges clear the parapets and 3-bay rhythm stays regular, no regression vs stage 3. Improvement from stage-5 mean 3.40, now above bar.
