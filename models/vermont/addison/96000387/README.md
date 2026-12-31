---
nrhp_ref: '96000387'
name: Wesleyan Methodist Church
state: vermont
county: Addison
city: Weybridge
address: Quaker Village Rd., near Jct. of Baker Ct. and Quaker Village Rd.
gers_id: f622cdd6-d197-4279-ab0e-b4055ed0fc01
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Clapboard belfry
  box with hexagonal louvered stage, denticulated entablature and ogee cap, triangular sunburst tympanum,
  palmette appliques and paneled paired-door surround fix the stage-3 stacked-pyramid/disc discrepancy;
  still held because 16/16 windows remain generic and belfry/sunburst detail reads small against the photo.
lon: -73.21561427500001
lat: 44.06474885
eave_height_m: 5.2
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000387.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000387.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000387
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Clapboard belfry
    box with hexagonal louvered stage, denticulated entablature and ogee cap, triangular sunburst tympanum,
    palmette appliques and paneled paired-door surround fix the stage-3 stacked-pyramid/disc discrepancy;
    still held because 16/16 windows remain generic and belfry/sunburst detail reads small against the
    photo.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
footprint_problem: weak score but named footprint at point
sculpt: sculpt.py
anchor:
  lon: -73.21561427500001
  lat: 44.06474885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000aace0fc8ca4d52c0aba9d150480846402dad2b0bcb4d52c07442e8a04b084640bab7c777ce4d52c0748a9f104b0846406d794034ce4d52c0acf188c047084640aace0fc8ca4d52c0aba9d15048084640
  bbox:
  - -73.2157268
  - 44.0646897
  - -73.2155018
  - 44.064808
publishable: false
---

# 96000387 — Wesleyan Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Wesleyan Methodist Church / Weybridge Town Hall 1847: one-story 3x3-bay Greek Revival clapboard gable-front, 16/16 windows, green slate roof (Sec.7).
- Pediment sunburst tympanum, paneled corner pilasters with palmette appliques, paneled door surround paired doors.
- Ogee-capped belfry: clapboard box, hexagonal louvered stage, denticulated entablature, weathervane, original bell.

## Match decision

confident by name (named Weybridge Town Hall, score 29.8 weak, 4.1m). Chosen f622cdd6-d197-4279-ab0e-b4055ed0fc01 score 32.3, dist 7.7m,
area 190.5m2, Overture height 5.261145114898682, name 'Weybridge Town Hall',
evidence ['dist 7.7m']. Anchor = footprint ring vertex-mean
(-73.21561427500001, 44.06474885), never the NRHP point [-73.21543666099996, 44.06484591600008].
Footprint problem: weak score but named footprint at point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.2m/ridge 8.4m/belfry 14.6m; Overture height 10.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.30/5** (massing_roof 3.5,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 3.5). Identity: confident by name (Weybridge Town Hall, score 32.3, 7.7m).
Largest discrepancy: Green-slate gable-front form reads, but ogee-capped hexagonal louvered belfry is stacked pyramids, sunburst tympanum is a disc, palmette-applique pilasters and paneled paired-door surround are plain trim, 16/16 windows generic.

Stage-5 changes, addressing that discrepancy first: Stacked pyramids replaced by a clapboard belfry box, hexagonal louvered stage, denticulated entablature and ogee cap; disc replaced by a triangular sunburst tympanum with rays; palmette applique discs on the paneled corner pilasters; paired doors in a paneled surround.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
