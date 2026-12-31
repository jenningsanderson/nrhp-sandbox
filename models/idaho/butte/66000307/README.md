---
nrhp_ref: '66000307'
name: Experimental Breeder Reactor No. 1
state: idaho
county: butte
city: Arco
address: National Reactor Testing Station
gers_id: 23edab1b-7ebe-4f4f-8b51-e7e5438d7bb9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -113.006492023
lat: 43.511349115
eave_height_m: 7.5
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000307
sculpt: sculpt.py
anchor:
  lon: -113.006492023
  lat: 43.511349115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000004eaeced666405cc0b9a981e673c145405ff9e24169405cc0b819130775c14540e3af24d467405cc0082ea0617bc145407780cc7369405cc0144ceb257cc145401610ff556c405cc0ef9de2827dc145405ce49eae6e405cc0cbd2f31373c1454051e3946f6c405cc0011a000572c14540bc2022356d405cc0804754a86ec145403ae6e1a96c405cc068a961646ec145408d2cf41c6c405cc0510b6f206ec145408e2f90566b405cc025dc758071c145409c7928c066405cc0eb6dd85b6fc145405b8d36d865405cc0bf243a7073c145404eaeced666405cc0b9a981e673c14540
  bbox:
  - -113.0067555
  - 43.5111733
  - -113.0062161
  - 43.5116428
publishable: false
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 66000307 — Experimental Breeder Reactor No. 1

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; nomination/photo fenestration sparse, openings inferred regular industrial sash and flagged. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

EBR-I buff-colored rectangular brick building, one-story north section two-story south section, largest building in complex, constructed around reactor three interior levels. Nomination text sparse on fenestration; Photos PDF distant view from north road viewed, building small in frame.

## Match decision

Corrected rematch score113 point-in-footprint name-sim0.92 'Experimental Breeder Reactor I' area1188.2m2 complex footprint; small ancillary candidates rejected by name/size. Original matcher scored it 102m away (bug).
Chosen GERS `23edab1b-7ebe-4f4f-8b51-e7e5438d7bb9` v4, corrected score 113.0, dist 0.0 m,
area 1188.2 m², sources OpenStreetMap, Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-113.006492023, 43.511349115), never the NRHP point
(-113.00642396229436, 43.51141480345813).

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.1×49.0 m frame at -18°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.5 m / total 8.3 m from nomination form, stories and
photo proportion (Overture height 5.584922790527344). Palette/texture `brick` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
One-story north section (4.2 m) vs two-story south (8.6 m eave) height step made explicit with raised south wall and floor band; invented regular industrial sash and inferred roof equipment removed — sparse openings only, per sparse nomination/photo evidence.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Stage 6 fix (2026-12-30)
Honest identity cues only: parapet coping both sections, jamb/lintel surrounds + landings at modelled doors, sparse high north lights; no invented regular fenestration. Cap: entrance/reactor-hall features and fenestration not evidenced by sparse nomination/distant photo. `candidate.gltf` = `rounds/stage-6.gltf`, built by clean `sculpt.py` (no arguments), verified run. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Judge review — 66000307 Experimental Breeder Reactor No. 1

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/2/3/3 = 2.6
Verdict: HELD
Largest discrepancy: One-story north vs two-story south section height distinction barely reads, and regular industrial sash is invented where nomination/photo fenestration is sparse
footprintProblem: none

Point-in-footprint, name-sim 0.92, dist 0.0 m, area 1188.2 m2, identity certain. Buff brick rectangular sprawl and flat roofs match the distant north-road photo in silhouette only; entrance, reactor-hall identity features and opening rhythm are not evidenced and must not be regularized further.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. One-story north vs two-story south height step now explicit and invented regular sash removed; sparse openings are honest, no regularization regression.
Final scores: 3/3/2/3/3 = 2.8
Verdict: HELD
Largest discrepancy: Entrance/reactor-hall identity features are absent and nomination/photo fenestration is too sparse to evidence openings; distant photo only confirms buff-brick sprawl
footprintProblem: none

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3/2.5/2.5/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Parapet coping and door surrounds added honestly, but entrance/reactor-hall identity features absent and fenestration unevidenced beyond distant photo of buff-brick sprawl
footprintProblem: none
