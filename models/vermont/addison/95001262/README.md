---
nrhp_ref: '95001262'
name: Salisbury Town Hall
state: vermont
county: Addison
city: Salisbury
address: W of the jct. of Maple and Prospect Sts.
gers_id: 05143b3d-d5c1-43ff-a5af-cae42c818973
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Invented side mass
  removed to fit the 109m2 footprint, recessed Doric-columns-in-antis entrance, arched-panel pilasters,
  oculus trim ring and lightened yellow-marble foundation fix the stage-3 overshoot/flat-slab discrepancy;
  still held because the recess renders as a dark slab, foundation triangles are garbled, and side elevations
  are sparse.
lon: -73.10176076875
lat: 43.89632236875
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001262
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Invented side
    mass removed to fit the 109m2 footprint, recessed Doric-columns-in-antis entrance, arched-panel pilasters,
    oculus trim ring and lightened yellow-marble foundation fix the stage-3 overshoot/flat-slab discrepancy;
    still held because the recess renders as a dark slab, foundation triangles are garbled, and side elevations
    are sparse.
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
footprint_problem: offset/merged footprint partition inferred
sculpt: sculpt.py
anchor:
  lon: -73.10176076875
  lat: 43.89632236875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000007050b120834652c0f57b07e4b7f24540c30c8d27824652c09b2ace07baf2454005ce0825824652c0ad67ad0dbaf24540c30c8d27824652c06ba63110baf245403a9caf48824652c0ee563b2fbaf24540a521f47d824652c0d03d9061baf24540a59421d8824652c0f41373b5baf24540700b96ea824652c029cb10c7baf2454022855737834652c02927350fbbf245408ddc8948834652c0355f251fbbf2454069d5f896834652c05f3af768bbf24540344c6da9834652c094f1947abbf24540b081be3e844652c0acebab06bcf24540ec3d4b46844652c052e8610dbcf2454004972254844652c064f72eefbbf2454057c0f341854652c09bfcbbe3b9f245407050b120834652c0f57b07e4b7f24540
  bbox:
  - -73.1018834
  - 43.8962369
  - -73.1016934
  - 43.8963639
publishable: false
---

# 95001262 — Salisbury Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Salisbury Town Hall 1869, roof raised 1908: clapboard 2.5-story 3x3-bay gable-front, slate roof, yellow marble foundation (Sec.7).
- Recessed entrance with Doric columns in antis, original doors, 1/1 sash, arched-panel corner pilasters, complete entablature, pediment oculus.
- Central brick exterior furnace chimney c.1905 rear. Footprint offset volumes modelled as main+side mass.

## Match decision

confident (named Salisbury Town Hall, score 43.9, 18.9m). Chosen 05143b3d-d5c1-43ff-a5af-cae42c818973 score 38.3, dist 1.7m,
area 109.3m2, Overture height 8.2, name None,
evidence ['dist 1.7m']. Anchor = footprint ring vertex-mean
(-73.10176076875, 43.89632236875), never the NRHP point [-73.10169536199999, 43.89627332500004].
Footprint problem: offset/merged footprint partition inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.2m; Overture height 9.8m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.00/5** (massing_roof 3.0,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 2.5). Identity: confident (score 38.3, dist 1.7m).
Largest discrepancy: Invented side mass makes walls area about 180m2 against a 109m2 footprint; recessed Doric-columns-in-antis entrance is a flat slab, pediment oculus is a disc, arched-panel pilasters/entablature and yellow marble foundation do not read.

Stage-5 changes, addressing that discrepancy first: Invented side mass removed so walls fit the 109 m2 footprint; solid entrance slab replaced by a recessed Doric-columns-in-antis entrance with dark recess panel, original double doors and steps; corner pilasters given arched panels; pediment oculus given a trim ring; foundation band lightened to read as yellow marble.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
