---
nrhp_ref: '88001043'
name: Leicester Meeting House
state: vermont
county: Addison
city: Leicester
address: US 7 and Town Hwy. 1
gers_id: 2845096d-837c-42ac-b5fc-85a2b10b0063
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Documented 42x50ft
  plan with projecting entrance bay, Palladian window, tall round-arched windows in recessed bays, louvered
  belfry and slimmed chimney fix the stage-3 square-block/generic-opening discrepancy; still held because
  the 1966 belfry cap remains a stacked pyramid, recessed-bay detail is plain, and square footprint vs
  documented plan is unresolved.
lon: -73.1081636
lat: 43.866210550000005
eave_height_m: 7.9
total_height_m: 18.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001043.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001043.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001043
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Documented 42x50ft
    plan with projecting entrance bay, Palladian window, tall round-arched windows in recessed bays, louvered
    belfry and slimmed chimney fix the stage-3 square-block/generic-opening discrepancy; still held because
    the 1966 belfry cap remains a stacked pyramid, recessed-bay detail is plain, and square footprint
    vs documented plan is unresolved.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: square Overture footprint vs documented 42x50ft+entrance bay; projection added
sculpt: sculpt.py
anchor:
  lon: -73.1081636
  lat: 43.866210550000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000beb6c887ea4652c0e6965643e2ee4540393f6ab8ed4652c045cda156e2ee4540519841c6ed4652c0591c29b6ddee4540d50fa095ea4652c0fae5dda2ddee4540beb6c887ea4652c0e6965643e2ee4540
  bbox:
  - -73.1082626
  - 43.8661388
  - -73.1080646
  - 43.8662823
publishable: false
---

# 88001043 — Leicester Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Leicester Meeting House 1829: late Federal brick, ~26ft to eaves, main block 42x50ft gable roof slate, projecting entrance bay 16ft10 across stepping 4ft out (Sec.7).
- Elliptical arched doorway, Palladian window above, tall round-arched windows in recessed brick bays, American common bond, fieldstone foundation.
- Originally no steeple; 1966 wood belfry aluminum steeple modelled; 1944 exterior chimney.

## Match decision

confident (named Leicester Meeting House, score 41.8, 1.9m). Chosen 2845096d-837c-42ac-b5fc-85a2b10b0063 score 45.7, dist 19.3m,
area 245.6m2, Overture height 4.376729488372803, name 'Leicester Meeting House',
evidence ['dist 19.3m', "name-sim 1.00 'Leicester Meeting House'"]. Anchor = footprint ring vertex-mean
(-73.1081636, 43.866210550000005), never the NRHP point [-73.10849478199998, 43.866314499000055].
Footprint problem: square Overture footprint vs documented 42x50ft+entrance bay; projection added.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.9m documented 26ft, ridge 11.4m, steeple 18.5m; Overture height 17.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.10/5** (massing_roof 3.0,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 3.0). Identity: confident (named Leicester Meeting House, score 45.7, 19.3m).
Largest discrepancy: Square 15.6x15.6m block vs documented 42x50ft plus projecting entrance bay; Palladian window and tall round-arched windows in recessed brick bays are generic, 1966 belfry/steeple is a plain stacked tower at centre, exterior chimney is an oversize dark shaft.

Stage-5 changes, addressing that discrepancy first: Square block resized toward the documented 42x50 ft plan with projecting entrance bay retained; Palladian window (central arch + flanking sash) modelled on the entrance bay; tall round-arched windows set in recessed brick bays between accent pilaster strips; 1966 belfry given louvered arch openings on all faces and a tapered spire tip; exterior chimney slimmed.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
