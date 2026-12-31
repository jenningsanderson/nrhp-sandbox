---
nrhp_ref: '78000890'
name: Bank House
state: delaware
county: kent
city: Milford
address: 119 N. Walnut St.
gers_id: d7dfa98b-99ff-4bce-aae4-713c8d52c46a
overture_version: 4
status: finished
lon: -75.42819731428573
lat: 38.91551527142857
eave_height_m: 11.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000890.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000890.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000890
anchor:
  lon: -75.42819731428573
  lat: 38.91551527142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005f6c109c69db52c0b1a206d33075434018ee5c1869db52c07eb559ab2c75434084656ce866db52c0c5611f532d7543409c035f2c67db52c0948f93782f754340791cab3965db52c011c5e40d30754340de9c007965db52c075841d10327543405f6c109c69db52c0b1a206d330754340
  bbox:
  - -75.4283209
  - 38.9154257
  - -75.4280533
  - 38.9155903
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 9ffab8f3-0e47-4b08-8db4-4a46711429eb
  judge_agent: 8d79aab9-92a9-4181-bad0-7c905fbc29dd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000890 — Bank House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (awaiting independent judge).

## Evidence

NPS Text Sec.7 + Photos (facade west, portico, rear, facade+north, interiors) viewed. Quote: 'main block is three stories set on a raised basement, 42 feet by 34 feet. An attached two-story L-shaped wing, 40 feet by 18 feet, runs along North Second Street'; 'facade of the five-bay house is faced with white marble at the basement level and above this with pressed brick laid in running bond'; 'cornice of the flat roof has a heavy overhang, carved brackets'; entrance portico 'entablature of the Doric order supported by classic Corinthian fluted columns'; marble sills. Photos: 3-story brick block, white cornice, 2-column portico with steps/rail, tall sash with white lintels, lower wing to north/east, chimneys.

Match decision: Top candidate chosen: point-in-footprint, score 90.0, dist 0.0 m, area 240.4 m2; L footprint (main 11.8x14.3 m + north wing 10.5x6.9 m) matches text dims 42x34 ft main / 40x18 ft wing within ML tolerance, wing along north side as described. Identity confident.

Chosen GERS d7dfa98b-99ff-4bce-aae4-713c8d52c46a v4, score 90.0, dist 0.0 m, area 240.4 m2,
Overture height 6.032092571258545, sources ['Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.42825946799996, 38.915440500000045] (never the anchor).
Anchor = footprint ring vertex-mean (-75.42819731428573, 38.91551527142857), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/portico as documented; lettering not modelled.

Heights: eave 11.4 m, total 12.6 m. Main eave 11.4 m / cornice top 12.1 m (3 stories on raised basement), wing eave 7.6 m, from Photos proportions; Overture height 6.03 m is wing-scale, not main total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

## Judge reviews

# Judge — 78000890 Bank House (independent, did not sculpt)

Final scores: 4.0/3.5/4.0/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Main block is oversize vs. the text dimensions (modelled ~14.3x11.8 m vs. documented 42x34 ft = 12.8x10.4 m) and the wing is shorter/wider than 40x18 ft, following the ML L-footprint rather than the nomination measurements.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: confident (point-in-footprint, score 90; L-plan with 3-story 5-bay main block on raised basement and lower 2-story wing along the north street matches Sec. 7 and photos). Silhouette is right: flat roof behind a heavy overhanging cornice with brackets on the facade, white marble basement band, 2-column entrance portico with entablature/deck/rails/steps, tall regular sash in 5 bays over 3 stories, chimneys. Deductions: brackets/cornice emphasis only on the west facade, no white marble sills/wood lintels modelled around openings, basement windows missing, north/rear elevations use an assumed regular bay rhythm, and an extra wing chimney vs. photos. Wall brick texture is not shown by the flat renderer (tan default); materials judged on sculpt.py pressed-brick palette + brick texture with white trim. No opening-regularity regression; no silhouette-detail errors. Passes the bar (mean >=3.5, none <3, footprint >=3) with the dimension oversize noted honestly.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
