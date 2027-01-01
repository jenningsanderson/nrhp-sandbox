---
nrhp_ref: '80002188'
name: Wolverton Public School
state: minnesota
county: wilkin
city: Wolverton
address: N. 1st St.
gers_id: af6c9c2b-0672-4ee8-89d8-da91badfdac5
overture_version: 2
status: finished
held_reason: null
lon: -96.7354745
lat: 46.5653355
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002188
sculpt: sculpt.py
anchor:
  lon: -96.7354745
  lat: 46.5653355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f627f1b9132f58c058cb9d9960484740f627f1b9132f58c038f92d3a59484740691d554d102f58c038f92d3a59484740691d554d102f58c058cb9d9960484740f627f1b9132f58c058cb9d9960484740
  bbox:
  - -96.735579
  - 46.565223
  - -96.73537
  - 46.565448
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002188 — Wolverton Public School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Wolverton School: two-story buff-brick, two rectangular wings (north 1906, south 1917) joined by recessed central hall, both wings hipped roofs (old medium hip, new low pyramidal), crosswise gable connecting wing roofs, front double doorway with arched window above, double-sash windows (old wing with transoms), stone sills/brick lintels, stone vs concrete foundations (photo: tall chimney, regular classroom windows).

## Match decision

Chosen GERS `af6c9c2b-0672-4ee8-89d8-da91badfdac5` v2, score 90.0, dist 0.0 m,
area 401.3 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in GERS af6c9c2b score90 area401m2 bbox16.0x24.9m; margin 80.1.
Anchor = footprint ring vertex-mean (-96.73547450, 46.56533550), never the NRHP point [-96.73547741199997, 46.565325030000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.9×16.0 m block on footprint axes (u at 90°, front at +v, centre offset 0.0,-0.0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 8.2 m / total 11.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.76, 0.62, 0.42, 1], ROOF [0.32, 0.3, 0.3, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — wilkin 80002188 Wolverton Public School

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 4/3.5/3/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: transoms on old-wing windows, stone sills/brick lintels and differing stone-vs-concrete foundations are not distinguished
footprintProblem: none

Critique: Two wings joined by recessed central hall, medium hip on one wing, low pyramidal roof on the other, crosswise connecting gable, central double door with arched window above, regular classroom windows, tall chimney and buff brick match text/photo. Verify hip-vs-pyramidal wing assignment against north/south in a fix round. Regression/detail: bay rhythm regular, chimney present, no dormers/signage invented.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
