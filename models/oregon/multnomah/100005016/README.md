---
nrhp_ref: '100005016'
nrhp_refs_all:
- '100005016'
name: Multnomah School
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 7688 SW Capitol Hwy.
gers_id: 51520685-5e42-4258-8bff-6401e7f56aba
status: finished
publishable: true
held_reason: null
lon: -122.7098543
lat: 45.4682845
eave_height_m: 4.5
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005016
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable, held=false preserved, complex flagged. SUBSTITUTE
    SHPO text re-read independently; nomination photos NOT viewed. Matched footprint is main school only;
    6 portable classrooms not modelled (flagged). independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100005016.py
model_file: models/oregon/multnomah/models-by-gers/51520685-5e42-4258-8bff-6401e7f56aba.gltf
index: models/oregon/multnomah/index.yaml
---

# 100005016 — Multnomah School

7688 SW Capitol Hwy., Portland, Multnomah County, Oregon.

Status **finished**. GERS `51520685-5e42-4258-8bff-6401e7f56aba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005016.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Photo-unverified colours/pitch; tile shed roof as band, central block position from footprint protrusion; portable classrooms + pottery shed + steel shed not modelled
- Independent review render2->3: North wings broad multilight groups (W 4 bays w5.2, E 5 groups w5.0; text 4 bays/wing of 7-light groups), east elevation 10 bays w3.4 (text ten equal bays, was 7 small), clay-tile shed band widened offset 0.5->0.85, skylights shrunk. Remaining: Photo-unverified colours/pitch; tile shed as band; flat-roof fan over concave footprint simplified.

## Judge / review summary

Review verdicts: Verdict: Publishable, held=false preserved, complex flagged. SUBSTITUTE SHPO text re-read independently; nomination photos NOT viewed. Matched footprint is main school only; 6 portable classrooms not modelled (flagged). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100005016 Multnomah School (Portland) — MANUAL REVIEW**

Publishable (held=false), complex flagged. GERS 51520685-5e42-4258-8bff-6401e7f56aba, 4,450 m², heightM 6.2 adopted as central hip top.
SUBSTITUTE SOURCE: NPS cache Text/Photos .bad. Oregon SHPO nomination copy SG100005016 read via web. Nomination photos NOT viewed.
Evidence (text): 1923 Spanish Colonial Revival 1-story stucco, multilight steel-sash, red clay-tile shed roof at perimeter, central block hipped tile roof + stucco entry surround/panel, 1925 gyms flat roof, 1929 E addition 10 bays, skylights. Complex = 7 contributing (main school + 6 portable classrooms W); matched footprint is main school only — portables/pottery shed/steel shed not in footprint, not modelled (flagged, not held: matched building is correct).
Iterations: render1 roof fan dark brown dominated, N entry at back; render2 AZ=215 N-entry view, lighter membrane roof so red tile perimeter band + central hip read, placeholder panels removed.
Gaps: photo-unverified colours/pitch; tile shed as perimeter band; central-block position from footprint N protrusion.

### INDEPENDENT REVIEW (render3)
Reviewer did not sculpt. Cache Text re-read; Photos viewed where digitized, labelled SHPO substitute re-read where cache .bad (photos NOT viewed there). Render2/script/REVIEW/metadata checked.
Largest fix: North wings broad multilight groups (W 4 bays w5.2, E 5 groups w5.0; text 4 bays/wing of 7-light groups), east elevation 10 bays w3.4 (text ten equal bays, was 7 small), clay-tile shed band widened offset 0.5->0.85, skylights shrunk.
Verdict: Publishable, held=false preserved, complex flagged. SUBSTITUTE SHPO text re-read independently; nomination photos NOT viewed. Matched footprint is main school only; 6 portable classrooms not modelled (flagged).
Remaining gaps: Photo-unverified colours/pitch; tile shed as band; flat-roof fan over concave footprint simplified.
Iterations: 3. Renders: render1, render2, render3.
