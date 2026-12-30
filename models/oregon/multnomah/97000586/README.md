---
nrhp_ref: '97000586'
nrhp_refs_all:
- '97000586'
name: Annand--Loomis House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1825 SW. Vista Ave.
gers_id: f7fde955-1856-4b87-95ad-5821b9e0478c
status: finished
publishable: true
held_reason: null
lon: -122.69697541764705
lat: 45.51448804705882
eave_height_m: 7.3
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000586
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
source_script: pipeline/manual/97000586.py
model_file: models/oregon/multnomah/models-by-gers/f7fde955-1856-4b87-95ad-5821b9e0478c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69697541764705
  lat: 45.51448804705882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001100000028db1bd79aac5ec071a6ae21ddc14640b11de7919aac5ec04d9c8136dec14640150ecef19bac5ec011c64fe3dec146402790c82d9cac5ec05f7d3cf4ddc1464027bb3e189dac5ec005042967dec1464062fe65529eac5ec0d8351081d9c14640e00e79709cac5ec0506caa93d8c14640150b32b89cac5ec00f3b9d75d7c14640c2120f289bac5ec06e5d7bb0d6c146406fcf98ee9aac5ec0502a2b97d7c14640ec0786bd9aac5ec07476d77ed7c14640b70bcd759aac5ec0b5a7e49cd8c14640e1e93af999ac5ec04406a85fd8c1464076dabf5799ac5ec0c6c4e6e3dac14640ab49a6f999ac5ec06c1dc132dbc146409494aaa399ac5ec0cbf1af8adcc1464028db1bd79aac5ec071a6ae21ddc14640
  bbox:
  - -122.6971632
  - 45.5143643
  - -122.6968593
  - 45.5146145
  index_anchor_offset_m: 3.35
---

# 97000586 — Annand--Loomis House

1825 SW. Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f7fde955-1856-4b87-95ad-5821b9e0478c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000586.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 6.1 below 2.5-story photo massing: eave 7.3/ridge 10.1 estimated from text+photo; verandah/portico extend beyond footprint edge; dormer arch simplified
- Render1->2 + independent-review render3 recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000586 Annand--Loomis House — REVIEW**

Status: **publishable**

Evidence: Text+photos read/viewed. White clapboard 2.5-story Georgian, hip roof, colossal pedimented N portico, rounded balcony, verandah, 7 dormers, 3 brick chimneys.

Iteration (render1 -> render2, vs photo/text): Render1 ridge high, dormers small vs north-facade photo -> lowered ridge, enlarged dormers. Render2 portico/balcony/dormers match photo read.

Gaps/held: Overture 6.1 undercounts; heights estimated; verandah extends past footprint. Not held — footprint matches queue evidence.

Script: `pipeline/manual/97000586.py` · Renders: render1, render2

### Independent review (render3)

Reviewer did not sculpt this model. Verdict: **publishable** (held preserved: false).

Re-read cache Text (partial/interior-heavy) and viewed Photos pp.1,3: north facade colossal portico with FLAT entablature roof, rounded balcony, gabled dormers with arched windows, hip roof. Render2 largest defect: invented pedimented portico contradicting photos. Fixed: pediment removed, flat portico slab + cornice. Render3 viewed: portico matches photo read; dormers still blank-faced and chimneys oversized (remaining gaps). Footprint point-in + exact address; verandah/portico extend past footprint; not held.

Renders: render1, render2, render3
