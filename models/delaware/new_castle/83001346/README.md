---
nrhp_ref: '83001346'
name: Blue Hen Farm
state: delaware
county: new_castle
city: Newark
address: 505 Stamford Dr.
gers_id: 0c47d9a4-2a02-42ea-ae68-b79ca3fb3eb5
overture_version: 2
status: finished
lon: -75.76649425
lat: 39.69579546666667
eave_height_m: 9.6
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001346
anchor:
  lon: -75.76649425
  lat: 39.69579546666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b8848dfc0bf152c08c7d6e0d11d94340c959d8d30ef152c067b5c01e13d9434016399f950ff152c05d6f9ba910d9434004a337810ef152c0d4d347e00fd9434022d04f270ff152c0d52137c30dd94340edf0d7640df152c08385387b0cd94340b8848dfc0bf152c08c7d6e0d11d94340
  bbox:
  - -75.7665762
  - 39.6956934
  - -75.7663566
  - 39.695896
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001346 — Blue Hen Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

Top candidate chosen: exact name "Blue Hen Farm", score 62.1, dist 2.9 m, area 233.6 m2. Identity confident.
Chosen GERS 0c47d9a4-2a02-42ea-ae68-b79ca3fb3eb5 v2, score 62.1, dist 2.9 m,
area 233.6 m2, Overture height 3.7746479511260986, name 'Blue Hen Farm',
evidence ['dist 2.9m', "name-sim 1.00 'Blue Hen Farm'"]. NRHP point [-75.76633588399994, 39.69585402900003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.76649425, 39.69579546666667), unverified.

## Evidence

Text: "stuccoed three-story, six-bay building...original two-story three-bay stone section on southern end, facade doubled by three-bay frame wing, third story added to entire building...1950s two-story concrete block rear wing, entire building stuccoed...continuous six-bay facade, six-panel off-center door with transom and sidelights, elongated four-over-four first floor, six-over-nine second, three-over-three third, shallowly-pitched gable, molded box cornice with partial returns, three chimneys on ridgeline, full length flat-roofed porch on Tuscan columns". Photos pp.1,5 viewed (NW facade with porch; SE rear with wing/porch).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/porches/chimneys as documented; lettering not modelled.

Form modelled: Stuccoed 3-story 6-bay block (stone SW half + frame NE half unified), shallow gable with box cornice/returns, three ridge chimneys, off-centre door, floor-by-floor sash sizes, full-length flat-roof Tuscan porch on NW facade, 2-story rear concrete-block wing with shed porch.

Heights: eave 9.6 m, total 12.0 m. Eave 9.6/ridge 11.3 m (three stories, shallow gable, Photos pp.1,5); Overture height 3.77 m is plainly not the building height and was not used.

## Uncertainties / footprint problems

Footprint L-shape merges main block + east porch roof + rear wing; porch modelled full-length per text, extending over the footprint notch at the SW end. Main depth modelled 7.9 m inside footprint. Anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised.

## Judge reviews

# Judge NJ21 (separate critical judge, did not sculpt) — 83001346 Blue Hen Farm
Final scores: 4/4/3.5/4/3 = 3.7
Verdict: PASS
Largest discrepancy: L-shaped footprint merges main block, porch roof and rear wing; the full-length porch extends over the footprint notch at the SW end and main depth is inset.
footprintProblem: merged

Justification: Massing/roof 4 — stuccoed 3-story 6-bay block, shallow gable, full-length flat-roof facade porch and 2-story rear concrete-block wing with shed porch, as documented/photographed. Openings/bays 4 — regular six-bay facade on all floors with floor-by-floor sash heights (elongated first, shorter third) and off-centre door; end/rear windows inferred in the same rhythm. Features 3.5 — three ridge chimneys, box-cornice band and dark upper shutters present; cornice partial returns not distinct and Tuscan columns slender. Materials/color 4 — stucco palette WALL [0.86,0.83,0.76] stucco texture (avg RGB 218,211,193) matches the uniformly stuccoed building; dark roof plausible. Footprint fit 3 — merged L footprint, porch over the notch, anchor unverified.
Identity: Confident — exact-name footprint; 3-story six-bay stucco form, porch and rear wing match photos.
