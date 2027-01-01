---
nrhp_ref: 89000010
name: DeLaney Barn
state: colorado
county: arapahoe
city: Aurora
address: 200 S. Chambers Rd.
gers_id: 8220aad3-52f1-4eff-9da2-477719175d85
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.80802503333332
lat: 39.713307693333334
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000010
sculpt: sculpt.py
anchor:
  lon: -104.80802503333332
  lat: 39.713307693333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001F000000E42ABB05B7335AC05CB862354CDB43400E654DD1B6335AC0FD8117224CDB4340D87F9D9BB6335AC03E43931F4CDB43406DFA5866B6335AC020FCD52D4CDB434055736F34B6335AC0386CB64D4CDB434085C9F907B6335AC03295D97B4CDB4340F0DB10E3B5335AC00E773FB84CDB43402C6A8BC6B5335AC0E553B6FE4CDB43402C5382B4B5335AC0F6ECB94C4DDB4340F096F5ACB5335AC0F043EF9E4DDB4340D95427B1B5335AC0EA9A24F14DDB434050CD40C0B5335AC025B3D5404EDB43408BA0D6D9B5335AC0BACED0894EDB43402CAFA6FCB5335AC055EFBAC84EDB4340087A0327B6335AC0CC95E6FB4EDB4340C0E1AA57B6335AC0CCC3F81F4FDB434097A7188CB6335AC02BFA43334FDB4340CC8CC8C1B6335AC0E938C8354FDB43406DB2A1F6B6335AC0078085274FDB434085398B28B7335AC0EF0FA5074FDB434055E30055B7335AC06127ABD84EDB4340B430557AB7335AC019051C9D4EDB434078A2DA96B7335AC04328A5564EDB434078B9E3A8B7335AC0318FA1084EDB4340E91505B0B7335AC037386CB64DDB4340CCB73EACB7335AC03EE136644DDB4340553F259DB7335AC002C985144DDB4340196C8F83B7335AC06EAD8ACB4CDB4340795DBF60B7335AC03ECDC98B4CDB4340D232F735B7335AC05CE674594CDB4340E42ABB05B7335AC05CB862354CDB4340
  bbox:
  - -104.8080864
  - 39.7132606
  - -104.8079636
  - 39.7133548
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000010 — DeLaney Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: two-story circular former silo/round barn 31ft diameter, white horizontal clapboard, green conical wood-shingle roof spindle+ball cap, SSW doorway small windows.

## Match decision

score53 dist7m name margin53; 86m2 vs 31ft circle 70m2 close.
Chosen GERS `8220aad3-52f1-4eff-9da2-477719175d85` v1, score 52.8, dist 7.2 m,
area 86 m², margin 52.8, sources OpenStreetMap, Overture height None, name 'DeLaney Round Barn', evidence ['dist 7.2m', "name-sim 0.80 'DeLaney Round Barn'"].
Anchor = footprint ring vertex-mean (-104.80802503333332, 39.713307693333334), never the NRHP point [-104.80803751999997, 39.71341958600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.5×10.4 m block (u at 9.8°, front +v), round roof, 2 stories.
2. Openings/features: 3 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.4 m / total 9.6 m — two-story round barn/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 89000010 DeLaney Barn (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 4/2.5/3.5/4/4 = 3.60
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: round barn + green conical roof + cap silhouette strong, but protruding scaffold-like window frames and too many regular openings regress vs small windows/single SSW door in photo
footprintProblem: none
