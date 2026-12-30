---
nrhp_ref: 08001383
nrhp_refs_all:
- 08001383
name: Eagle Butte School
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: Eagle Butte School Rd., 23 mi. off MT 80
gers_id: f79c2b2b-2712-4c88-a49f-5f8f616fd04a
status: finished
publishable: true
held_reason: null
lon: -110.16992029999999
lat: 47.885745740000004
eave_height_m: 3.35
total_height_m: 5.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001383
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/08001383.py
model_file: models/montana/chouteau/models-by-gers/f79c2b2b-2712-4c88-a49f-5f8f616fd04a.gltf
index: models/montana/chouteau/index.yaml
anchor:
  lon: -110.16992029999999
  lat: 47.885745740000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t5/phase1.json
  footprint_wkb_hex: 01030000000100000005000000ab2b5558df8a5bc063fd553662f147400a5c68f8e08a5bc02741c92e62f14740bd62fceae08a5bc0bf5afff85cf147405e32e94adf8a5bc0fa168c005df14740ab2b5558df8a5bc063fd553662f14740
  bbox:
  - -110.1699811
  - 47.8856498
  - -110.1698787
  - 47.8858097
  index_anchor_offset_m: 1.88
---

# 08001383 — Eagle Butte School

Eagle Butte School Rd., 23 mi. off MT 80, Fort Benton, Chouteau County, Montana.

Status **finished**. GERS `f79c2b2b-2712-4c88-a49f-5f8f616fd04a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001383.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint oversize vs 52x20ft text
- Windows plywood-covered in photos, modeled as sash per text
- Cistern structure not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08001383 Eagle Butte School — REVIEW (Tier C tranche5 east/north 2026-12-28)**

Match: matched GERS f79c2b2b-2712-4c88-a49f-5f8f616fd04a assumptive=True tier C distanceM 211.9
Evidence: Named f79c2b2b 'Eagle Butte School' (212m S of NRHP point, contains 3536 Eagle Butte School Road) accepted; only building within 1km except far N/NE clusters >1km; Polygon 7.8x17.8m/131m2 vs text 6.1x15.85m/97m2 oversize ~35% area, labelled; identity name+address exact, footprint-fit 3/5

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001383.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001383.pdf (cache conflation/tierc-t5/cache/08001383-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: tower/dormer/garage/gable/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 4, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.6. Footprint-fit >=2.5 required to publish.

### Gaps
- Footprint oversize vs 52x20ft text
- Windows plywood-covered in photos, modeled as sash per text
- Cistern structure not modeled

Result: finished models/montana/chouteau/models-by-gers/f79c2b2b-2712-4c88-a49f-5f8f616fd04a.gltf bytes=47047 sha256=d257066fd0338ad9b4ac100e6efe9075c7e609a105633b58a04061b154d4d377
