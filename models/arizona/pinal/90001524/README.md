---
nrhp_ref: '90001524'
name: Coolidge Woman's Club
state: arizona
county: pinal
city: Coolidge
address: 240 W. Pinkley Ave.
gers_id: 09099fb4-4e69-4090-9fa9-13ee6031d2dc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.5190633
lat: 32.9789661
eave_height_m: 4.2
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001524
sculpt: sculpt.py
anchor:
  lon: -111.5190633
  lat: 32.9789661
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000d4ba88537e15bc00ea551dc4c7d4040e4fca8e136e15bc03824ffdd4c7d4040617ab1e636e15bc00ba7165b527d40407e5f121d38e15bc0b8a8bb57527d4040b4ffa61c38e15bc00cefcdca517d4040ad399be939e15bc024319cc6517d4040fa1bfee439e15bc0c7dee6e84c7d40401eb0613c39e15bc0f05d94ea4c7d404089f08a3b39e15bc0cda156e24b7d4040788bd18437e15bc0b55f88e64b7d40400d4ba88537e15bc00ea551dc4c7d4040
  bbox:
  - -111.5191597
  - 32.9788783
  - -111.5189747
  - 32.9790758
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001524 — Coolidge Woman's Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

1928 Spanish Colonial Revival clubhouse by C. Louis Kelley, Section 7 + photos: rectangular 67x34 ft adobe, rock foundation, pebble-dash stucco, low-pitch gable roof wood shingles, south main facade with French-door windows with iron balconies flanking iron-grilled front door, wrought-iron lantern, 'COOLIDGE WOMAN'S CLUB' lettering in front gable; west facade 2 small + 3 larger windows, east 2 small + side door + 3 larger. Footprint includes later addition massing.

## Match decision

Chosen GERS `09099fb4-4e69-4090-9fa9-13ee6031d2dc` v4, score 36.8, dist 3.2 m,
area 330 m², sources Microsoft ML Buildings, margin 9.8 over next
candidate (score 27.0, 128 m²).
awaiting judge; footprint 330m2 vs 67x34ft (212m2) original - addition included. Anchor = footprint ring vertex-mean (-111.5190633, 32.9789661), never the NRHP point
(-111.51908438099997, 32.97908724700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at -89.7°,
   modelled extent 21.8×17.1 m, front +u), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.88, 0.8, 0.68, 1] / roof [0.45, 0.36, 0.3, 1] / accent [0.22, 0.24, 0.26, 1], texture stucco,
from the documented materials above (not generic tan). Heights eave 4.2 m /
total 6.8 m from nomination form, photo proportion and Overture height
3.7105884552001953. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): shrank 330 m2 outline to documented 67x34 ft clubhouse, low-pitch gable (total 6.8->5.9 m), front gable lettering band, French doors with iron balconies, lantern, documented 2-small+3-large side windows. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 90001524 Coolidge Woman's Club

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: 330 m2 footprint with addition modelled whole vs 67x34 ft (212 m2) clubhouse; south front gable with lettering, French doors and iron balconies not legible
footprintProblem: too-big

## Critique
Long stucco block under a gable roof matches in general, and sign band/balcony rails exist in code, but render roof is steep/dark vs low-pitch wood shingles, front-gable composition is lost, and documented west/east window counts (2 small + 3 larger) are not readable. Pebble-dash stucco palette plausible.

## Regression / detail check
Openings sparse; silhouette gable correct but pitch/front feature wrong, signage band present without legible lettering, no chimney/dormer expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: 330 m2 footprint with addition vs 67x34 ft (212 m2) clubhouse caps fit; south front gable lettering, French doors with iron balconies and lantern not legible, front features mangled black
footprintProblem: too-big

### Critique
Long stucco block and lower-pitch gable improve stage-3, pebble-dash stucco palette plausible. Documented west/east counts (2 small + 3 larger), iron-grilled door and front-gable composition do not read in render; roof still steep/dark slab.

### Regression / detail check
Regression/detail: shrink is improvement but front French-door/balcony/lettering detail is lost/mangled vs evidence, side openings sparse/irregular. Black mangled shapes at front; no chimney/dormer expected.
