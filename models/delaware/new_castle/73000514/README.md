---
nrhp_ref: '73000514'
name: Cochran Grange
state: delaware
county: new_castle
city: Middletown
address: W of Middletown on DE 4
gers_id: da4ba9ec-fa45-4a81-a3f4-ed9813a532db
overture_version: 2
status: held
lon: -75.73607533846153
lat: 39.44342356923077
eave_height_m: 7.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000514
anchor:
  lon: -75.73607533846153
  lat: 39.44342356923077
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000009e7ae801def52c0e283e85ac5b843408aa5ed0420ef52c072bad16cc3b843404aeaa97a1eef52c04b1fbaa0beb8434039888cfd1bef52c0a9abf188c0b84340e0c95d3a1cef52c00ecd8646c1b843401ca32bc71aef52c0257fe662c2b8434094f36a2519ef52c06ac8d34dbdb84340b82baa3418ef52c0516c6006beb843401c78b5dc19ef52c06d59be2ec3b84340407caa541aef52c00dc74ed3c2b843409f98501c1bef52c048911040c5b84340dfc6c1001def52c0ba0a73ccc3b8434009e7ae801def52c0e283e85ac5b84340
  bbox:
  - -75.7363293
  - 39.4432771
  - -75.7358524
  - 39.4435228
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000514 — Cochran Grange

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos p.1 viewed. Quoted: 'five-bay, two-story structure, with a main block ... a two-story wing to the left of the main block'; 'brickwork ... flemish bond on the facade'; 'two-story porch with its provincial square paneled Doric pillars'; 'surmounted by a square, flat-roofed cupola'; 'roof ... nearly flat ... originally tin'; ceilings 'eleven feet high' main, wing 'eight feet'. Photo: dark brick, white trim/shutters, cupola, screened wing porch.

Identity confidence: confident — exact/near-exact Overture name "Cochran Grange", top candidate score 47.5, dist 17.5 m, area 480.1 m2, evidence ['dist 17.5m', "name-sim 1.00 'Cochran Grange'"], sources ['OpenStreetMap', 'Microsoft ML Buildings']. Match decision: accept top candidate (score >= 34); no reassignment. NRHP point [-75.73604821199996, 39.44316153900007] (never the anchor). Anchor = footprint ring vertex-mean (-75.73607533846153, 39.44342356923077), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Main 5-bay 2-storey brick block with near-flat hip roof and square cupola, lower 2-storey wing, rear south extension filling merged footprint (porches/additions inferred), 2-storey front porch.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, chimneys/dormers/porches as documented.

Heights: eave 7.2 m, total 11.4 m. Main eave 7.2 m (two 11 ft ceilings + structure), cupola top 11.4 m, from text/photo; Overture height 5.98 m below eave, not used.
Uncertainties: unseen elevations follow documented bay rhythm; footprint_problem=merged — merged/oversize footprint portions are modelled as lower inferred wings/extensions and flagged, not asserted as nomination fabric. Status held pending independent judge.

## Stage 5 (fix tranche NF3)
Judge largest discrepancy: huge inferred rear extension and pyramid cap on the documented square flat-roofed cupola distorted the near-flat-roofed main block. Fix: cupola pyramid replaced with a flat slab cap (top 11.0 m; sculpt TOTAL updated 11.4->11.0) over a trim cornice band, paired cupola windows kept; main hip rise flattened (7.2->7.95 m, larger inset) and wing hip likewise (5.9->6.5 m) for the documented nearly-flat roof; inferred rear range cut from 19 m/eave 4.6 m to 11.5 m/eave 3.3 m one-storey with a single window row; front porch round columns replaced with documented square paneled Doric pillars; screened wing porch added (pale screen wall, dark screened openings, per photo); chimney heights reseated on the flatter roofs. Regular 5-bay front/3-bay wing rhythm unchanged. Rendered and viewed vs photo: flat cupola and near-flat roof read correctly, rear range subordinate. candidate.gltf copied byte-identical to rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge review — 73000514 (tranche NJ6, separate critical judge)

Final scores: 3.0/3.5/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Huge inferred rear extension and pyramid cap on the documented square flat-roofed cupola distort the near-flat-roofed main block.
footprintProblem: merged

Identity confidence: Confident: exact Overture name 'Cochran Grange', score 47.5 despite 17.5 m point distance.

Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Massing: 5-bay 2-storey main block, lower wing, low hip and cupola present, but roof rise/cupola pyramid and 19 m rear range exceed photo/text. Openings: regular 5 bays, centre door, 3-bay wing, paired cupola windows match. Features: two-storey porch columns and wing porch present; square paneled Doric/screened detail and flat cupola roof missing. Materials: dark Flemish-bond brick palette with pale trim/shutters. Footprint: merged/oversize, rear extension inferred.
Evidence: README.md + sculpt.py read; cached nomination Text/Photos in cache-NC7 viewed; candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ6/73000514.png and viewed. Pass bar mean >=3.5, no category <3, footprint >=3.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Inferred rear range, though cut to one storey, still extends the merged footprint well beyond the documented main-block-plus-wing, and rear elevations are blank.
footprintProblem: merged
Justification: Stage-5 fix addressed the named discrepancy: cupola pyramid replaced by documented square flat slab cap with cornice and paired windows, main/wing hip rises flattened to the documented nearly-flat roof, rear range cut to 11.5 m one-storey subordinate, square paneled Doric pillars replace round columns, screened wing porch added. Regular 5-bay front/3-bay wing rhythm preserved, no regression; dark brick palette with pale trim in script (render washes tan). Mean 3.4 is just below the 3.5 pass bar and footprint remains merged with invented rear fabric, hence HELD despite no category below 3. Identity confident: exact Overture name 'Cochran Grange', score 47.5 despite 17.5 m point distance. candidate.gltf byte-identical to rounds/stage-5.gltf (cmp verified); rendered to judge-scratch-NR3/73000514.png and viewed vs cache-NC7 nomination photo.
