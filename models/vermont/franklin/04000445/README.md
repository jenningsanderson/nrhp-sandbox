---
nrhp_ref: '04000445'
name: Wheeler, F.W., House
state: vermont
county: Franklin
city: Richford
address: 31 Interbale Ave.
gers_id: e63d7f87-8357-490f-8b91-927ac2ccfd90
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: identical
  cross-gable wings, trapezoidal bay projections, shed porch with deck/rails between wings, twin chimneys.
  Remaining: bay windows still flat X-window walls, asbestos shingle renders plain beige, rear six bays/porches
  sparse. No regression.'
lon: -72.67515945714287
lat: 44.993759835714286
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000445
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: identical
    cross-gable wings, trapezoidal bay projections, shed porch with deck/rails between wings, twin chimneys.
    Remaining: bay windows still flat X-window walls, asbestos shingle renders plain beige, rear six bays/porches
    sparse. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: complex merged plan; bay windows simplified as side projections
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.67515945714287
  lat: 44.993759835714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000000e96fb2e362b52c0620dbcff347f46403da13259372b52c044c6fe0d357f4640aefd5360372b52c027e19dd7337f46409c059090372b52c0e51f22da337f4640cca0359a372b52c0ab69cd45327f464013af57fd362b52c06fad403e327f4640088e70ff362b52c099a2b7d3317f4640456d76ff332b52c02e347cb0317f4640bcce86fc332b52c022b4d430327f4640636f18bb332b52c0cfb5792d327f4640573728ab332b52c009dc5fe2347f464056bec2dd342b52c0eb94a2f0347f4640803d70df342b52c06ebb75a3347f46403815a930362b52c07af365b3347f46400e96fb2e362b52c0620dbcff347f4640
  bbox:
  - -72.6752687
  - 44.9937039
  - -72.6750286
  - 44.9938066
publishable: false
---

# 04000445 — Wheeler, F.W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.60); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1904 wood-frame 2.5-story eaves-front Queen Anne duplex, asbestos shingle, standing-seam roof, twin chimneys (Section 7).
- Identical cross-gable projecting wings with two-story trapezoidal bay windows; shed porch between wings, twin entries.
- Rear six bays and small porches; photo confirms symmetrical duplex, cross gables, porches and bays.

## Match decision

defensible weak match: nearest footprint 15.7m, plan wings/bays match duplex. Chosen e63d7f87-8357-490f-8b91-927ac2ccfd90 score 24.3, dist 15.7m,
area 186.3m2, Overture height 10.2, name None,
evidence ['dist 15.7m']. Anchor = footprint ring vertex-mean
(-72.67515945714287, 44.993759835714286), never the NRHP point [-72.67483041099996, 44.993767234000074].
Footprint problem: complex merged plan; bay windows simplified as side projections.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 10.4m; Overture height 10.2m agrees.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Identical cross-gable wings read but their two-story trapezoidal bay windows are flat X-window walls, shed porch between wings is a thin slab on sticks with twin entries unreadable, rear six bays/porches are sparse, and asbestos shingle renders plain beige.

Fix applied: two-story trapezoidal bay windows on cross-gable wings, shed porch with deck/rails between wings, twin entries, rear six bays and porches. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
