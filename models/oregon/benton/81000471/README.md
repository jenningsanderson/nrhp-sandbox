---
nrhp_ref: '81000471'
nrhp_refs_all:
- '81000471'
name: Bosworth, Dr. Ralph Lyman, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 833 NW Buchanan Ave.
gers_id: 59ea9758-d73e-4561-84a8-3cdfb4a2e546
status: finished
publishable: true
held_reason: null
lon: -123.26123067058825
lat: 44.57544640588235
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000471.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000471.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000471
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/81000471.py
model_file: models/oregon/benton/models-by-gers/59ea9758-d73e-4561-84a8-3cdfb4a2e546.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26123067058825
  lat: 44.57544640588235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000c5950e31b9d05ec0c123850daa494640a118b4ebb9d05ec03f092241a7494640060fd3beb9d05ec0f814a529a7494640a1eaa1c7b9d05ec0b6251708a7494640a1ed3d01b9d05ec00a9a3b9fa649464054f4d1f3b8d05ec016003ed3a649464061d6d52eb7d05ec0cff753e3a549464073b790ecb6d05ec063f9a9e0a64946407ff21c36b6d05ec087e93180a6494640af038cd3b5d05ec0512c5cfba74946406d2b07c4b5d05ec080b0f8f2a74946406ecfe27bb5d05ec0f165a208a9494640dd2230d6b7d05ec0dec66647aa4946400dbed5dfb7d05ec0205ad020aa494640ef2e617eb8d05ec04430b374aa4946405498adabb8d05ec0eb460ec7a9494640c5950e31b9d05ec0c123850daa494640
  bbox:
  - -123.2613477
  - 44.575375
  - -123.2610769
  - 44.5755144
  index_anchor_offset_m: 2.14
---

# 81000471 — Bosworth, Dr. Ralph Lyman, House

833 NW Buchanan Ave., Corvallis, Benton County, Oregon.

Status **finished**. GERS `59ea9758-d73e-4561-84a8-3cdfb4a2e546`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000471.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000471 — Bosworth, Dr. Ralph Lyman, House (Corvallis)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/81000471-Text.pdf`, `81000471-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1922 English Cottage 2st brick/stucco 41x30ft, hip + cross gable east, 14x18ft solarium segmental-arched multipane, red composition shingles, tapered chimney clay pots; photo white stucco/solarium

Model: bespoke `pipeline/manual/81000471.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 209 m2, GERS `59ea9758-d73e-4561-84a8-3cdfb4a2e546`).
Eave 6.2 m, total 8.8 m, roof `hip`, floors/opening rows 2.
Features written in script: solarium, chim, gablet, arch.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/81000471.py`; packet `models/oregon/by-gers/59ea9758-d73e-4561-84a8-3cdfb4a2e546/model.gltf` +
`metadata.json` (117463 bytes, sha256 dbdb189c987d…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000471-Text.pdf`), nomination photos viewed (`81000471-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: solarium sat centre-front like a garage and blank arch panel dominated entry; solarium shifted to east end (side=front-right edge), arch panel shrunk to segmental entry, azimuth to south front. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
