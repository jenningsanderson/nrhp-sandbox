---
nrhp_ref: '84000129'
nrhp_refs_all:
- '84000129'
name: Miller's Mountain House
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 1195 Roberts Mountain Rd.
gers_id: 42681143-01bf-40e1-b999-56e55421f3d0
status: finished
publishable: true
held_reason: null
lon: -123.38191437777778
lat: 43.12058875555555
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000129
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
source_script: pipeline/manual/84000129.py
model_file: models/oregon/douglas/models-by-gers/42681143-01bf-40e1-b999-56e55421f3d0.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.38191437777778
  lat: 43.12058875555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000009638978771d85ec0b0e595eb6d8f4540afc854666fd85ec0396d7cdc6d8f45408b4e965a6fd85ec02bb35252718f4540ccd82b8771d85ec037eb4262718f45408a17b08971d85ec03705e8ad708f4540aed3ed9172d85ec0de019eb4708f45401f300f9972d85ec0eb877da76e8f4540d8f9128571d85ec0b0cbf09f6e8f45409638978771d85ec0b0e595eb6d8f4540
  bbox:
  - -123.3819945
  - 43.1205402
  - -123.3817965
  - 43.1206477
  index_anchor_offset_m: 1.68
---

# 84000129 — Miller's Mountain House

1195 Roberts Mountain Rd., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `42681143-01bf-40e1-b999-56e55421f3d0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000129.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Double-pitch approximated gambrel
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84000129 — Miller's Mountain House (Roseburg)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/84000129-Text.pdf`, `84000129-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: c1860 story-and-half double-plan 36.5x26.5ft faces east, box construction vertical boards + horizontal shiplap, double-pitched roof ridge length structure 30deg lower/60deg upper pitches cedar then asphalt shingles; photos east elevation long porch posts under sweeping roof chimney

Model: bespoke `pipeline/manual/84000129.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 162 m2, GERS `42681143-01bf-40e1-b999-56e55421f3d0`).
Eave 3.4 m, total 6.2 m, roof `gambrel`, floors/opening rows 1,
front azimuth ~90deg. Features written in script: porch, chimney1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Double-pitch approximated gambrel. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/84000129.py`; packet `models/oregon/by-gers/42681143-01bf-40e1-b999-56e55421f3d0/model.gltf` +
`metadata.json` (56935 bytes, sha256 8d195ff6753a…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/84000129-Text.pdf`), nomination photos viewed (`84000129-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: double-pitched roof (30deg lower / 60deg upper, Sec7/photo) was a single gable and porch has seven columns (was five); upper steep roof tier added, porch columns corrected. Regenerated bespoke script (no procedural generator), render3 saved: render3.
