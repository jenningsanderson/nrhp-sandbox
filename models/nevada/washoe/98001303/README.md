---
nrhp_ref: 98001303
name: Landrum's Hamburger System No. 1
state: nevada
county: washoe
city: Reno
address: 1300 S. Virginia St.
gers_id: 057f1c06-70b4-4870-bedf-824252623463
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.8057872
lat: 39.51154423636364
eave_height_m: 3.4
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001303
anchor:
  lon: -119.8057872
  lat: 39.51154423636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000b6476fb88ff35dc010f747ce78c14340e0ac776e90f35dc01af5b5d37bc143403fe3c28190f35dc0144ceb257cc14340aa7c748f91f35dc06d97ec8e7bc14340b0986c9791f35dc01ac7a3af7bc14340bbe12d4693f35dc03effe2be7ac143407f25a13e93f35dc092cf2b9e7ac143402c6c617193f35dc0cd5da6817ac143401abc541193f35dc0d468cdea78c14340c173efe192f35dc0da9bce0479c143407f283d7892f35dc0cf3b044477c14340b6476fb88ff35dc010f747ce78c14340
  bbox:
  - -119.8058742
  - 39.5114522
  - -119.805647
  - 39.5116012
publishable: false
footprint_problem: merged-footprint
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001303 — Landrum's Hamburger System No. 1

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1947 Valentine 'Little Chef' Art Moderne diner 10x24 ft one-story rectangular, flat roof smooth white porcelain-enameled steel panels rounded corners, green enamel entry pavilion/corner buttresses/foundation, entry pavilion curved upper edge above roof stainless door bull-nosed canopy, large fixed front window left of entry small square right, side sliders green awnings, neon belt; 216 sq ft rear addition c.1970 (Section 7; photo front).

Cache: `cache-tranche2-5b/98001303-Text.pdf`, `98001303-Photos.pdf`, `98001303-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 90, point-in, 195 m2 merged with adjacent commercial building vs diner+addition ~42 m2; model diner at NW portion, footprintProblem merged-footprint, anchor unverified. Anchor = footprint ring vertex-mean (-119.8057872, 39.5115442),
never the NRHP point. Footprint 195 m2, score 90.0, dist 0.0 m,
Overture name 'Alterations Connections', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 2 front bays, 2 side/rear bays, 1 floor(s),
   rect openings, features ['entry_pavilion', 'sign_band'].
3. Materials/refinement: palette/texture (ashlar), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 3.4 m, total 4.2 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 4.394880771636963 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled to 6.9x3.8 m, large fixed front window, small square window, green side awning, rear addition. Merged flag retained.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 98001303 Landrum's Hamburger System No. 1

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/98001303-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.0/3.0/3.0/4.0/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Diner aspect reversed (5.5x6.9 m vs documented 10x24 ft); large front window left of entry, small square right, side awnings and rear addition do not read inside merged footprint.
footprintProblem: merged-footprint

## Assessment
White porcelain-enamel Moderne form, green entry pavilion and flat roof are present; plan orientation is wrong.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to 6.9x3.8 m, large fixed front window, small square window, green side awning, rear addition. Merged flag retained.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to 6.9x3.8 m, large fixed front window, small square window, green side awning, rear addition. Merged flag retained.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

