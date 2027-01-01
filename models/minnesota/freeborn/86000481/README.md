---
nrhp_ref: '86000481'
name: Paine, H. A., House
state: minnesota
county: freeborn
city: Albert Lea
address: 609 W. Fountain St.
gers_id: 88ba3b8e-6eae-4802-a013-dc63c8c571d6
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive 33.8/6.2m; address conflict'
lon: -93.37577287
lat: 43.65132281
eave_height_m: 7.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000481.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000481.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000481
sculpt: sculpt.py
anchor:
  lon: -93.37577287
  lat: 43.65132281
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000047f7bd970c5857c070f9febc5fd34540707033260e5857c070f9febc5fd34540707033260e5857c02f2416e75ed3454070cc576e0e5857c02f2416e75ed3454070cc576e0e5857c01eabef575cd34540b148b8350e5857c01eabef575cd345407ca823360e5857c0cce0deeb5ad3454089a4ccbc0b5857c0cce0deeb5ad3454089a4ccbc0b5857c0479a2e7a5dd34540bfe83c740b5857c0b2da57795dd34540f488d1730b5857c06a0eb5125fd34540e8363c180c5857c06a0eb5125fd34540534953f30b5857c0fffb9d375fd34540dcd039e40b5857c03ae63c635fd345400034efdd0b5857c0880dbb945fd3454024aeade90b5857c010f1c5cd5fd34540067ef9090c5857c0b71b8ef85fd34540dc2c5e2c0c5857c0edd22b0a60d34540a6badb500c5857c0ab11b00c60d34540112917740c5857c0641d33f55fd3454047f7bd970c5857c070f9febc5fd34540
  bbox:
  - -93.3758808
  - 43.6512122
  - -93.375699
  - 43.6513687
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive 33.8/6.2m; address conflict'
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000481 — Paine, H. A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

H.A. Paine House, three-story Queen Anne, irregular massing, complicated multi-level gabled roof, 8-sided NE tower from top of 1st story above roof with plaster/half-timber 2nd + wood-panelled 3rd + pointed 8-sided cone, rusticated sandstone foundation/piers/sills, red face brick 1st story, half-timber 2nd/gables, wide jigsaw bargeboards, east open porch with Eastlake turned columns on brick piers + spool-work transom, front gabled portico, 12/12 3rd + 12/1 2nd windows (photo confirms tower, half-timber gable, porches). Text address 216 Fountain conflicts with NRHP record 609 W Fountain - flagged.

## Match decision

Chosen GERS `88ba3b8e-6eae-4802-a013-dc63c8c571d6` v2, score 33.8, dist 6.2 m,
area 215.3 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 6.2m'].
Nearest GERS 88ba3b8e score33.8 dist6.2m area215m2 irregular outline with octagonal NE tower bump matching text; assumptive <=25m, margin 1.9 over plainer 130m2 neighbour but tower-bump convergence decisive. Identity held.
Anchor = footprint ring vertex-mean (-93.37577287, 43.65132281), never the NRHP point [-93.37563639699994, 43.65137087900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.6×17.3 m block on footprint axes (u at 0°, front at +v, centre offset -1.37,-3.58), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 7.4 m / total 11.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.55, 0.32, 0.25, 1], ROOF [0.18, 0.18, 0.2, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — freeborn 86000481 Paine, H. A., House

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3/3/3/2.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: half-timber/plaster second story and gables are absent (all red brick) and identity is assumptive with address conflict (216 vs 609 W. Fountain)
footprintProblem: unsure-match

Critique: Irregular gabled massing, NE octagonal tower with pointed cone starting above first story, front portico, east porch and chimney follow Section 7/photo, and tower-bump footprint convergence supports identity despite score 33.8 / margin 1.9. Rusticated sandstone, jigsaw bargeboards, Eastlake columns/spool-work and 12/12 vs 12/1 window distinction are missing. Regression/detail: windows regular, tower cone correct silhouette, no signage invented.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
