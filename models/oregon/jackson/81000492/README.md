---
nrhp_ref: '81000492'
nrhp_refs_all:
- '81000492'
name: Bybee, Frank E., House
state: oregon
county: Jackson
county_slug: jackson
city: Jacksonville
address: 4491 Jacksonville Hwy.
gers_id: f93f123b-4982-462e-913b-16dbaa83aa6b
status: finished
publishable: true
held_reason: null
lon: -122.94341581701325
lat: 42.324935401997244
eave_height_m: 4.8
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000492.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000492.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000492
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED
    from publishable by reviewer) independentReviewNote: same-agent critical judge second/third pass (depth
    2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/81000492.py
model_file: models/oregon/jackson/models-by-gers/f93f123b-4982-462e-913b-16dbaa83aa6b.gltf
index: models/oregon/jackson/index.yaml
---

# 81000492 — Bybee, Frank E., House

4491 Jacksonville Hwy., Jacksonville, Jackson County, Oregon.

Status **finished**. GERS `f93f123b-4982-462e-913b-16dbaa83aa6b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000492.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Polygon oversize vs T+tower ~116m2, assumptive

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED from publishable by reviewer) independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000492 — Bybee, Frank E., House (Jacksonville)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/81000492-Text.pdf`, `81000492-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: c1900 Rural Gothic T-plan 1.5st arm16x36+stem12x24ft, steep gables, twin gable dormers NE, hip porch turned posts, white clapboard, attached 18x18ft ~45ft battered water tower hip roof; photo house+dormers tower behind

Model: bespoke `pipeline/manual/81000492.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 229 m2, GERS `f93f123b-4982-462e-913b-16dbaa83aa6b`).
Eave 4.4 m, total 7.6 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, dormers, chim, watertower.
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

Files: script `pipeline/manual/81000492.py`; packet `models/oregon/by-gers/f93f123b-4982-462e-913b-16dbaa83aa6b/model.gltf` +
`metadata.json` (145141 bytes, sha256 44b7b78c22e5…).

### Independent review (separate agent, did not sculpt)
Verdict: held (DEMOTED from publishable by reviewer)
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000492-Text.pdf`), nomination photos viewed (`81000492-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: DEMOTED publishable->held: footprint 229m2 vs T-plan arm 16x36ft + stem 12x24ft + porch (~86m2) plus 18x18ft water tower (~30m2); merges adjacent mass, needs rematch; azimuth corrected to NE front so twin dormers/porch/tower read. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
