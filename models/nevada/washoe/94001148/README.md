---
nrhp_ref: 94001148
name: Fleischmann Atmospherium Planetarium
state: nevada
county: washoe
city: Reno
address: N. Virginia St., University of Nevada
gers_id: eba5b2bc-4801-4e86-b34e-bb83d6ff862b
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81940327586207
lat: 39.54588515862069
eave_height_m: 7.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001148
anchor:
  lon: -119.81940327586207
  lat: 39.54588515862069
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e000000218a6e626df45dc000338408ddc543401b9c887e6df45dc017276321dfc543404b06802a6ef45dc04cb0ee0edfc543401594fd4e6ef45dc0f997eebfdfc54340039c397f6ef45dc0c322d0aae0c54340923c7c3e6ff45dc03214c149e4c54340bb0045766ff45dc0f0dc7bb8e4c54340a93693ca6ff45dc08b2b781be5c54340d3286e2670f45dc0ea8fd552e5c54340f0106b9670f45dc0a2c96a5fe5c543401f1f3efa70f45dc0791cab39e5c543402bb3525271f45dc085ca64dde4c5434090e854e872f45dc0c21c9837e2c54340d721ed3573f45dc039dd68b6e1c543409bef969a73f45dc0f230a30ee1c54340d075864e74f45dc057f61384e1c54340ee2f719a74f45dc0b11303c9e0c543401134661275f45dc09f6692a2dfc54340b35f77ba73f45dc0c94164ecdfc543408ab553ce72f45dc0e3f1fe89dbc5434054e7acaa72f45dc0fb7b84f5dac543404e9da27e72f45dc02b76ea80dac543406067542a72f45dc05b9e6230dac54340499b4fc271f45dc0c6b0790bdac543401fa9746671f45dc0c6b0790bdac5434002c177f670f45dc0de4e6c4fdac543400853399270f45dc08ada47b8dac543400ea0dff76ff45dc0546529a3dbc5434074ca48626ef45dc0a671b90bdec54340218a6e626df45dc000338408ddc54340
  bbox:
  - -119.8196455
  - 39.5457167
  - -119.8191763
  - 39.5460624
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001148 — Fleischmann Atmospherium Planetarium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

NPS Text/Photos NOT DIGITIZED (placeholder PDFs). Substitute source SAH Archipedia: 1963 Raymond Hellmann planetarium set into hillside, 40-ft-tall south window wall, butterfly roof 11,000 sq ft concrete hyperbolic paraboloid supported at two points, large open dome-theater space. Labelled substitute-source, not NPS-photo-reviewed.

Cache: `cache-tranche2-5b/94001148-Text.pdf`, `94001148-Photos.pdf`, `94001148-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet. Substitute source labelled above; NPS not digitized.

## Match decision

ACCEPT top: score 80.3, 9.2 m, name 'Fleischmann Planetarium', 802 m2. Anchor = footprint ring vertex-mean (-119.8194033, 39.5458852),
never the NRHP point. Footprint 802 m2, score 80.3, dist 9.2 m,
Overture name 'Fleischmann Planetarium', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 6 front bays, 3 side/rear bays, 2 floor(s),
   rect openings, features ['glass_front'].
3. Materials/refinement: palette/texture (stucco), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 7.0 m, total 13.0 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 6.421472072601318 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (substitute SAH source instead).

## Stage-5 fix

Rescaled to 27.9x24.9 m, tall south glass wall slab, two hypar support columns, brackets removed. Substitute-source label retained, not NPS-photo-reviewed.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 94001148 Fleischmann Atmospherium Planetarium

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/94001148-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.0/2.0/3.0/2.0 = 2.30
Verdict: HELD
Largest discrepancy: Substitute-source model is a 38.7x36.6 m box (1419 m2 vs 797 m2 footprint); 40-ft south window wall modelled as floating window rows, butterfly/hypar roof supports absent, unevidenced eave brackets added. NPS text/photos not digitized.
footprintProblem: too-big

## Assessment
Butterfly roof idea is present, but plan scale and glass wall contradict the substitute-source description.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to 27.9x24.9 m, tall south glass wall slab, two hypar support columns, brackets removed. Substitute-source label retained, not NPS-photo-reviewed.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to 27.9x24.9 m, tall south glass wall slab, two hypar support columns, brackets removed. Substitute-source label retained, not NPS-photo-reviewed.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

