---
nrhp_ref: '10000599'
nrhp_refs_all:
- '10000599'
name: Arlington Club
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 811 SW Salmon St
gers_id: 1d1d6bcc-d15d-4990-a2d6-6a85288b209a
status: finished
publishable: true
held_reason: null
lon: -122.68182308
lat: 45.51793907
eave_height_m: 18.55
total_height_m: 19.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000599.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000599.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000599
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/10000599.py
model_file: models/oregon/multnomah/models-by-gers/1d1d6bcc-d15d-4990-a2d6-6a85288b209a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68182308
  lat: 45.51793907
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a0000005dc30c8da7ab5ec01732b2bf47c246404ecc1f78a1ab5ec0ef90628044c24640c6d743a09fab5ec068aed3484bc24640328e36339fab5ec0bba6f6d84cc24640f52a323aa0ab5ec06760e4654dc24640d7dd3cd5a1ab5ec04f3283424ec24640b3a5fdc5a2ab5ec0d871b2c34ec246405fb87361a4ab5ec0bf4351a04fc2464040852348a5ab5ec0e347461850c246405dc30c8da7ab5ec01732b2bf47c24640
  bbox:
  - -122.6821015
  - 45.5177155
  - -122.6815918
  - 45.5180693
  index_anchor_offset_m: 8.29
---

# 10000599 — Arlington Club

811 SW Salmon St, Portland, Multnomah County, Oregon.

Status **finished**. GERS `1d1d6bcc-d15d-4990-a2d6-6a85288b209a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000599.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Light well shown as roof recess only; balustrade as coping band; total below Overture 20.6 (parapet est.)
- Render1->2 + independent-review render3 recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**10000599 Arlington Club — REVIEW**

Status: **publishable**

Evidence: Text read; Photos .bad — SUBSTITUTE web labelled. 4-story red-brick/white terra-cotta Classical Revival, S 5 bays, water-table+belt, Ionic entry, upper single+half windows, cornice/parapet, flat roof/light well.

Iteration (render1 -> render2, vs photo/text): Render1 flat-roof fan + light-well red star, hollow parapet, south foreshortened -> solid rotated roof slab, lower parapet, az18. Render2 brick block w/ entry + belt/cornice vs text.

Gaps/held: Light well as roof inset; balustrade as coping band. Not held — footprint matches queue evidence.

Script: `pipeline/manual/10000599.py` · Renders: render1, render2

### Independent review (render3)

Reviewer did not sculpt this model. Verdict: **publishable** (held preserved: false).

Re-read cache Text exterior (Photos .bad, substitute labelled): 4-story+basement, 100x100ft parcel, S 5 bays, water-table+belt, Ionic entry, upper 5 single+4 half, dentil cornice, brick parapet w/ terra-cotta balustrades, flat asphalt roof, central light well from 3rd floor. Render2 largest defect: light well read as red pyramid in hollow parapet. Fixed: inset flat roof below coping + flat dark light-well inset with terra-cotta frame. Render3 viewed: flat roof/light well read correctly. Footprint point-in + exact address + name; not held.

Renders: render1, render2, render3
