---
nrhp_ref: '11000469'
name: Gethsemane Episcopal Church
state: minnesota
county: swift
city: Appleton
address: 40 N. Hering St.
gers_id: 3920c746-49aa-4375-b49d-4ec354a70d29
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity_held: 32.7/7.3m merged/inflated footprint'
lon: -96.00432456
lat: 45.20326779
eave_height_m: 4.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000469.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000469.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000469
sculpt: sculpt.py
anchor:
  lon: -96.00432456
  lat: 45.20326779
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000be1d9727460058c0b1cc11e8029a46406cc94f4f440058c0b7d100de029a4640300dc347440058c0c2a15cbf059a46403596b036460058c0bc9c6dc9059a46402975c938460058c0b68311fb049a46403b675595470058c0f23f9e02059a4640946a9f8e470058c0fcb3d59b079a4640b6f292ff490058c049ad41a9079a464099abd50d4a0058c064ed4a26029a4640b2fcaf29460058c070f72812029a4640be1d9727460058c0b1cc11e8029a4640
  bbox:
  - -96.0045199
  - 45.2031882
  - -96.0041675
  - 45.2033588
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; identity_held: 32.7/7.3m merged/inflated footprint'
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000469 — Gethsemane Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1879 small woodframe Gothic Revival church 20x52 ft, stucco over board-and-batten c.1920, steeply pitched separate gables over narthex/three-bay nave/chancel, gable-roofed belfry with arched openings+trefoils+cross, pointed-arch double door and stained windows (3 per nave side, 2 circular west, tripartite east), sacristy wing 10x25 ft south of chancel. Text read; Photos PDF not digitized (1924-byte placeholder).

## Match decision

Chosen GERS `3920c746-49aa-4375-b49d-4ec354a70d29` v4, score 32.7, dist 7.3 m,
area 375.2 m², sources Microsoft ML Buildings, evidence ['dist 7.3m'].
awaiting judge; identity_held: score 32.7/dist 7.3m, footprint 375m2 merged/inflated vs ~120m2 church+sacristy; documented dims modelled in north strip of footprint. Anchor = footprint ring vertex-mean (-96.00432456, 45.20326779), never the NRHP point [-96.00407647699996, 45.20321006800003].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u -14..2, v 3.5..9.7 m at 0°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.82, 0.78, 0.7, 1], roof [0.3, 0.28, 0.27, 1], accent [0.4, 0.32, 0.25, 1], texture stucco.
Heights eave 4.0 m / total 11.0 m. Eave 4.0m, nave ridge 7.6m, belfry cross ~11.7m from steep-gable form in text; no photos digitized.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient except Photos not digitized, text-only.

## Judge reviews

# Judge review — 11000469 Gethsemane Episcopal Church

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 3.0/3.5/3.0/3.0/2.0 = 2.9
Verdict: HELD
Largest discrepancy: 375.2 m2 footprint is roughly 3x the documented church-plus-sacristy plan (about 120 m2), and the documented separate steep gables over narthex/nave/chancel collapse into one nave gable
footprintProblem: too-big

Massing/roof: 20x52 ft church, narthex, sacristy wing and gable-roofed belfry with cross follow the text (Photos PDF not digitized, text-only judging), but chancel/narthex gable separation is weak. Openings/bays: three pointed-arch windows per nave side, two circular west windows, tripartite east window and pointed double door are all present. Features: belfry arched openings and cross present; trefoils absent. Materials/color: stucco-over-board-and-batten rendered as stucco texture in a pale tone, dark roof plausible but unverified without photos. Footprint fit: score 32.7/dist 7.3 m, documented dims modelled in the north strip of a merged/inflated ML footprint, so anchor placement is offset-prone.

Regression/detail check: stage-3 belfry openings/cross/steps keep Gothic openings regular; cross is correctly a cross, no chimney/dormer invented.
