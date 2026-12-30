---
nrhp_ref: '12000085'
nrhp_refs_all:
- '12000085'
name: O.K. Theatre
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 208 W. Main St.
gers_id: 6e831b01-8a09-4478-b572-f4ab0f738e59
status: held
publishable: false
held_reason: 'Merged/oversize footprint: 75.7m-wide block row vs 60ft (18.3m) theatre; needs footprint
  split before publishing'
lon: -117.2795162
lat: 45.4252522
eave_height_m: 7.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000085
quality:
  verdict: held
  held_reason: 'Merged/oversize footprint: 75.7m-wide block row vs 60ft (18.3m) theatre; needs footprint
    split before publishing'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint 75.7x34.9m vs text 60x110ft (18.3x33.5m)
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **HELD** — held preserved, needs footprint split. independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000085.py
model_file: models/oregon/wallowa/models-by-gers/6e831b01-8a09-4478-b572-f4ab0f738e59.gltf
index: models/oregon/wallowa/index.yaml
---

# 12000085 — O.K. Theatre

208 W. Main St., Enterprise, Wallowa County, Oregon.

Status **held** — held: Merged/oversize footprint: 75.7m-wide block row vs 60ft (18.3m) theatre; needs footprint split before publishing. GERS `6e831b01-8a09-4478-b572-f4ab0f738e59`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000085.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 75.7x34.9m vs text 60x110ft (18.3x33.5m)

## Gaps

- HELD: Overture footprint 75.7x34.9m is merged block row (2668m2) vs building 18.3x33.5m; theatre sub-volume centred on NRHP point, neighbours not modelled
- Nomination Photos PDF not digitized (.bad); photo evidence from Text-PDF embedded photos, labelled substitute

## Judge / review summary

Review verdicts: Verdict: **HELD** — held preserved, needs footprint split. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000085 O.K. Theatre (Enterprise) — REVIEW**

Status: **HELD** — merged/oversize footprint

Evidence: Nomination Text read (Sec.7). Photos PDF is `.bad`/not digitized — NOT photo-PDF reviewed; photos/figures embedded in Text PDF pp.36-45 were rendered and viewed (stepped-parapet front, marquee, blank rear fly wall), plus Wikipedia/Oregon Historic Site Record as labelled substitute corroboration. 1918 board-form concrete, 60x110ft, 4 bays, 1-story west bay, stepped parapet + name plate, dentils/pilasters, tripartite projection windows, gable roof + wood louvered cupola, 3-story blank fly wall, brick chimney.

Iteration: Render1 gable roof too wide/high, swamping parapet; narrowed/lowered roof, shrank cupola. Render2 viewed: parapet/storefront front and fly tower read correctly.

Gaps/held: **HELD** — Overture footprint 75.7x34.9m (2668m2) is a merged block row vs building 18.3x33.5m. Theatre sub-volume centred on NRHP point (-7.6,+3.5); neighbours not modelled. Needs footprint split before publishing. Overture heightM 4.9 rejected (merged average).

Script: `pipeline/manual/12000085.py` · Renders: render1, render2

Independent review (iteration 3): Reviewer did not sculpt; cache Text re-read, Photos viewed (labelled substitute, see below), render2/script/metadata checked. Fix: Stepped parapet raised (centre 9.9->10.6m, sides 8.5->9.0), name plate enlarged, pilaster finials added, gable ridge lowered 9.5->9.2 behind parapet, fly tower raised 10.4->12.2m (3-story rear wall); render3 viewed. HELD preserved: merged 75.7m footprint. Photo correction: Photos PDF .bad; independent review viewed c.1919 historic photo Fig.6c embedded in Text PDF + photo list — modern front/rear prints are not embedded pp.36-45 as earlier note implied; labelled substitute only.

Verdict: **HELD** — held preserved, needs footprint split.

Renders: render3 (added)
