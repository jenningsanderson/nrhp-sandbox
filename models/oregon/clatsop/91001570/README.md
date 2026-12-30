---
nrhp_ref: '91001570'
nrhp_refs_all:
- '91001570'
name: Fullam, William and Nellie, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Seaside
address: 781 S. Prom
gers_id: 42f2379c-cb4a-4541-b7f1-5de3d5963c6a
status: finished
publishable: true
held_reason: null
lon: -123.93067321999999
lat: 45.98948206
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001570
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
source_script: pipeline/manual/91001570.py
model_file: models/oregon/clatsop/models-by-gers/42f2379c-cb4a-4541-b7f1-5de3d5963c6a.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.93067321999999
  lat: 45.98948206
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000099a729b88efb5ec057bb815da8fe4640c11a67d391fb5ec098906a33a9fe4640af7ec74b92fb5ec02e008dd2a5fe4640870b8a308ffb5ec0ed2aa4fca4fe464099a729b88efb5ec057bb815da8fe4640
  bbox:
  - -123.9308042
  - 45.98941
  - -123.9305859
  - 45.9895386
  index_anchor_offset_m: 1.89
---

# 91001570 — Fullam, William and Nellie, House

781 S. Prom, Seaside, Clatsop County, Oregon.

Status **finished**. GERS `42f2379c-cb4a-4541-b7f1-5de3d5963c6a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001570.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001570 — Fullam, William and Nellie, House (Seaside)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/91001570-Text.pdf, 91001570-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1.5st Craftsman/Bungalow rectangular, truncated hip deep eaves, 4 hip dormers, wood shingle siding, wrap porch SW enclosed, interior chimney, fronts Prom west; photo hip roof dormers enclosed porch shingle base

Model: bespoke `pipeline/manual/91001570.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 175 m2, GERS `42f2379c-cb4a-4541-b7f1-5de3d5963c6a`).
Eave 3.8 m, total 6.2 m, roof `hip`, floors/opening rows 2,
front azimuth ~281deg. Features written in script: porch, dormers:2, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/91001570.py`; packet `models/oregon/by-gers/42f2379c-cb4a-4541-b7f1-5de3d5963c6a/model.gltf` +
`metadata.json` (105921 bytes, sha256 30b01a414de2…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/91001570-Text.pdf`), nomination photos viewed (`91001570-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: only two small dormers and open porch: Sec7/photo show four hip dormers and enclosed wrap porch with shingle base; two more hip dormers, glazed enclosed-porch front and shingle base band added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
