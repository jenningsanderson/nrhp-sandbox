---
nrhp_ref: '100004181'
name: Lower Waterford Congregational Church
state: vermont
county: Caledonia
city: Waterford
address: 63 Lower Waterford Rd.
gers_id: 0cd68a6a-0a59-46f5-b09b-1c2619436cb8
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Photos PDF placeholder;
  Text-PDF exterior photos used. Stage-5 fix lands: tall slender three-stage tower/spire, centred front
  window flanked by twin doorways with label mouldings, entablature/cornice returns, narrowed south chimney.
  Remaining: spire/tower render dark grey where photos show white, side elevations show only 1-2 tall
  16/16 windows and basement 6/6 not legible, belfry openings token, walls/roof contrast washed out.'
lon: -71.90739454999999
lat: 44.3545
eave_height_m: 6.1
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004181.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004181.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004181
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 4.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Photos PDF placeholder;
    Text-PDF exterior photos used. Stage-5 fix lands: tall slender three-stage tower/spire, centred front
    window flanked by twin doorways with label mouldings, entablature/cornice returns, narrowed south
    chimney. Remaining: spire/tower render dark grey where photos show white, side elevations show only
    1-2 tall 16/16 windows and basement 6/6 not legible, belfry openings token, walls/roof contrast washed
    out.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 4.0
footprint_problem: 'none: footprint 19.1x13.3m matches documented 62x42ft'
sculpt: sculpt.py
anchor:
  lon: -71.90739454999999
  lat: 44.3545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ed4546012fa51c09d8598a6632d464001b969d814fa51c0b69f8cf1612d46405b94d92013fa51c0fae879dc5c2d4640c8afc4a810fa51c0e1ce85915e2d46406ed4546012fa51c09d8598a6632d4640
  bbox:
  - -71.9075223
  - 44.3543964
  - -71.9072668
  - 44.3546036
publishable: false
---

# 100004181 — Lower Waterford Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2-story Greek Revival church (1859), white clapboards, stone foundation, asphalt gable roof, 42ft wide x 62ft long, 20ft wall height (Section 7).
- North facade: centred 16/16 window flanked by identical 6-panel doorways, pedimented label mouldings, corner boards with entablature and cornice returns; sides three tall 16/16 windows over basement 6/6 windows.
- Three-stage bell tower at north end: base to ridgeline, two hip-roofed diminishing stages, octagonal spire with wood shingles; tall exterior brick chimney on south elevation. Photos PDF not digitized (placeholder).

## Match decision

confident (point-in-footprint + name-sim 1.00, score 115). Chosen 0cd68a6a-0a59-46f5-b09b-1c2619436cb8 score 115.0, dist 0.0m,
area 255.6m2, Overture height 14.9, name 'Lower Waterford Congregational Church',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Lower Waterford Congregational Church'"]. Anchor = footprint ring vertex-mean
(-71.90739454999999, 44.3545), never the NRHP point [-71.90745999999996, 44.35448000000008].
Footprint problem: none: footprint 19.1x13.3m matches documented 62x42ft.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Wall 6.1m (documented 20ft), ridge 10.4m, spire to 19.5m; Overture height 14.9m is tower-stage scale.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 3.2 (massing/roof 3.0,
openings/bays 3.0, features 2.5, materials/color
3.5, footprint fit 4.0). Largest discrepancy:
Bell tower/spire is far too short and squat against the tall three-stage tower with slender octagonal spire in the text-PDF photos; front elevation overlays generic tall windows on the centred 16/16 window and twin doorways, basement 6/6 side windows and the south attic window are absent, pedimented label mouldings/entablature are only a band, and the south chimney is an oversize black slab. Photos PDF is a placeholder; exterior photos in the Text PDF were used. Identity: confident (point-in-footprint + name-sim 1.00, score 115). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Bell tower rebuilt tall and slender in three stages (base to ridgeline, hip-capped stage, belfry with arched openings on all faces) under a slender octagonal spire with finial, to 23.4m; front elevation cleaned to the documented centred 16/16 window flanked by twin doorways with pedimented label mouldings (generic overlay windows removed); basement 6/6 side windows and south attic window added; entablature and cornice returns modelled; south chimney narrowed to a brick stack (dark masonry). Exterior evidence from Text-PDF photos (Photos PDF placeholder).
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
