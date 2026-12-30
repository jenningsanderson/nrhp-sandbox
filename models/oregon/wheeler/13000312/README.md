---
nrhp_ref: '13000312'
nrhp_refs_all:
- '13000312'
name: Fossil Public School
state: oregon
county: Wheeler
county_slug: wheeler
city: Fossil
address: 404 Main St.
gers_id: f07c0f62-2d1a-4d24-b955-ee887afbe943
status: finished
publishable: true
held_reason: null
lon: -120.21251846666665
lat: 45.000196922222216
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000312
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/13000312.py
model_file: models/oregon/wheeler/models-by-gers/f07c0f62-2d1a-4d24-b955-ee887afbe943.gltf
index: models/oregon/wheeler/index.yaml
anchor:
  lon: -120.21251846666665
  lat: 45.000196922222216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000053c5f940970d5ec0dc5a70500c804640e6d1e8699b0d5ec05fdd674b0c804640bc523b689b0d5ec04e6441bc098046405171d2ea9a0d5ec04e6441bc098046409f5335e69a0d5ec0ed180dcf01804640165685619b0d5ec0585936ce01804640ecd6d75f9b0d5ec0bffc0406ff7f46404da90139970d5ec03c7a0d0bff7f464053c5f940970d5ec0dc5a70500c804640
  bbox:
  - -120.2126107
  - 44.9999702
  - -120.2123549
  - 45.0003758
  index_anchor_offset_m: 4.59
---

# 13000312 — Fossil Public School

404 Main St., Fossil, Wheeler County, Oregon.

Status **finished**. GERS `f07c0f62-2d1a-4d24-b955-ee887afbe943`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000312.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**13000312 — Fossil Public School (Fossil)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Exterior photo embedded in Text PDF (Photos PDF placeholder); viewed embedded photo.

Evidence: 2st Classical Revival Fossil school 1924, stucco/sandstone, about 141x57ft, shallow west projecting bays, metal hip roof, cupola and brick chimney; embedded photo side/front

Model: bespoke `pipeline/manual/13000312.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 838 m2, GERS `f07c0f62-2d1a-4d24-b955-ee887afbe943`).
Eave 7.2 m, total 10.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
cupola missing; belvedere, chimney and entry portico added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/13000312.py`; packet `models/oregon/by-gers/f07c0f62-2d1a-4d24-b955-ee887afbe943/model.gltf` +
`metadata.json` (210633 bytes, sha256 a1b29a9454ba…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/13000312-Text.pdf`), nomination photos viewed (`13000312-Photos.pdf`, embedded exterior photos in the Text PDF), render2 compared with photo/text.
Largest discrepancy fix: cupola enlarged/raised above hip peak, tall portico columns replaced by arched entry bay (embedded exterior photo), stucco white + brown metal roof. Regenerated bespoke script (no procedural generator), render3 saved: render3.
