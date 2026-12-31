---
nrhp_ref: '94000378'
name: Benoit Apartment House--74 Pearl Street
state: vermont
county: Caledonia
city: St. Johnsbury
address: 74 Pearl St.
gers_id: 52dc7661-2375-4b58-ae3b-86b380f4b752
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Colonial Revival
  porch wrapping front and north side with Tuscan colonnettes and shingled half-walls, relieved side wing
  and lattice dormer fix the stage-3 plain-box discrepancy; still held because the five-bay front and
  lattice apex remain weak in render, the wing is still merged into the rectangle, rear elevation is largely
  blank, and pair identity remains assumptive (southern house chosen on point/north-south evidence).
lon: -72.0168118
lat: 44.4197393
eave_height_m: 7.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000378
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Colonial Revival
    porch wrapping front and north side with Tuscan colonnettes and shingled half-walls, relieved side
    wing and lattice dormer fix the stage-3 plain-box discrepancy; still held because the five-bay front
    and lattice apex remain weak in render, the wing is still merged into the rectangle, rear elevation
    is largely blank, and pair identity remains assumptive (southern house chosen on point/north-south
    evidence).
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: 'pair identity assumptive: two similar houses + named footprint; north/south text +
  point used. Wing merged into rectangle'
sculpt: sculpt.py
anchor:
  lon: -72.0168118
  lat: 44.4197393
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005bd6581d140152c0e188a4ccbc354640964a2eb5140152c01395b2b1b735464091c140c6120152c0aecf413cb7354640564d6b2e120152c07cc33357bc3546405bd6581d140152c0e188a4ccbc354640
  bbox:
  - -72.0168889
  - 44.4196544
  - -72.0167347
  - 44.4198242
publishable: false
---

# 94000378 — Benoit Apartment House--74 Pearl Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Southern Benoit house, 2.5-story eaves-front Queen Anne/Colonial Revival c.1894 with 2.5-story side wing, three apartments, brick foundation, clapboards, asphalt roof, interior ridge chimney (Section 7).
- 5-bay front, plain cornerboards, complete entablature with gable returns, 2/2 sash; Queen Anne gable wall dormer with lattice apex; Colonial Revival porch (Tuscan colonnettes, shingled half-wall) wraps north side and wing.
- Pair assignment: 74 is southern house; chosen 52dc7661 is southern of the named/point pair (NRHP point 0.4m). See 76 Pearl note.

## Match decision

reassigned pair: chosen unnamed 52dc7661 (point 0.4m, southern); named 'Benoit Apartments' decc155d assigned to northern 76 Pearl. Top-score candidate for 74 was decc by name, rejected on north/south evidence. Chosen 52dc7661-2375-4b58-ae3b-86b380f4b752 score 39.6, dist 0.4m,
area 167.3m2, Overture height 5.365945339202881, name None,
evidence ['dist 0.4m']. Anchor = footprint ring vertex-mean
(-72.0168118, 44.4197393), never the NRHP point [-72.01674436099995, 44.41974704000006].
Footprint problem: pair identity assumptive: two similar houses + named footprint; north/south text + point used. Wing merged into rectangle.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/ridge 10.4m (2.5 stories); Overture height 5.4m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.7 (massing/roof 3.0,
openings/bays 2.5, features 2.0, materials/color
3.0, footprint fit 3.0). Largest discrepancy:
Plain gable box: Colonial Revival wraparound porch, Queen Anne lattice gable dormer and 5-bay front do not read; wing merged into rectangle and pair identity assumptive. Identity: reassigned pair: chosen unnamed 52dc7661 (point 0.4m, southern); named 'Benoit Apartments' decc155d assigned to northern 76 Pearl. Top-score candidate for 74 was decc by name, rejected on north/south evidence. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Colonial Revival porch wrapped front and north side (decks, hip roofs, entablatures, Tuscan colonnette pairs, shingled half-walls); side wing relieved on the front with its own windows; lattice gable dormer given lattice bars and finial; cornerboards and brick foundation band added. Pair identity remains assumptive as recorded.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
