---
nrhp_ref: '96000388'
name: Cotton Free Library
state: vermont
county: Addison
city: Weybridge
address: Quaker Village Rd., near Jct. of Baker Ct. and Quaker Village Rd.
gers_id: 76b9aab3-9bcb-4fb1-a0b5-79bced7a668a
status: finished
held_reason: null
lon: -73.21561075
lat: 44.06494405
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000388
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -73.21561075
  lat: 44.06494405
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fdb2c57fcb4d52c0477d48ae51084640cc2555dbcd4d52c0ad2e4c4b5108464043424aa2cd4d52c09654127e4e08464074cfba46cb4d52c031a30ee14e084640fdb2c57fcb4d52c0477d48ae51084640
  bbox:
  - -73.2156895
  - 44.0648954
  - -73.215532
  - 44.0649927
publishable: true
---

# 96000388 — Cotton Free Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 / nomination materials)

- Cotton Free Library Weybridge: one-story 3x3-bay Colonial Revival rock-faced concrete block, hipped green slate roof projecting eaves, 30x40ft (Sec.7).
- Projecting monumental gable-front portico east, circular marble tympanum window, paired Tuscan/Doric columns, 3/1 windows, double entrance doors.
- Raised concrete-block foundation, rock-faced watertable, concrete-block chimney corbelled cap.

## Match decision

confident (named Weybridge Public Library, score 43.5, 9.3m). Chosen 76b9aab3-9bcb-4fb1-a0b5-79bced7a668a score 55.1, dist 9.9m,
area 110.9m2, Overture height 7.4, name 'Cotton Free Library',
evidence ['dist 9.9m', "name-sim 1.00 'Cotton Free Library'"]. Anchor = footprint ring vertex-mean
(-73.21561075, 44.06494405), never the NRHP point [-73.21543125699998, 44.065025895000076].
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/hip 7.4m; Overture height 6.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
