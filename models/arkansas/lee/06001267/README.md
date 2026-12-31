---
nrhp_ref: '06001267'
name: Marianna National Guard Armory
state: arkansas
county: lee
city: Marianna
address: 45 W. Mississippi St.
gers_id: 8b6340ad-6c3b-425f-888d-d782ce5dcac2
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -90.75897248
lat: 34.77329042
eave_height_m: 7.5
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001267
sculpt: sculpt.py
anchor:
  lon: -90.75897248
  lat: 34.77329042
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000e9b6d1393b056c0f58590f3fe624140fb6bc37295b056c0d10bd2e7fe6241409014916195b056c05956f54df5624140868f882991b056c0e20bee62f5624140ebcac23291b056c02c7de882fa624140d3f8855792b056c01b40097dfa624140e535655d92b056c037058df4fd6241401abc541193b056c0e30632f1fd6241400e9b6d1393b056c0f58590f3fe624140
  bbox:
  - -90.7591216
  - 34.7731111
  - -90.75886
  - 34.7734055
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001267 — Marianna National Guard Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1929 two-story blond-brick Art Deco armory, front (north) section with pilastered central door, NATIONAL GUARD ARMORY concrete course, diamond brickwork, 1/1 hopper windows (front: five + door + two pairs per floor pattern), rear barrel-vaulted drill section, shed-roofed south section, east gable-roofed senior-center entrance. Photo in Text PDF viewed (NE view); Photos PDF is placeholder PNG.
NPS Photos PDF fetched cache-first is a 1.9KB placeholder PNG (not digitized as separate photos); nomination Text PDF Section 7 read, photo pages in Text PDF viewed where noted. Mapillary not used.

## Match decision

REJECTED nearest c22bc93e (score 38.1, 1.9m, 25.9x19.5m): too shallow for front+barrel+shed sections and 93ft-frontage x 134.5ft-deep lot at SE corner Mississippi/Church (Encyclopedia of Arkansas). Chosen 8b6340ad score 23.2, dist 16.8m, 653m2, 23.5x32.4m fits lot/frontage/depth. identity_held: reassignment by size/lot convergence, NPS point falls south of chosen footprint.
Chosen GERS `8b6340ad-6c3b-425f-888d-d782ce5dcac2` v4, score 23.2, dist 16.8 m, area 653.0 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-90.75897248, 34.77329042), never the NRHP point (-90.75912841799999, 34.77295947500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.5×32.4 m frame (u at 0°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 7.5 m / total 8.6 m from story count and text/photo proportion.
Palette wall [0.72, 0.58, 0.42, 1] roof [0.35, 0.36, 0.38, 1] accent [0.25, 0.27, 0.3, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — lee/06001267

Independent judge: separate agent e367586c-dea9-4e73-bcf1-fa9544d30c95 (not the sculptor). Evidence: nomination Section 7 text from cache-lee-madison, Text-PDF photo pages where rendered (Photos PDFs are placeholders), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py/README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: unverified reassigned footprint identity (chosen candidate score 23.2 at 16.8 m, NPS point outside it; nearest rejected on size/lot reasoning alone) — model may sit on the wrong building
footprintProblem: wrong-building

Two-story blond-brick front, rear drill section, shed section and east gabled senior-center entrance are present and photo-consistent in broad massing, but the drill roof reads as a plain gable/hip (barrel vault is interior; exterior form not clearly resolved), the dark accent band across the front misrepresents the diamond brickwork/inscription course, pilasters are only two strips, and front fenestration is a generic regular grid rather than the documented five-plus-door/two-pairs pattern. Identity: identity_held reassignment, not confident.

Regression/detail check: stage-1 to stage-3 comparison shows no window-regularity regression (openings remain regular rectangles); silhouette details checked against Section 7/photos — chimneys, dormers, signage/inscription bands, balconies, turret/finial and porch forms as noted above; complexity added beyond evidence is flagged in the critique where present. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
