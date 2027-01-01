---
nrhp_ref: '82003709'
name: Cobb Building
state: oklahoma
county: wagoner
city: Wagoner
address: 203 E. Cherokee St.
gers_id: 62a65527-636b-441c-a01e-9a012c20032a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: identity_held merged: chosen 1355m2 merged block
  footprint dist15.3m over small fragments; modelled documented 62x75ft block at NRHP
  point within merged footprint; awaiting independent judge'
lon: -95.376501
lat: 35.960585
eave_height_m: 8.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003709.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003709.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003709
sculpt: sculpt.py
anchor:
  lon: -95.376501
  lat: 35.960585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f750476c1cd857c0a5822ff1ecfa41404154d0a318d857c0ec1a88c0ecfa414070c1638918d857c090ebf021f2fa41405f9e29cf17d857c02bb0b618f2fa414083ead5b617d857c09f724c16f7fa4140724001ca15d857c0c3bef8fdf6fa4140bf0b5bb315d857c0d3e92faafbfa414098d5e0221cd857c061003cfdfbfa4140f750476c1cd857c0a5822ff1ecfa4140
  bbox:
  - -95.376735
  - 35.96035
  - -95.376324
  - 35.960815
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: identity_held merged: chosen 1355m2
    merged block footprint dist15.3m over small fragments; modelled documented 62x75ft
    block at NRHP point within merged footprint; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003709 — Cobb Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photos: 1895 flat-roofed two-story commercial 62x75ft cedar/pressed-tin/red brick running bond sandstone foundation, front two bays four windows each plus separator, pressed-tin parapet fluted cupolas at ends lantern-like centre, carved wood posts storefront, side/rear segmental-arch fixed windows. Photos viewed.

## Match decision

Chosen GERS `62a65527-636b-441c-a01e-9a012c20032a` v2, score 24.7, dist 15.3 m,
area 1355 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 15.3m'].
identity_held merged: chosen 1355m2 merged block footprint dist15.3m over small fragments; modelled documented 62x75ft block at NRHP point within merged footprint. Anchor = footprint ring vertex-mean (-95.376501, 35.960585), never the NRHP point
(-95.37630418099997, 35.96044696100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.9×22.9 m block at frame centre (6.46, -14.54), u at 0°,
   front S, roof flat, eave 8.0 m / total 9.2 m.
2. Openings: 5 front bays, 6 side bays, floors [0, 4.0], window (1.5, 2.4) m
   kind rect with storefronts, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.45, 0.26, 0.22, 1] roof [0.25, 0.24, 0.23, 1] accent [0.88, 0.82, 0.7, 1],
   texture brick.

Gaps/inference: footprint merged/too-big; cupolas as pinnacles; exact sub-block position approximate. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: 'identity_held: identity_held merged: chosen 1355m2 merged block footprint dist15.3m over small fragments; modelled documented 62x75ft block at NRHP point ") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003709 Cobb Building
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held merged: chosen 1355m2 merged block footprint dist15.3m over small fragments; modelled documented 62x75ft block at NRHP point within merged footprint; awaiting independent judge'
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photos: 1895 flat-roofed two-story commercial 62x75ft cedar/pressed-tin/red brick running bond sandstone foundation, front two bays four windows each plus separator, pressed-tin parapet fluted cupolas at ends lantern-like centre, carved wood posts storefront, side/rear segmental-arch fixed windows. Photos viewed. Model: 1. Massing: footprint-rooted 18.9×22.9 m block at frame centre (6.46, -14.54), u at 0°, front S, roof flat, eave 8.0 m / total 9.2 m. 2. Openings: 5 front bays, 6 side bays, floors [0, 4.0], window (1.5, 2.4) m kind rect with storefronts, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dor Match: score 24.7, dist 15.3 m, area 1355 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 15.3m']. identity_held merged: chosen 1355m2 merged block footprint dist15.3m over small fragments; modelled documented 62x75ft block at NRHP point within merged footprint. Anchor = footprint ring v Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 12 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held merged: chosen 1355m2 merged block footprint dist15.3m over small fragments; modelled documented 62x75ft block at NRHP point within merged footprint; awaiting independent judge'
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
