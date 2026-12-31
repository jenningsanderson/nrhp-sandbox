---
nrhp_ref: '89001754'
name: US Post Office--Carrington
state: north-dakota
county: Foster
city: Carrington
address: 87 N. Ninth Ave.
gers_id: d78395f1-4984-4928-9be1-b6a2cd12b27c
status: finished
held_reason: null
lon: -99.12508695
lat: 47.4503143125
eave_height_m: 5.0
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001754.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001754.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001754
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -99.12508695
  lat: 47.4503143125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002463b5f9ffc758c0828e56b5a4b947409b09e12c00c858c0828e56b5a4b9474030c9b72d00c858c0c377ac63a6b94740a4d0686105c858c0dbb97a5fa6b94740e591e45e05c858c060f2f56ba1b947403bea9e2b00c858c0dd6ffe70a1b94740d0a9752c00c858c0fade9513a3b947408fa3def8ffc758c0fade9513a3b947402463b5f9ffc758c0828e56b5a4b94740
  bbox:
  - -99.1253284
  - 47.4502387
  - -99.1249983
  - 47.4503903
publishable: true
---

# 89001754 — US Post Office--Carrington

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

Faces east on Ninth Ave, Colonial Revival, one floor over raised basement, red wire-faced brick American bond tapestry, limestone trim/frieze, original slate hipped roof front/east portion, flat rear/west roof, front portico with columns + pediment, granite steps, tall windows limestone lintels/sills, lobby across front, ell south, workroom rear, loading west. Photos confirm east portico and long north/south side elevations. Section 7 + Photos read/viewed.

Chosen GERS `d78395f1-4984-4928-9be1-b6a2cd12b27c` v2, score 90.0, dist 0.0m,
area 406.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint, 406.8m2 with east portico projection.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-99.12508695, 47.4503143125), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.0m, total 7.4m. Eave 5.0m over raised basement, slate hip ridge 7.4m; Overture height 3.524m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
