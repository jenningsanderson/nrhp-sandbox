---
nrhp_ref: '83001344'
name: Bell Farmhouse
state: delaware
county: new_castle
city: Newark
address: 401 Nottingham Rd.
gers_id: 090ec224-db4d-4c5d-9896-46bc06476230
overture_version: 2
status: finished
lon: -75.77012959999999
lat: 39.68760255
eave_height_m: 6.6
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001344
anchor:
  lon: -75.77012959999999
  lat: 39.68760255
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b29a536e47f152c0a4d0686105d84340b0bcf5ab4af152c05028fa3207d84340513ef3284bf152c0332f2c2405d8434027f0f3844af152c0aa1d0fc704d84340e5e6c0174bf152c0e79d544502d843404565c39a4af152c0cfff610102d8434063da92b04af152c0657db90501d84340b1f03f4349f152c0a72ac82a00d84340f3cb608c48f152c0c309f1ed02d8434029cbb50d48f152c0cfe5bcb502d84340b29a536e47f152c0a4d0686105d84340
  bbox:
  - -75.7702124
  - 39.6875051
  - -75.7699848
  - 39.6877197
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001344 — Bell Farmhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

Top candidate chosen: exact name "Bell Farmhouse", score 59.6, dist 5.4 m, area 275.6 m2. Identity confident.
Chosen GERS 090ec224-db4d-4c5d-9896-46bc06476230 v2, score 59.6, dist 5.4 m,
area 275.6 m2, Overture height 5.473912239074707, name 'Bell Farmhouse',
evidence ['dist 5.4m', "name-sim 1.00 'Bell Farmhouse'"]. NRHP point [-75.77000107299995, 39.68772052300005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.77012959999999, 39.68760255), unverified.

## Evidence

Text: "two-story, gable-roofed brick dwelling, three-bay center-hall-plan, original two-story ell to the rear...Italianate scroll braces at cornice...massive Doric-columned wrap-around porch...two diamond-pane windows on east endwall...seven-course common bond, six-over-six sash, molded two-panel shutters first floor, louvered second...symmetrical three-bay facade, transom-topped center door, two brick interior end chimneys through each endwall...rear wing two stories, slightly lower, interior end chimney at south endwall". Photos pp.1,3 viewed (north front facade; east facade with diamond windows, brackets, porch).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porches/chimneys as documented; lettering not modelled.

Form modelled: Brick 3-bay center-hall main block, north facade with transom door, paired end chimneys, bracketed cornice, Doric wrap-around porch (front + east), lower 2-story rear ell with south chimney, diamond-pane east windows, shutters.

Heights: eave 6.6 m, total 10.3 m. Main eave 6.6/ridge 9.7 m, ell eave 5.8/ridge 8.4 m from Photos pp.1,3; Overture height 5.47 m below eave, not used.

## Uncertainties / footprint problems

Footprint is wider than the main block (porch wrap + ML spread east/west); main block modelled 12 m wide inside it, porch fills front/east footprint edges, west strip left as porch/yard. Anchor unverified. Smokehouse/carriage house/shed outbuildings not modelled — farmhouse only.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised.

## Judge reviews

# Judge NJ21 (separate critical judge, did not sculpt) — 83001344 Bell Farmhouse
Final scores: 4/3.5/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: The two documented diamond-pane east-endwall windows are reduced to one small rectangular window (plus a wide east window), and facade shutters are cream where the photos show dark shutters.
footprintProblem: too-big

Justification: Massing/roof 4 — 3-bay center-hall main block, slightly lower 2-story rear ell, wrap-around porch on front+east; porch roof is a flat slab rather than the photo's low sloped entablature roof. Openings/bays 3.5 — regular symmetrical 3-bay facade, transom centre door, east/west and ell windows; diamond glazing/shape not modelled. Features 3.5 — paired interior end chimneys (four main + ell chimney), Italianate brackets and porch columns present, but columns are slender vs the "massive Doric" description and shutters are facade-only. Materials/color 3.5 — brick palette WALL [0.52,0.31,0.25] brick texture (avg RGB 127,76,62) correct; cream shutter/trim colour wrong against dark shutters. Footprint fit 3.5 — porch fills front/east footprint edges, main block inside an over-wide footprint with a west strip left over, anchor unverified.
Identity: Confident — exact-name footprint; 3-bay brick block, wrap porch, paired chimneys and rear ell match photos.
