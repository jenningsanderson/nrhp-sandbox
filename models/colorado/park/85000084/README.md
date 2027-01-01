---
nrhp_ref: 85000084
name: Glenisle
state: colorado
county: park
city: Bailey
address: Off US Hwy 285
gers_id: cf80609b-4b7d-48f1-907d-22ffde3a7f57
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.50043286666666
lat: 39.409427
eave_height_m: 9.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000084
sculpt: sculpt.py
anchor:
  lon: -105.50043286666666
  lat: 39.409427
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000611D22C907605AC07F94C78965B44340FDFE284506605AC07889A02067B443406ECE77A606605AC0F41A16FE67B443400FC9DAF005605AC083BB58BD68B4434026361FD706605AC0B8F6F4C76AB44340EA59B51009605AC03061D97168B44340611D22C907605AC07F94C78965B44340
  bbox:
  - -105.5005533
  - 39.4093487
  - -105.5003626
  - 39.4095087
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000084 — Glenisle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: Glenisle rustic resort lodgepole/spruce log posts beams, three-story round tower conical roof NW, massive stone chimney, shed veranda wraps elevations, vertical split-log lower walls painted shingles above, diamond casements.

## Match decision

assumptive nearest score31 dist9m 152m2; named resort candidate farther/larger flagged.
Chosen GERS `cf80609b-4b7d-48f1-907d-22ffde3a7f57` v4, score 31.4, dist 8.6 m,
area 152 m², margin 6.2, sources Microsoft ML Buildings, Overture height 6.205687999725342, name None, evidence ['dist 8.6m'].
Anchor = footprint ring vertex-mean (-105.50043286666666, 39.409427), never the NRHP point [-105.50048164399999, 39.40956850500004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.2×11.9 m block (u at 34.0°, front +v), hip roof, 3 stories.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 9.0 m / total 12.0 m — Overture 6.21m below 3-story eave; form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 85000084 Glenisle (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/3.5 = 2.80
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: three-story round tower with conical roof absent (square hip block instead); wraparound shed veranda, log posts and diamond casements token/absent
footprintProblem: none — assumptive match
