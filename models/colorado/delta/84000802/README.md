---
nrhp_ref: 84000802
name: Hotchkiss Hotel
state: colorado
county: delta
city: Hotchkiss
address: 101 Bridge St.
gers_id: aa0a8e88-4d59-4356-9074-828a563c3ae2
overture_version: 1
status: finished
held_reason: null
lon: -107.71975414
lat: 38.79918912
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000802
sculpt: sculpt.py
anchor:
  lon: -107.71975414
  lat: 38.79918912
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000002151b2e611ee5ac02b42fba24e6643403eaf78ea11ee5ac052c02ca347664340b76114040fee5ac06a02fb9e4766434099034e000fee5ac04384c99e4e664340b62dca6c10ee5ac001c34da14e6643402151b2e611ee5ac02b42fba24e664340
  bbox:
  - -107.7198435
  - 38.7990607
  - -107.7196656
  - 38.7992748
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000802 — Hotchkiss Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (1897 + 1981 corner views))

Two stories, flat roof, brick bearing walls, corner site. Four-bay facade: hotel both floors bays 1-2 nearest corner, storefronts ground floor bays 3-4, recessed storefront entrance bay 4. Segmental-arched openings deep in thick walls, tall narrow 2/2 double-hung sash. Corbelled brick cornice, elaborate parapet with recessed diapered panels, faint painted signs above second-floor windows.

## Match decision

Point-in score 90.0, margin 52.4 over adjacent strip candidates.
Chosen GERS `aa0a8e88-4d59-4356-9074-828a563c3ae2` v1, score 90.0, dist 0.0 m,
area 365 m², sources OpenStreetMap, Overture height None.
Anchor = footprint ring vertex-mean (-107.71975414, 38.79918912), never the NRHP point [-107.71981550299995, 38.799102160000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.6×15.4 m block (u at 89.8°, front N), two-story flat-roof corner block, parapet.
2. Openings/features: four bays, arched windows, two storefronts.
3. Refinement: corbel band, parapet panels.

Heights eave 7.6 m / total 8.4 m — Eave 7.6m/total 8.4m parapet from photo proportion; no Overture height.
Gaps/inference: Rear additions not modelled; sign lettering omitted. Mapillary not used.

## Judge reviews

# Independent judge — delta/84000802

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/4/3/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Diapered parapet panels and painted signs only suggested; rear additions omitted.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
