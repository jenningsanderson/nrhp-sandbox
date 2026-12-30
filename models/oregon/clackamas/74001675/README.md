---
nrhp_ref: '74001675'
nrhp_refs_all:
- '74001675'
name: Dibble, Horace L., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Molalla
address: 616 S. Molalla Ave.
gers_id: 23cf0b21-3dc0-4bcf-828c-2bd3c1dfa194
status: finished
publishable: true
held_reason: null
lon: -122.58002996
lat: 45.14240158
eave_height_m: 5.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001675.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001675.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001675
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 201m2/24.7m long vs nomination saltbox farmhouse
    (photo modest 2st/1st lean-to); oversize/merges adjacent mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/74001675.py
model_file: models/oregon/clackamas/models-by-gers/23cf0b21-3dc0-4bcf-828c-2bd3c1dfa194.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.58002996
  lat: 45.14240158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 010300000001000000050000009770e82d1ea55ec02fe708cf3a9246407896202320a55ec02f2988cb3b924640256717c220a55ec0d1e40753399246404441dfcc1ea55ec0d1a28856389246409770e82d1ea55ec02fe708cf3a924640
  bbox:
  - -122.5801244
  - 45.1423443
  - -122.579967
  - 45.1424498
  index_anchor_offset_m: 1.33
---

# 74001675 — Dibble, Horace L., House

616 S. Molalla Ave., Molalla, Clackamas County, Oregon.

Status **finished**. GERS `23cf0b21-3dc0-4bcf-828c-2bd3c1dfa194`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001675.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Address 620 museum vs NRHP 616 adjacent numbering labelled assumptive
- Old GERS packet superseded

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 201m2/24.7m long vs nomination saltbox farmhouse (photo modest 2st/1st lean-to); oversize/merges adjacent mass, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001675 — Dibble, Horace L., House (Molalla)**

Verdict: Held — Footprint 201m2/24.7m long vs nomination saltbox farmhouse (photo modest 2st/1st lean-to); oversize/merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/74001675-Text.pdf`, `74001675-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1859 saltbox 2st east front 1st rear lean-to, lapped siding, large brick chimney west slope, box cornice returns; photo saltbox form

Model: bespoke `pipeline/manual/74001675.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 201 m2, GERS `648ca816-54fd-493d-9399-3be51ccbcd97`).
Eave 5.6 m, total 8.2 m, roof `saltbox`, floors/opening rows 2.
Features written in script: chim, porch.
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
Held packet excluded from publishable; needs rematch/split before publishing. Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/74001675.py`; packet `models/oregon/by-gers/648ca816-54fd-493d-9399-3be51ccbcd97/model.gltf` +
`metadata.json` (112508 bytes, sha256 aad41ca6a2de…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/74001675-Text.pdf`), nomination photos viewed (`74001675-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed: long merged footprint vs saltbox farmhouse; azimuth corrected to east front, invented porch narrowed to small front porch in photo. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
