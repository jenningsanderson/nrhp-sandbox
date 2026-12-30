---
nrhp_ref: '87000329'
nrhp_refs_all:
- '87000329'
name: Avery House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 403 Church St.
gers_id: 01face28-dca6-496e-b3e4-c3179b336640
status: finished
publishable: true
held_reason: null
lon: -123.0790612
lat: 45.22147176
eave_height_m: 5.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000329
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000329.py
model_file: models/oregon/yamhill/models-by-gers/01face28-dca6-496e-b3e4-c3179b336640.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.0790612
  lat: 45.22147176
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000005000000e03ce64d0fc55ec0d96cf651579c4640e1421ec10dc55ec0859675ff589c46400ad39c610fc55ec054d856fd5b9c4640bcea01f310c55ec07e2f2a4e5a9c4640e03ce64d0fc55ec0d96cf651579c4640
  bbox:
  - -123.0791595
  - 45.2214148
  - -123.0789645
  - 45.2215573
  index_anchor_offset_m: 1.58
---

# 87000329 — Avery House

403 Church St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `01face28-dca6-496e-b3e4-c3179b336640`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000329.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Survey text brief
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000329 — Avery House (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/87000329-Text.pdf`, `87000329-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination survey: square plan 1.5st front facade 3 bays first/2 second, shiplap cornerboards steep gable boxed eaves full returns, 1-over-1 sash lambs tongues decorative surrounds, front porch attached hip roof four turned posts wood railing; photo front gable full porch

Model: bespoke `pipeline/manual/87000329.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 120 m2, GERS `01face28-dca6-496e-b3e4-c3179b336640`).
Eave 5.0 m, total 8.0 m, roof `gable_perp`, floors/opening rows 2,
front azimuth ~180deg. Features written in script: porch, chimney1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Survey text brief. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/87000329.py`; packet `models/oregon/by-gers/01face28-dca6-496e-b3e4-c3179b336640/model.gltf` +
`metadata.json` (81076 bytes, sha256 e416c1f79a06…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000329-Text.pdf`), nomination photos viewed (`87000329-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: front facade is 3 bays first story / 2 second with full hip-roof porch on four turned posts (Sec7 survey/photo); porch railing and centre door emphasis added, render azimuth corrected to front gable. Regenerated bespoke script (no procedural generator), render3 saved: render3.
