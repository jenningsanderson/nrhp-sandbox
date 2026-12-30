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
lon: -122.6970113
lat: 45.5144714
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
