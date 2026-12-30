---
nrhp_ref: '91000739'
nrhp_refs_all:
- '91000739'
name: Fisher, Joseph, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 103 College St.
gers_id: cd3e8caa-22ce-4b6e-8bd1-14c909d06fd1
status: finished
publishable: true
held_reason: null
lon: -114.09077939999999
lat: 46.51193775454545
eave_height_m: 3.35
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000739.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000739.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000739
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 89m2 notched east = recessed porch form; pyramidal roof over local envelope
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000739.py
model_file: models/montana/ravalli/models-by-gers/cd3e8caa-22ce-4b6e-8bd1-14c909d06fd1.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09077939999999
  lat: 46.51193775454545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b00000096517644cf855cc06c38d153894147408fa50f5dd0855cc019969a9889414740a7881dd7d0855cc0c7eb66eb8541474025c74219cf855cc09ee2827d8541474072a9a514cf855cc0c88f42a38541474001f15fc5ce855cc06859f78f854147402526039bce855cc0fdb671d5864147406c5f9be8ce855cc05cedbce8864147405b22bce2ce855cc05616e016874147400d0fab89cf855cc03e02243f8741474096517644cf855cc06c38d15389414740
  bbox:
  - -114.0908716
  - 46.5118863
  - -114.0907352
  - 46.5120116
  index_anchor_offset_m: 7.13
---

# 91000739 — Fisher, Joseph, House

103 College St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `cd3e8caa-22ce-4b6e-8bd1-14c909d06fd1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000739.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 89m2 notched east = recessed porch form; pyramidal roof over local envelope

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000739 Fisher, Joseph, House — manual review**

- GERS: `cd3e8caa-22ce-4b6e-8bd1-14c909d06fd1`  City: Stevensville  Address: 103 College St.
- Script: `pipeline/manual/91000739.py`  Model: `models/montana/by-gers/cd3e8caa-22ce-4b6e-8bd1-14c909d06fd1/model.gltf` (69348 bytes, 444 tris, eave 3.35m total 6.55m)
- Sources viewed: nomination Text PDF Section 7/description (pdftotext, cache `conflation/batch2/cache/91000739-Text.pdf`) + Photos PDF pages rendered and viewed (cache `conflation/batch2/cache/91000739-Photos.pdf`; Photos PDF p.1 east+south (p.2 caption)). No text-only/substitute: both PDFs fetched 200, cache-first sequential.
- Renders: render1, render2 in ``; iterations=2.
- Held: False (publishable)

### Evidence
- Text: 1st pyramidal cottage square, clapboard corner boards, overhanging eaves exposed rafters beadboard frieze, dormers front gabled + 2 shed shingle-sided, east recessed porch entry north wall, north 2/2 flanked fixed, south 2 symmetrical, west hip projection, SW enclosed porch band windows
- Photo E/S viewed: mid-dark walls light trim, pyramidal roof, east gable dormer, south shed dormer, recessed porch

### Iteration (render vs photo)
Render1 frieze box top formed white slab over pyramidal base; replaced with walls-only band, render2 az35 E/S: pyramidal roof, dormers, recessed porch vs photo.
Render2 viewed and compared with nomination photo(s); largest discrepancies fixed above. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 89m2 notched east = recessed porch form; pyramidal roof over local envelope

### Gaps / inference (labeled)
- Wall hue inferred from B&W photo value only (warm gray-brown), labeled
- Pedimented heads/exposed rafters simplified; rear garage noncontributing omitted
- Height: 1st + pyramidal roof/dormers from text/photo; Overture height 2.37m is eave underestimate

### Independent review tranche 4 (2026-12-27, reviewer did not sculpt)

- Verdict: **fixed** — publishable; cache text read (`conflation/batch2/cache/91000739-Text.pdf`), photos + render2 viewed, script/metadata challenged.
- Footprint fit: 89m2 notched footprint fits square cottage + recessed porch; publishable
- Largest discrepancies fixed: Square 9.2x9.2 massing + true pyramidal roof (was elongated footprint extrusion); East porch genuinely recessed with side cheeks/posts (was protruding glass box); Dormers scaled down, pedimented heads added.
- Render3: render3 (az35, z-buffer via _independent_review_helpers.render_z; viewed and iterated — painter render hid columns/panels, prism segment bug fixed in _t4_helpers).
- Remaining gaps: Wall hue still inferred from B&W value.
- Output: model.gltf 79370 bytes, 508 tris, eave 3.35m total 6.3m; metadata iterations=3, independentReview+gaps recorded.
