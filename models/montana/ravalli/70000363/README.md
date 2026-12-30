---
nrhp_ref: '70000363'
nrhp_refs_all:
- '70000363'
name: Fort Owen
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: About 0.5 mi. NW of Stevensville
gers_id: 8d815eeb-565f-4633-8eb0-bcac10ce50dd
status: finished
publishable: true
held_reason: null
lon: -114.09705966000001
lat: 46.51988444
eave_height_m: 3.3
total_height_m: 3.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000363
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/70000363.py
model_file: models/montana/ravalli/models-by-gers/8d815eeb-565f-4633-8eb0-bcac10ce50dd.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09705966000001
  lat: 46.51988444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t3/phase1.json
  footprint_wkb_hex: 01030000000100000005000000031c8c2235865cc02e22e5828e424740856a398636865cc0d5a8d1f58e424740babf7adc37865cc04a0c022b874247403771cd7836865cc00ec63eb786424740031c8c2235865cc02e22e5828e424740
  bbox:
  - -114.0971595
  - 46.5197362
  - -114.0969931
  - 46.5199878
  index_anchor_offset_m: 56.89
---

# 70000363 — Fort Owen

About 0.5 mi. NW of Stevensville, Stevensville, Ravalli County, Montana.

Status **finished**. GERS `8d815eeb-565f-4633-8eb0-bcac10ce50dd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/70000363.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive east-wing identification; reconstructed walls/bastions not modeled
- Roof form approximated low flat/parapet from photos
- Adobe colour from text/photos B/W

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**70000363 Fort Owen — REVIEW (Tier C tranche 3 WEST 2026-12-28)**

Match: matched GERS 8d815eeb-565f-4633-8eb0-bcac10ce50dd assumptive=True tier C distanceM 45.83
Evidence: 8d815eeb (46m,182m2,27x6.6m long range, contains 99 Fort Owen Ranch Road, Fort Owen State Park place 12m) accepted assumptive as east barracks: long low range proportions match HABS photo; 0a2d2b39 (43m,55m2 S end) rejected well-house/bastion scale; fbbfbbd6/25bfe2e0 (60-63m, contains 100 Fort Owen Ranch Road, Summit Career Center) rejected modern campus buildings E

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000363.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000363.pdf (cache conflation/tierc-t3/cache/70000363-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3, 'materials': 3.5, 'footprintFit': 3.5} mean 3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- Assumptive east-wing identification; reconstructed walls/bastions not modeled
- Roof form approximated low flat/parapet from photos
- Adobe colour from text/photos B/W

Result: finished models/montana/ravalli/models-by-gers/8d815eeb-565f-4633-8eb0-bcac10ce50dd.gltf bytes=51770 sha256=fbd6a9d1cd23d33978d6cd5169f939149e4b2b35e6f5c561708ca498ce06578f
