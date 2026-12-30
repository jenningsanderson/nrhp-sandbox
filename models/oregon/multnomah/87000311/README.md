---
nrhp_ref: '87000311'
nrhp_refs_all:
- '87000311'
name: Portland Fire Station No. 17
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 824 N.W. Twenty-fourth Ave.
gers_id: 19563f84-eb7f-4e60-905d-a3a9a985b086
status: finished
publishable: true
held_reason: null
lon: -122.70024492222223
lat: 45.52875392222222
eave_height_m: 8.35
total_height_m: 10.36
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000311
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/87000311.py`,
    renders render1/render2/render3. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000311.py
model_file: models/oregon/multnomah/models-by-gers/19563f84-eb7f-4e60-905d-a3a9a985b086.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70024492222223
  lat: 45.52875392222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000077de9edcfac5ec04e147c2eaec3464036188ff7cfac5ec05e036c51b0c346400a140c42d4ac5ec03556ac2bb0c34640939bf232d4ac5ec04e48c6c5acc346402ae09ee7cfac5ec078f585ebacc34640b37e8eeacfac5ec00163c790adc3464019479b99cfac5ec0bfa14b93adc34640a2e58a9ccfac5ec00c530031aec34640077de9edcfac5ec04e147c2eaec34640
  bbox:
  - -122.7004552
  - 45.5287101
  - -122.7001709
  - 45.5288183
  index_anchor_offset_m: 6.92
---

# 87000311 — Portland Fire Station No. 17

824 N.W. Twenty-fourth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `19563f84-eb7f-4e60-905d-a3a9a985b086`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000311.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Engine doors modelled glazed-panel historic form (photos) though roll-up replacements existed at nomination; text says owner intended restoring swing doors
- Overture heightM 9.0 vs text 34ft/10.36m peak - text adopted for stepped parapet peak

## Judge / review summary

Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/87000311.py`, renders render1/render2/render3. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000311 Portland Fire Station No. 17 — manual review**

Verdict: publishable (not held). Script `pipeline/manual/87000311.py`, renders render1/render2/render3.
### Evidence read/viewed
- Nomination text Sec.7: 1912, 38x68 ft plan, 2 stories, 34 ft to peak, faces west; red clinker brick facade, cement plaster sides/back; peaked roof with step-gabled parapet, cream diamond + PFD initials; wide sheet-metal cornice on consoles; diamond-in-rectangle cream frieze panels; cream pilasters/lintels/sills; central recessed semicircular Palladian window pair; dual engine bays with cream lintels; pedimented Ionic portico with tile roof; cream base courses; two-story hose drier on rear elevation.
- Photos viewed (12-photo packet): historic west facade c.1916, engine-bay doors/portico detail 1914, 1986 west/south/north elevations, east rear hose tower, interiors.
- Queue: footprint main block 20.4x11.5 m matches 68x38 ft plus east hose-drier protrusion; heightM 9.0, floors 2, GERS 19563f84-eb7f-4e60-905d-a3a9a985b086.
### Model
Cement-plaster footprint mass, clinker-brick west facade overlay, eave 8.35 m, low-pitched roof behind parapets, stepped parapet gable to 10.36 m (34 ft) with cream diamond/PFD plaque, console cornice + diamond frieze, dual glazed engine doors, Ionic portico with pediment, Palladian pair flanked by small/large windows and cream pilasters, sparse plaster side windows, rear hose-drier tower with slit window.
### Iterations
1. Render1 (az35, SE/rear): west facade hidden; az305 then showed brick overlay mostly buried by slanted footprint edge, portico/Palladian weak.
2. Render2 (az305, SW): facade overlay/openings/cornice shifted proud, portico columns enlarged/forward, Palladian pair widened with centre mullion. Vs historic west photo: dual bays, portico, Palladian centre, diamond frieze and stepped parapet read correctly.
### Gaps
- Engine doors modelled in historic glazed-panel form (photos); roll-up replacements existed at nomination, text says owner intended restoring swing doors.
- Overture heightM 9.0 vs text 34 ft/10.36 m peak; text adopted.

### Independent review (iteration 3)
Reviewer did not sculpt this model. Re-read cache nomination Text (Sec.7), viewed cache Photos packet (contact sheet), render2, script and metadata; fixed largest discrepancy, reran script for render3, viewed render3.
- Verdict: publishable (not held) — preserved.
- Fix: Engine doors were solid dark-brown slabs; historic photos show glazed-panel swing doors — rebuilt as glazed grid with cream muntins + solid lower panel; cream diamond and PFD plaque overlapped — separated (diamond above plaque, per text); portico pediment/roof enlarged.
- Residual gaps: Glazed historic doors vs roll-up doors at nomination remains labelled gap; side windows seen through roof slope in render are painter-sort artifacts, not geometry; hose-drier slit simplified.
