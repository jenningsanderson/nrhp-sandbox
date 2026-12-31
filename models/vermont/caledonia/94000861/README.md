---
nrhp_ref: '94000861'
name: Shearer and Corser Double House
state: vermont
county: Caledonia
city: St. Johnsbury
address: 81--83 Summer St.
gers_id: 1045a19f-8e54-4a29-867a-b9e614d0824e
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Recentred double-decker
  Colonial Revival porch with colonnettes, aprons, centre pediment, paired entrances with sidelights and
  paired bracket entablature fix the stage-3 offset-porch discrepancy with no massing regression; still
  held because entrances/windows behind the porch barely read, side/rear elevations are sparse or blank,
  and the roof reads steeper than the photo's low hip.
lon: -72.020051025
lat: 44.42387454166666
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000861.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000861.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000861
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Recentred double-decker
    Colonial Revival porch with colonnettes, aprons, centre pediment, paired entrances with sidelights
    and paired bracket entablature fix the stage-3 offset-porch discrepancy with no massing regression;
    still held because entrances/windows behind the porch barely read, side/rear elevations are sparse
    or blank, and the roof reads steeper than the photo's low hip.
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
footprint_problem: footprint merges main block + rear ell; both modelled
sculpt: sculpt.py
anchor:
  lon: -72.020051025
  lat: 44.42387454166666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b38c1e09450152c01a1c8068413646403b504c83470152c0bab1eabd42364640472c184b470152c0fb86d39343364640a5b84f33490152c0f5c3639a4436464099dc836b490152c048ae51c5433646401cd2a8c0490152c0ae179ef243364640f86b578d4a0152c0e5daabea403646403fd69d384a0152c0ebb188bc40364640f8544e7b4a0152c0c2f05bbe3f36464099c81693480152c0c8b3cbb73e36464017eafa4f480152c0f174f8b53f3646408f26cdd5450152c051df8d603e364640b38c1e09450152c01a1c806841364640
  bbox:
  - -72.0201753
  - 44.4237786
  - -72.0198386
  - 44.4239686
publishable: false
---

# 94000861 — Shearer and Corser Double House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Large Italianate 6x2-bay 2-story hipped-roof double house, double-decker Colonial Revival front porch, rear ell, entablature with paired scrolled brackets and pyramidal dentils (Section 7).
- Centred paired entrances with sidelights sharing moulded lintel; brick foundation, asbestos siding, asphalt roof, twin interior chimneys; 2/2 sash with moulded cornices/labels.
- Porch c.1910: four bays, shed roof with shallow centre pediment, Tuscan colonnettes, clapboard aprons. Footprint includes rear ell.

## Match decision

confident (point-in-footprint, score 90). Chosen 1045a19f-8e54-4a29-867a-b9e614d0824e score 90.0, dist 0.0m,
area 335.0m2, Overture height 11.1, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.020051025, 44.42387454166666), never the NRHP point [-72.01993038599994, 44.42379133000003].
Footprint problem: footprint merges main block + rear ell; both modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/hip ridge 10.6m; Overture height 11.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 3.1 (massing/roof 3.5,
openings/bays 3.0, features 2.5, materials/color
3.0, footprint fit 3.5). Largest discrepancy:
Hipped double-house massing fits but double-decker Colonial Revival porch, paired centred entrances and paired bracket entablature do not read in render; rear ell merged, walls plain tan. Identity: confident (point-in-footprint, score 90). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Double-decker Colonial Revival porch recentred on the paired entrances (it was offset), with decks, clapboard aprons, entablatures, Tuscan colonnettes in four bays, shed roof and shallow centre pediment; paired entrances given sidelights and shared moulded lintel; paired bracket entablature and pyramidal dentils added; rear-ell entablature, brick foundation and window labels/sills added; asbestos siding lightened.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
