---
nrhp_ref: '84000740'
name: Scudder, B. H., Rental House
state: arizona
county: maricopa
city: Tempe
address: 919 S. Maple Ave.
gers_id: b50345db-0329-4441-9961-a412c639f043
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9404445
lat: 33.4197595
eave_height_m: 2.9
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000740
sculpt: sculpt.py
anchor:
  lon: -111.9404445
  lat: 33.4197595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009a94826e2ffc5bc0d1cdfe40b9b540409a94826e2ffc5bc0a0e1cd1abcb540406405bf0d31fc5bc0a0e1cd1abcb540406405bf0d31fc5bc0d1cdfe40b9b540409a94826e2ffc5bc0d1cdfe40b9b54040
  bbox:
  - -111.940494
  - 33.419716
  - -111.940395
  - 33.419803
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000740 — Scudder, B. H., Rental House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Single-story rectangular prefabricated house asphalt rolled roofing, walls ~3in, low-pitched roof vertical louvered gable ventilators, central porch low roof framed gable two square posts, central door casement each side, casements around, rear screened porch. NPS Text+Photos; front east to Maple.

## Match decision

Chosen GERS `b50345db-0329-4441-9961-a412c639f043` v2, score 24.4, dist 15.6 m,
area 88.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. REJECT nearest 197m2 L footprint and duplicate eabf5f6a; choose 88.5m2 9.2x9.6m small prefab at 15.6m, north pair latitude with Mullen house, size convergence identity_held reassignment.
Anchor = footprint ring vertex-mean (-111.94044450, 33.41975950), never the NRHP point [-111.94052257499999, 33.41957707300003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): rear screened porch added; front porch gable open-framed (planes/tie beam/king post); reduced eaves.

Palette WALL [0.84, 0.82, 0.74, 1] ROOF [0.46, 0.42, 0.38, 1] ACCENT dark glass, TEXTURE clapboard.
Heights eave 2.9 m / total 4.2 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 84000740 Scudder, B. H., Rental House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity is size/latitude reassignment after rejecting nearer and duplicate candidates; rear screened porch is missing and porch gable is solid, not framed
footprintProblem: wrong-building

## Critique
Small single-story rectangular prefab, low gable roof, central porch on two posts, central door flanked by casements, side casements and gable vents match the photo in outline. Roof overhang reads heavy for the tiny house and wall/roof materials are generic. The 88.5 m2 footprint fits the type but identity remains unverified.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Casements regular; silhouette porch gable+vents correct in outline; no chimney/dormers/signage expected or modelled.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 4/3.5/3.5/3/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity is size/latitude reassignment after rejecting nearer and duplicate candidates, capping footprint fit
footprintProblem: wrong-building

### Critique
Small single-story rectangular prefab, low gable roof, central porch with open-framed gable (roof planes, tie beam, king post), two posts, central door flanked by casements, gable vents and the added rear screened porch match Section 7/photo well. Wall/roof materials remain generic for rolled roofing and thin prefab walls, and side casement rows are inferred.

### Regression / detail check
Regression vs stage-3: rear porch and framed gable improved, evidenced complexity only; casements regular, porch-gable+vent silhouette correct, no chimney/dormers/signage expected. Identity cap retained.
