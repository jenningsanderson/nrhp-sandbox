---
nrhp_ref: 87001472
name: Gray, Joseph H., House
state: nevada
county: washoe
city: Reno
address: 457 Court St.
gers_id: 3d400773-1b14-4431-92d3-8f4c34eecab5
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81874284166668
lat: 39.523040775
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001472.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001472.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001472
anchor:
  lon: -119.81874284166668
  lat: 39.523040775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000090108a5267f45dc023e1d638f6c24340faa69f2669f45dc01dc87a6af5c24340c56b031c67f45dc03b06bf68eac243402c9ca4f963f45dc093d5becaebc2434085e16def64f45dc02b4025f8f0c24340d24d075765f45dc0c6d6d8caf0c24340b4626ead65f45dc0722e6a9cf2c243404fdf7c3466f45dc02b0cdb60f2c2434025a5ea6866f45dc0183f8d7bf3c2434079ee981565f45dc02a34b511f4c24340b41ab73d66f45dc08c570f4efac24340728115f167f45dc069f7f58df9c2434090108a5267f45dc023e1d638f6c24340
  bbox:
  - -119.8189179
  - 39.5227786
  - -119.818602
  - 39.5232637
publishable: false
footprint_problem: merged-footprint
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001472 — Gray, Joseph H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

c.1911 two-story wood-frame Colonial Revival/Queen Anne massing, raised rubble foundation, asphalt shingle gable+hip roof extended eaves exposed rafters, first-story open shed porch paired Tuscan columns shallow balustrade, weatherboarding cornerboards, 2/2 sash, projecting pedimented entrance porch paired Tuscan columns (Section 7; photo south elevation).

Cache: `cache-tranche2-5b/87001472-Text.pdf`, `87001472-Photos.pdf`, `87001472-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

REASSIGNED merged: top 'Promenade On the River' 2861 m2 rejected as apartment complex; chosen 761 m2 candidate (score 34.7, 5.3 m) merged row, model house at south end, footprintProblem merged-footprint, anchor unverified. Anchor = footprint ring vertex-mean (-119.8187428, 39.5230408),
never the NRHP point. Footprint 761 m2, score 34.7, dist 5.3 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 4 front bays, 3 side/rear bays, 2 floor(s),
   rect openings, features ['porch', 'portico2p', 'chimney'].
3. Materials/refinement: palette/texture (clapboard), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.2 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 6.707992076873779 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled to 10.3x11.8 m and shifted to south end of merged footprint, raised rubble foundation, front cross-gable for gable+hip roof. Merged flag retained.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 87001472 Gray, Joseph H., House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/87001472-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/3.0/3.5/2.0 = 2.70
Verdict: HELD
Largest discrepancy: House modelled 16.7x21.4 m filling a merged row footprint; raised rubble foundation and gable+hip roof combination do not read, porch/portico proportions swamped.
footprintProblem: merged-footprint

## Assessment
Two-story weatherboard massing, shed porch and pedimented entrance porch are present, but at merged-row scale in the wrong part of the footprint.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to 10.3x11.8 m and shifted to south end of merged footprint, raised rubble foundation, front cross-gable for gable+hip roof. Merged flag retained.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to 10.3x11.8 m and shifted to south end of merged footprint, raised rubble foundation, front cross-gable for gable+hip roof. Merged flag retained.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

