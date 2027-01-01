---
nrhp_ref: 80000913
name: U.S. Post Office
state: colorado
county: mesa
city: Grand Junction
address: 400 Rood Ave.
gers_id: 10f0428c-c74b-4f65-9296-5ea8251c4478
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.565711625
lat: 39.0685669
eave_height_m: 13.2
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000913.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000913.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000913
sculpt: sculpt.py
anchor:
  lon: -108.565711625
  lat: 39.0685669
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004634CBAF30245BC087F82C74CA8843403C28CD8B38245BC0DAF68777CA8843409C470F8D38245BC0071E8425C388434070B378B130245BC0B41F2922C38843404634CBAF30245BC087F82C74CA884340
  bbox:
  - -108.5659516
  - 39.068455
  - -108.5654716
  - 39.0686788
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000913 — U.S. Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: Wayne Aspinall federal building/post office monumental limestone, ground arcade eleven arches, mezzanine small windows, upper tall windows inscription band, balustrade parapet quoins.

## Match decision

score90 point-in name margin71; 1031m2.
Chosen GERS `10f0428c-c74b-4f65-9296-5ea8251c4478` v2, score 90.0, dist 0.0 m,
area 1031 m², margin 71.2, sources OpenStreetMap, Microsoft ML Buildings, Overture height 10.285197257995605, name 'Wayne A. Aspinall Federal Building', evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-108.565711625, 39.0685669), never the NRHP point [-108.56583214399996, 39.06855476800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.5×24.7 m block (u at -0.1°, front +v), flat roof, 3 stories.
2. Openings/features: 11 front/back bays, 5 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 13.2 m / total 14.2 m — Overture 10.29m below parapet; 3-level monumental form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 80000913 U.S. Post Office (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/2.5/4/4.5 = 3.50
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: eleven-arch ground arcade, mezzanine and inscription band reduced to tiny regular windows; monumental limestone massing otherwise matches
footprintProblem: none
