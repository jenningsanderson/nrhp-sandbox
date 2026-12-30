---
nrhp_ref: '74001684'
nrhp_refs_all:
- '74001684'
name: Floed, Creed, House
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 544 SE Douglas St.
gers_id: f5631cca-baf4-4169-b5cf-2164e67e2fd3
status: finished
publishable: true
held_reason: null
lon: -123.34566953999999
lat: 43.2120497
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001684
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
source_script: pipeline/manual/74001684.py
model_file: models/oregon/douglas/models-by-gers/f5631cca-baf4-4169-b5cf-2164e67e2fd3.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.34566953999999
  lat: 43.2120497
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005b0a48fb1fd65ec087760426269b454037e911fe20d65ec012c2a38d239b454091f52fa41ed65ec0dde22bcb219b4540fdf3d9a61dd65ec00bff3394249b45405b0a48fb1fd65ec087760426269b4540
  bbox:
  - -123.3457637
  - 43.2119688
  - -123.3455598
  - 43.2121017
  index_anchor_offset_m: 1.45
---

# 74001684 — Floed, Creed, House

544 SE Douglas St., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `f5631cca-baf4-4169-b5cf-2164e67e2fd3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001684.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001684 — Floed, Creed, House (Roseburg)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/74001684-Text.pdf`, `74001684-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1853-54 2st central hall, 2-storey south piazza Classic Revival carpenter detail, medium gable slope continues flatter over piazza, 6/6 sash, rear 1st wing; photo piazza

Model: bespoke `pipeline/manual/74001684.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 134 m2, GERS `f5631cca-baf4-4169-b5cf-2164e67e2fd3`).
Eave 6.2 m, total 8.6 m, roof `gable`, floors/opening rows 2.
Features written in script: piazza.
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

Files: script `pipeline/manual/74001684.py`; packet `models/oregon/by-gers/f5631cca-baf4-4169-b5cf-2164e67e2fd3/model.gltf` +
`metadata.json` (87201 bytes, sha256 b2e8091f838f…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/74001684-Text.pdf`), nomination photos viewed (`74001684-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: two-storey piazza read as flat decks on side elevation; azimuth corrected to south-east front so piazza posts/decks and gable slope over piazza read. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
