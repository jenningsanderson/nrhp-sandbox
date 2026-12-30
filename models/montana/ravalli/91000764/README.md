---
nrhp_ref: '91000764'
nrhp_refs_all:
- '91000764'
name: Stevensville Grade School--United Methodist Church
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 216 College St.
gers_id: 3bcc381b-ee91-4fba-bb78-b82fd64ab1d3
status: finished
publishable: true
held_reason: null
lon: -114.08995096666666
lat: 46.509950277777776
eave_height_m: 5.66
total_height_m: 14.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000764.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000764.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000764
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon 46.1x34.8m merges the church (west cluster, local v0..21.7:
    portico, ells, north wing, south wing, rear addition) with a large later hall to the east (v21.7..42.8).
    Only the church modeled, rooted on west-cluster outline; east hall portion left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000764.py
model_file: models/montana/ravalli/models-by-gers/3bcc381b-ee91-4fba-bb78-b82fd64ab1d3.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08995096666666
  lat: 46.509950277777776
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000001b000000737beea9c1855cc0f1d995f14a41474096067e54c3855cc003a1ab634b414740f598edafc3855cc0dbe5b6d84841474042bdcfa7c4855cc0c904fc1a49414740950046e1c4855cc0d00f238447414740adb54137c5855cc08244c99a47414740b3446799c5855cc01e9f35e444414740faaead44c5855cc06c6a8fcd444147400c03965cc5855cc0667f452344414740902c0549c4855cc03da473d943414740a785dc56c4855cc0ccd4247843414740316f1f03c3855cc06d42b51c43414740baf605f4c2855cc0434d3e8743414740f0c74851c2855cc007639f5b434147402035dc36c2855cc0d7c45d18444147405b3920aec1855cc042d774f343414740d3832799c1855cc0bf0cc688444147404a16e6f3c0855cc0ef62505c44414740260f5542c1855cc0e4784f2f42414740eca6ef90bd855cc05077f93141414740048d9944bd855cc04f290a4f43414740ab8ceb84bc855cc0d882de1b43414740b8b06ebcbb855cc0227e0fa8484147409a4f0c7fbc855cc02ee411dc48414740ff452b52bc855cc01c45d61a4a4147407f85cc95c1855cc08651b5824b414740737beea9c1855cc0f1d995f14a414740
  bbox:
  - -114.0901855
  - 46.5098021
  - -114.0895835
  - 46.5101169
  index_anchor_offset_m: 4.75
---

# 91000764 — Stevensville Grade School--United Methodist Church

216 College St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `3bcc381b-ee91-4fba-bb78-b82fd64ab1d3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000764.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- originally a two-story, three-room, cross-shaped building
- two-story, fullypedimented portico was projected from the original gable
- Supported on tall Tuscan columns
- gabled pediment was ornamented with a central circular window
- octagonal cupola/bell tower was placed at the ridgeline on a square base
- cupola is surrounded by a square-posted balustrade; a weathervane is located atop a simple finial

## Footprint mismatch

MAJOR: Overture polygon 46.1x34.8m merges the church (west cluster, local v0..21.7: portico, ells, north wing, south wing, rear addition) with a large later hall to the east (v21.7..42.8). Only the church modeled, rooted on west-cluster outline; east hall portion left empty.

## Gaps

- Large east hall merged in footprint not modeled (see footprintMismatch).
- Block split (central/ells/north wing/south wing/rear addition) interpreted from detailed west-cluster footprint outline + text/photos; interior cross plan simplified.
- Heights by photo proportion (two tall stories, portico, cupola); manifest ML eave5.66/total13.0 noted, not used for eave.
- East dormer shed and fire-door stairs simplified from photo p.3/text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
