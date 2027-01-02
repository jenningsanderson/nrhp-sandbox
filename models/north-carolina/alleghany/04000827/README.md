---
nrhp_ref: 04000827
name: Rock House
state: north-carolina
county: alleghany
city: Roaring Gap
address: 7 Chestnut Ln.
gers_id: eaa23a6c-f836-48d0-a794-f847fde0657b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; score<34; nearest<=25m with matching road/address, identity
  held
lon: -80.96275555
lat: 36.41306642
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000827.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000827.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000827
  nc_hpo_nomination: https://files.nc.gov/historic-preservation/nr/AL0264.pdf
sculpt: sculpt.py
anchor:
  lon: -80.96275555
  lat: 36.41306642
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000de8c3ff69f3d54c08be07f2bd9344240de78d21d9f3d54c0a913d044d834424015223bca9c3d54c023c1afecdd3442401c2d62339b3d54c08fd9fe3adc344240c931a3699a3d54c0aca4ba25de344240044a54b99a3d54c0bd0974dcdf344240b69267a89b3d54c07b8a77dbe03442402df1db6b9c3d54c08738317fe034424009bc38969c3d54c027446568e1344240631e43119c3d54c0fd625babe2344240c1c41f459d3d54c0e5be30f4e334424098cfa8af9d3d54c003d8dbc1e3344240df3653219e3d54c027e208ade2344240e4c578839e3d54c0d36de415e3344240492c29779f3d54c02de7f7a2e23442408b32c0aa9f3d54c08c65fa25e2344240d8cf07709f3d54c0b74604e3e03442406eac1ff69d3d54c0a60f5d50df3442409d1617a29e3d54c04178fefede344240fb2c85f6a03d54c09d4b7155d9344240603aaddba03d54c08b5649bfd8344240de8c3ff69f3d54c08be07f2bd9344240
  bbox:
  - -80.9629494
  - 36.41285
  - -80.9625496
  - 36.4132066
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; score<34; nearest<=25m with matching road/address, identity
    held
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000827 — Rock House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

ca.1929 Rustic Revival (Northup & O'Brien), ~9,000 sq ft rambling T-plan of four gabled wings (living/dining/bedroom/kitchen-sunroom); one-story rough-faced randomly-coursed mortared stone front (west) elevation, two-story frame rear with chestnut-bark siding and stone end walls, flat slate tile roof, two original massive rock chimneys plus modern kitchen rock chimney, pentagonal main-entry porch with heavy posts/curvilinear braces on west, rear living-room porch, nine-bay bedroom wing with two-tier east porch, glazed double doors, varied porches/terraces/decks. NPS PDFs not digitized; NC HPO nomination PDF (AL0264) Section 7 read.
Evidence quality: NC HPO nomination text (NPS not digitized); no photos viewed. Mapillary not used.

## Match decision

Chosen GERS `eaa23a6c-f836-48d0-a794-f847fde0657b` v4, score 31.6, dist 8.4 m,
area 600.7 m², sources Microsoft ML Buildings.
score 31.6 (<34), nearest 8.4 m, area 600.7 m2, 22-vertex rambling outline; next candidates 156/74 m2 at 31 m rejected as garage/servant's quarters-scale outbuildings north of house. Size/rambling plan converge with 9,000 sq ft house; Chestnut Ln address.
Anchor = footprint ring vertex-mean (-80.96275555, 36.41306642), never the NRHP point
(-80.96254603099999, 36.41316091400006).
Identity held: score<34; nearest<=25m with matching road/address, identity held.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 56.3°, 34×22 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.

Heights eave 4.6 m / total 7.4 m inferred from documented storey
count and form (Overture height: 5.5452141761779785). Palette WALL [0.45, 0.36, 0.28, 1],
ROOF [0.32, 0.34, 0.36, 1], ACCENT [0.55, 0.5, 0.44, 1], texture stone.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — alleghany/04000827 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 2.5/2.5/3/3/2.5 = 2.7
Verdict: HELD
Largest discrepancy: Four invented wing boxes span u -24..14 m and v -13..15.2 m, overshooting the stated 34x22 m frame and not locked to the 22-vertex rambling footprint; nine-bay bedroom wing is reduced to four bays.
footprintProblem: wrong-shape

## Critique
Massing/roof: four gabled wings gesture at the T-plan, but arrangement/heights are conjectural (bedroom eave 5.6 m/ridge 7.8 m exceeds stated total 7.4 m; chimneys to 9.0 m) and one-story stone front vs two-story frame rear is not legible. Openings: sparse and generic — living wing 5+5, bedroom 4x2, dining/kitchen single doors; glazed double doors and most elevations missing/blank. Features: three rock chimneys present; pentagonal entry porch is a rectangular slab, two-tier east porch is one deck, curvilinear braces/terraces absent. Materials: all-stone walls erase chestnut-bark rear siding and stone end walls; slate roof correct. Footprint: score 31.6 identity-held; 600.7 m2 rambling outline plausibly the house but model plan area/extent does not fit it.

## Regression / detail check
Regression/detail: porch slabs and oversized wing boxes are simplification, not regression, but silhouette is generic lodge, not this house. Fix: trace wing massing to footprint vertices, restore nine-bay rhythm, differentiate stone/bark materials.
