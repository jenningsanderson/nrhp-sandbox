---
nrhp_ref: '96000629'
nrhp_refs_all:
- '96000629'
name: Medford Southern Pacific Railroad Passenger Depot
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 147 N. Front St.
gers_id: 3c575643-edaf-475c-8df7-f76bf7196733
status: finished
publishable: true
held_reason: null
lon: -122.87472690000001
lat: 42.3275412
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000629
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — footprint merged/oversize centrally. | Verdict: **held**
    (held preserved). independentReviewNote: same-agent critical judge second/third pass (depth 2/2);
    NOT independent review independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96000629.py
model_file: models/oregon/jackson/models-by-gers/3c575643-edaf-475c-8df7-f76bf7196733.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87472690000001
  lat: 42.3275412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000d00000085d61e51fcb75ec0ddb64a0bf22945406cedd863fdb75ec006161b4ef4294540957abbcaffb75ec09694bbcff129454030e6f8b2feb75ec0743ada82ef29454084296fecfeb75ec02c184b47ef294540c198e3cbfab75ec07eed4f98e6294540d390a79bfab75ec060d4a4cae6294540ce323097f9b75ec0266607a6e429454052a7f22cf7b75ec07ea59828e7294540c3459330f8b75ec0fad4b14ae92945405dc53df1f7b75ec0e8f3f68ce929454067333d17fcb75ec0ba98b047f229454085d61e51fcb75ec0ddb64a0bf2294540
  bbox:
  - -122.8749873
  - 42.3272903
  - -122.8744614
  - 42.3277681
  index_anchor_offset_m: 1.34
---

# 96000629 — Medford Southern Pacific Railroad Passenger Depot

147 N. Front St., Medford, Jackson County, Oregon.

Status **finished**. GERS `3c575643-edaf-475c-8df7-f76bf7196733`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000629.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Central length oversize merged, assumptive lobe; eaves in polygon

## Judge / review summary

Review verdicts: Verdict: HELD — footprint merged/oversize centrally. | Verdict: **held** (held preserved). independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000629 Medford Southern Pacific Railroad Passenger Depot — manual review**

Verdict: HELD — footprint merged/oversize centrally.
Sources: nomination Text read (Section 7), Photos viewed.
Evidence: 1910, 1-story, central 48×64′8″ + N baggage/S boiler wings 34′4″ wide, 48×126 ft plan; 6/12 red terra-cotta S-tile hip, 7 ft eaves on outriggers/brackets/granite corbels; buff pebble-dash stucco framed by rusticated red brick; 12/1 + 8/1 windows; stationmaster bay W; double/freight doors w/ transoms; S chimney; twin ridge vents.
Footprint: 54.3 m long, central 36.1 m vs nomination 38.4 m total walls (42.7 incl eaves), central 19.7 m. Widths match walls+7 ft eaves. Model rooted in footprint as eave plan, walls inset 2.1 m; central proportions stretched — do not publish until rematch/footprint split.
Iterations: render1 roof saturated, brackets sign-like → AZ105, tile desaturated, brackets shortened. Render2 depot form/eaves read correctly despite stretch.
Gaps: tile coursing, bracket curvature, sash lights, MEDFORD sign lettering simplified.

### Independent review — iteration 3
Reviewer did not sculpt this model. Sources: cache Text read (Section 7), cache Photos viewed (pages 1-13 odd), render2 viewed; fixed largest discrepancies in `pipeline/manual/96000629.py`, reran with argument `3`, viewed render3.
Verdict: **held** (held preserved).
Fixes: Replaced single long hip + central hip with three stepped hip volumes: central wider/higher (ridge 8.55), N/S wings narrower/lower (ridge 7.45), per photos 1/9/11 and text three-volume plan.
Remaining: HELD preserved: footprint 54.3m/central 36.1m vs nomination 38.4m total/19.7m central - merged/oversize, needs rematch or footprint split; do not publish as sited.
Renders: render1, render2, render3.
