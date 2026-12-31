---
nrhp_ref: '02000745'
name: House at 320 West Eighth Street
state: arizona
county: pinal
city: Casa Grande
address: 320 W. Eighth St.
gers_id: 0b683e60-4a1e-4a9a-b3fc-c398db5ac6f7
overture_version: 2
status: held
held_reason: 'identity_held: assumptive nearest <=25m'
lon: -111.75707997
lat: 32.88076693
eave_height_m: 3.4
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000745
sculpt: sculpt.py
anchor:
  lon: -111.75707997
  lat: 32.88076693
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b97e0bfc72f05bc0a4ac3a06bf7040401134661275f05bc0f27794efbe704040d05be10275f05bc029f922ebba7040404206f2ec72f05bc0476ef200bb704040b97e0bfc72f05bc0a4ac3a06bf704040
  bbox:
  - -111.7571455
  - 32.8807043
  - -111.7570145
  - 32.8808296
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: assumptive nearest <=25m'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000745 — House at 320 West Eighth Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix (judge scores/verdict in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

Bungalow/Craftsman native fieldstone house, little over 1000sqft, side-gabled asphalt roof, porch running length of front facade elevated and open on three sides, shed porch roof integral extension of gable, heavy timber posts with caps dividing facade into five bays, wood gable siding/windows. Photo: stone walls, full-width porch under broad roof (later Clip Joint sign not modelled). Front modelled on long -v face per photo form.

## Match decision

Chosen GERS `0b683e60-4a1e-4a9a-b3fc-c398db5ac6f7` v2, score 32.4, dist 7.6 m,
area 161.5 m², sources OpenStreetMap, Microsoft ML Buildings.
score 32.4, dist 7.6m, area 161.5m2 incl full porch; no near rival (next 241m away in candidate list). Porch strip within footprint, main stone wall recessed behind posts.
Next candidate: 45f7c51a-bc8a-449d-8f81-0972669bb016 score 0.0 dist 273.9 m area 1232.0 m².
Identity: identity_held: assumptive nearest <=25m; front-face orientation inferred.
Anchor = footprint ring vertex-mean (-111.75707997, 32.88076693), never the NRHP point [-111.75722328299997, 32.88071811100008].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at -88.6°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

5. Fix round (stage-5, addressing JUDGE.md largest discrepancy): Added documented exterior fieldstone chimney on rear facade projecting through gable roof slope (cap+flue, total height now 6.5 m), second French entry door (two documented, flanking 4/1 windows), and wood gable siding distinguished from fieldstone walls. Regression: five-bay porch/posts unchanged, no invented signage.

Palette WALL [0.5, 0.42, 0.34] texture stone, ROOF [0.3, 0.28, 0.26], ACCENT [0.16, 0.14, 0.12]
— chosen to read as the documented material, not generic tan.
Heights eave 3.4 m / total 5.7 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000745 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 4/3/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: documented exterior fieldstone chimney on the rear facade projecting through the gable is missing, and only one of the two French entry doors is modelled
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Native-fieldstone Bungalow/Craftsman house: side-gabled asphalt roof, full-front elevated porch open on three sides, integral shed porch roof, five bays of heavy timber posts with caps on tapered stone piers, 4/1 front and 2/1 side/rear windows, wood gable siding. Model's full-width porch, five posts/caps, elevated base and shed roof match photo massing well; stone palette is in sculpt.py (render tan). But rear chimney absence and single door are concrete Section 7 misses; gable wood siding not distinguished. Footprint 161.5 m2 including porch, assumptive, front inferred. Contemporary barber sign correctly not modelled.

## Regression / detail check
No over-complication; windows regular. Detail check fails on chimney silhouette; no invented signage (correct to omit Clip Joint sign).

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: side/rear windows render as bowtie/X shards and fieldstone texture is flat despite correct palette
footprintProblem: none

### Critique
Side-gabled fieldstone bungalow with full-length elevated porch on heavy posts dividing five bays, integral shed porch roof, wood gable siding now distinguished, two French entry doors, and the documented exterior fieldstone chimney projecting through the rear gable slope with cap/flue. Stone/asphalt palette from README/sculpt.py is correct (renderer tan-blind).

### Regression / detail check
Regression vs stage-3: chimney, second French door and gable siding are documented; five-bay porch unchanged, no barbershop signage/pole invented. Detail check: chimney silhouette correct, window regularity weakened only by shard rendering.
