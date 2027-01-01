---
nrhp_ref: '94001636'
name: Harrison, William G., House
state: georgia
county: berrien
city: Nashville
address: 313 S. Bartow St.
gers_id: 82fe8e70-0aad-47e5-a86c-29dffec6f9ee
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.25155605
lat: 31.2042194
eave_height_m: 4.7
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001636.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001636.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001636
sculpt: sculpt.py
anchor:
  lon: -83.25155605
  lat: 31.2042194
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fa4be6b317d054c09e5104824a343f407b1e92101bd054c033af7ec74b343f4039a231491bd054c04219f4ef44343f40b8cf85ec17d054c0aebb79aa43343f40fa4be6b317d054c09e5104824a343f40
  bbox:
  - -83.2516654
  - 31.2041575
  - -83.2514467
  - 31.2042813
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001636 — Harrison, William G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3/2.5/3/3/3.5 = 3.0 HELD (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1904 one-story Queen Anne cottage, Folk Victorian detailing (Photos 1-2 viewed): multi-gabled roof with pyramidal main mass, three interior corbelled brick chimneys, white shiplap siding, masonry foundation, tripartite louvered gable vents, L-shaped front porch with turned posts, brackets and spindlework, shuttered 2/2 windows, tall (14 ft) ceilings.

## Match decision

Chosen GERS 82fe8e70-0aad-47e5-a86c-29dffec6f9ee v2, score 54.5, dist 1.1 m, area 228.2 m², name 'William G. Harrison House', OpenStreetMap + Microsoft ML, margin 44.4. Identity confidence high. No duplicate GERS.
Anchor = footprint ring vertex-mean (-83.25155605, 31.2042194), never the NRHP point
(-83.25155588799998, 31.20428238200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.62×19.67 m frame (u at 83.7°), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, vents/signs as documented; lettering not modelled.
5. Fix (judge largest): oversized steep pyramid (to 8.6 m) replaced by lower hip main mass (ridge 7.6 m) with projecting gable bays raised (7.4/7.5 m) so they read against it; three chimneys now modest dark-brick (0.60 m, to 8.2 m, was white 0.75 m to 9.0 m); dark shutters added front/south/north with a third north window; tripartite gable vents as three louver slots (were discs).

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: porch brackets simplified to spindle band; rear ell/screened porch not separately massed (inside rectangular footprint); gable-bay placement from Photos 1-2.
Mapillary not used — NPS text/photos were sufficient (Baker courthouse: NPS photos
not digitized, front checked against cached Wikimedia Commons photo).

## Judge reviews

Judge: j-ga8a (separate agent 4d8c10e9-246d-4a11-9f6c-244977e9944b, not sculptor). Evidence: nomination Section 7 text + cached Photos/montage in cache-ga8a (80004443: NPS photos not digitized, cached Wikimedia front photo) vs candidate.gltf render (pipeline/render_gltf_png.py) and sculpt.py palette/features. Pass bar mean>=3.5, none<3, footprint>=3. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2.5/3/3/3.5 = 3.0
Verdict: HELD
Largest discrepancy: oversized steep pyramidal roof overwhelms the multi-gabled cottage and submerges the projecting gable bays seen in Photos 1-2; three chimneys are white wall-material and too tall instead of modest corbelled brick.
footprintProblem: none

Critique: One-story Queen Anne/Folk Victorian massing, L-shaped porch with turned posts and spindle band, projecting gable bays, masonry foundation and white shiplap/grey roof palette are present. But side fenestration is sparse (two windows vs shuttered rhythm in Photo 1), shutters absent, tripartite louvered gable vents are discs, porch brackets simplified, and rear ell/screened porch is not separately massed inside the rectangular footprint. Name match score 54.5/dist 1.1m; rectangular footprint includes porch, fit adequate.
Regression/detail check: windows regular where present but too few; silhouette errors are roof pyramid scale, chimney height/colour, disc vents vs tripartite vents. No invented signage/dormers.

Final re-judge (stage-5): rj-ga8a (separate agent 41118e78-4e9e-4b76-a476-790d8516de42, not sculptor, not stage-3 judge). Evidence: nomination Section 7 text + Photos PDF viewed (cache-ga8a not found on disk; NPS Text/Photos PDFs re-fetched sequentially cache-first to /tmp/rj-ga8a/cache; 80004443 NPS photos not digitized, text-only, front per README's cached-Wikimedia description not re-viewed) vs candidate.gltf (=rounds/stage-5.gltf, byte-identical) render via pipeline/render_gltf_png.py, stage-3 render for regression, and sculpt.py palette/features. Pass bar mean>=3.5, none<3, footprint>=3. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3/3.5/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: lowered main hip still overwhelms the multi-gabled cottage in render and partly submerges the projecting gable bays (Photos 1-2); L-porch spindlework/brackets simplified and rear ell/screened porch not separately massed inside the rectangular footprint.
footprintProblem: none

Critique: Stage-5 fix lands in part: oversized pyramid replaced by lower hip with raised gable bays, three chimneys now modest dark brick, dark shutters plus third north window, tripartite louver vents as slots not discs. One-story Queen Anne/Folk Victorian massing, L-porch with turned posts/spindle band, masonry foundation, white shiplap/grey roof present. Side fenestration still sparse versus shuttered rhythm in Photo 1. Name match score 54.5/dist 1.1m; footprint includes porch, fit adequate.
Regression/detail check: windows regular where present, chimney/vent silhouette defects fixed stage-3->5, no invented signage/dormers; mean 3.4 < 3.5, held for roof/gable-bay proportion.
