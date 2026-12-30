---
nrhp_ref: '83002157'
nrhp_refs_all:
- '83002157'
name: Nevada-California-Oregon Railway Passenger Station
state: oregon
county: Lake
county_slug: lake
city: Lakeview
address: 1400 Center St.
gers_id: 2beaf817-c2f2-45ef-88dd-ec46d0725ea0
status: finished
publishable: true
held_reason: null
lon: -120.35594492
lat: 42.18944802
eave_height_m: 6.4
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002157.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002157.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002157
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/83002157.py
model_file: models/oregon/lake/models-by-gers/2beaf817-c2f2-45ef-88dd-ec46d0725ea0.gltf
index: models/oregon/lake/index.yaml
anchor:
  lon: -120.35594492
  lat: 42.18944802
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a51710b5c8165ec0cc086f0f421845402eb6ffb7c8165ec0c3ceb9803c184540e8f86871c6165ec00590357e3c1845405f5a796ec6165ec0790a140c42184540a51710b5c8165ec0cc086f0f42184540
  bbox:
  - -120.3560009
  - 42.1893461
  - -120.3558613
  - 42.189516
  index_anchor_offset_m: 2.2
---

# 83002157 — Nevada-California-Oregon Railway Passenger Station

1400 Center St., Lakeview, Lake County, Oregon.

Status **finished**. GERS `2beaf817-c2f2-45ef-88dd-ec46d0725ea0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002157.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint 11.5x18.8m exceeds text 9.1x18.3m; pavilion+bay absorbed into rectangle, main/pavilion split inferred at south 3.8m
- Overture heightM 5.67 contradicted by 2 stories+hip in text/photos; eave 6.4/ridge 9.3/chimney 10.15 estimated from photo proportions

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002157 Nevada-California-Oregon Railway Passenger Station (Lakeview) — REVIEW**

Status: **publishable**

Evidence: Nomination Text read (Sec.7), Photos PDF (4pp) rendered and viewed. 1912, ~30x60ft, 2-story red brick, ashlar belt course/trim, mission-tile hip roof, broad bracketed eaves, west polygonal telegraph bay, south arcaded Mission pavilion with curvilinear gable, segmental-arch ground openings, upper window banks, marquee portals with LAKEVIEW sign, 2 chimneys.

Iteration: Render1 roof overhang/pavilion gable/brackets read wrong vs photo; reduced hip overhang, seated gable steps flush, enlarged then darkened/offset eave brackets, sign fields flush. Render2 viewed: bracketed hip-roof brick station with south arcade (far-side sign is painter-sort artifact in preview render only).

Gaps/held: Footprint 11.5x18.8m wider than text 9.1x18.3m (pavilion/bay absorbed); main/pavilion split inferred. Overture heightM 5.67 rejected vs 2 stories+hip; eave 6.4/ridge 9.0/chimney 10.15 estimated.

Script: `pipeline/manual/83002157.py` · Renders: render1, render2

Independent review (iteration 3): Reviewer did not sculpt; cache Text re-read, Photos viewed, render2/script/metadata checked. Fix: Pale eave brackets shifted between upper windows, ground openings narrowed/raised, wide segmental-arch portal overlay E+W and enlarged LAKEVIEW sign fields; render3 viewed — portal/brackets read closer to photo, far-side sign painter-sort artifact remains preview-only.

Verdict: **publishable**.

Renders: render3 (added)
