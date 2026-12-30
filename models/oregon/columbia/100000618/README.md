---
nrhp_ref: '100000618'
nrhp_refs_all:
- '100000618'
name: United States Post Office (Scappoose)
state: oregon
county: Columbia
county_slug: columbia
city: Scappoose
address: 52643 Columbia R. Hwy.
gers_id: f9aa9cec-ebbe-4d78-a8d3-86813f254fe1
status: finished
publishable: true
held_reason: null
lon: -122.87869053846154
lat: 45.75938536153846
eave_height_m: 4.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000618.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000618.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000618
  review: pipeline/manual-review/100000618-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint 578m2 vs 4516sqft building incl later loading dock/addition; dock mass
    retained in footprint walls
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/100000618.py
model_file: models/oregon/columbia/models-by-gers/f9aa9cec-ebbe-4d78-a8d3-86813f254fe1.gltf
index: models/oregon/columbia/index.yaml
anchor:
  lon: -122.87869053846154
  lat: 45.75938536153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000beb8f9eb3ab85ec025d52df136e1464016c7dc103eb85ec0797764ac36e14640d4ee57013eb85ec06269e04735e1464081f0fcfd3db85ec0cd4de5fe34e14640ec0214d93db85ec07b2de8bd31e14640c8540b363fb85ec022fc8ba031e14640c826f9113fb85ec0c5d1b0732ee14640a5e0849d3db85ec0dc4191932ee146407d59daa939b85ec05316cfea2ee146406b781fec39b85ec0afaa03c534e14640d0b359f539b85ec07302e49535e14640b28009dc3ab85ec014cc988235e14640beb8f9eb3ab85ec025d52df136e14640
  bbox:
  - -122.8788581
  - 45.7592301
  - -122.8785195
  - 45.7594892
  index_anchor_offset_m: 2.91
---

# 100000618 — United States Post Office (Scappoose)

52643 Columbia R. Hwy., Scappoose, Columbia County, Oregon.

Status **finished**. GERS `f9aa9cec-ebbe-4d78-a8d3-86813f254fe1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100000618.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 578m2 vs 4516sqft building incl later loading dock/addition; dock mass retained in footprint walls

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
