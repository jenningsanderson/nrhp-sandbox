---
nrhp_ref: 80000875
name: Brown, David W., House
state: colorado
county: arapahoe
city: Englewood
address: 2303 E. Dartmouth Ave.
gers_id: 9af27a91-3a91-4138-9709-e97abcbeba9c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.96132247999999
lat: 39.66056133
eave_height_m: 9.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000875.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000875.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000875
sculpt: sculpt.py
anchor:
  lon: -104.96132247999999
  lat: 39.66056133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000B000000971C774A873D5AC0D5D6E3198FD443408BFB8F4C873D5AC06555849B8CD4434002BC60CB863D5AC0A61600998CD4434002BC60CB863D5AC0713150638CD44340CDEDB9A7863D5AC0713150638CD44340F76C67A9863D5AC0DDA5C3F98AD44340511D6107843D5AC036A90DF38AD44340D49F5802843D5AC04C7D0F4D8FD44340261F16C5863D5AC087399C548FD44340F17E81C5863D5AC040170D198FD44340971C774A873D5AC0D5D6E3198FD44340
  bbox:
  - -104.961383
  - 39.6604904
  - -104.9611822
  - 39.6606241
publishable: false
footprint_problem: unverified-identity
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000875 — Brown, David W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: three-story house horizontal emphasis, closed south veranda open east veranda north porte-cochere, long bracketed eaves all stories, turret with conical roof casement windows, varied double-hung fenestration, six fireplaces, 18 rooms ballroom third story.

## Match decision

assumptive nearest score26 dist14m 233m2; 338m2 candidate at 15m close alternative — ambiguity flagged, nearest chosen.
Chosen GERS `9af27a91-3a91-4138-9709-e97abcbeba9c` v1, score 25.9, dist 14.1 m,
area 233 m², margin 1.2, sources OpenStreetMap, Overture height 8.0, name None, evidence ['dist 14.1m'].
Anchor = footprint ring vertex-mean (-104.96132247999999, 39.66056133), never the NRHP point [-104.96101805099994, 39.660590839000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.7×17.2 m block (u at 89.6°, front +v), hip roof, 3 stories.
2. Openings/features: 5 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 9.2 m / total 12.4 m — Overture 8.0m below 3-story eave/photo; form-based.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 80000875 Brown, David W., House (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/3 = 3.00
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: conical-roof turret shrunk to rear token; closed/open verandas, porte-cochere and bracketed eaves absent from plain 3-story hip block
footprintProblem: unverified-identity — assumptive, close alternative candidate
