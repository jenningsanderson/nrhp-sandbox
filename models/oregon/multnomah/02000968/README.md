---
nrhp_ref: 02000968
nrhp_refs_all:
- 02000968
name: Irvington Bowman Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1825 and 1835 NE 16th Ave.
gers_id: be9a03a9-0d02-4c7d-b4a5-c8c28a6abbd3
status: finished
publishable: true
held_reason: null
lon: -122.64965387777778
lat: 45.53626951111111
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000968.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000968.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000968
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02000968.py
model_file: models/oregon/multnomah/models-by-gers/be9a03a9-0d02-4c7d-b4a5-c8c28a6abbd3.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64965387777778
  lat: 45.53626951111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000097c62fbc92a95ec05cee8277a8c4464090ccd9f195a95ec09eaffe74a8c44640d18d55ef95a95ec0616ef7729fc44640e5a892b792a95ec020ad7b759fc4464044c8d4b892a95ec017de9b95a3c4464060efb4eb94a95ec0ee5eee93a3c446402b4f20ec94a95ec0ed725b6ca4c4464038a7edba92a95ec017f2086ea4c4464097c62fbc92a95ec05cee8277a8c44640
  bbox:
  - -122.6497769
  - 45.536116
  - -122.6495799
  - 45.5363912
  index_anchor_offset_m: 7.32
---

# 02000968 — Irvington Bowman Apartments

1825 and 1835 NE 16th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `be9a03a9-0d02-4c7d-b4a5-c8c28a6abbd3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000968.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000968 — Irvington Bowman Apartments (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st+raised basement Arts&Crafts U-plan courtyard apartments, clinker brick 1st floor white stucco 2nd, composition shingle roof, 2nd-story porches flower boxes; photo east front/north side

Model: bespoke `pipeline/manual/02000968.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 438 m2, GERS `be9a03a9-0d02-4c7d-b4a5-c8c28a6abbd3`).
Eave 7.0 m, total 10.2 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: U-courtyard correct but roof read flat and clinker/stucco band washed; ridge raised, wall darkened to clinker tone. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/02000968.py`; packet `models/oregon/by-gers/be9a03a9-0d02-4c7d-b4a5-c8c28a6abbd3/model.gltf` +
`metadata.json` (177306 bytes, sha256 c5c9a127d9bd…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: gable fan roof crossed the U courtyard and brick/stucco stories were one colour; red hip roof, clinker-brick lower and white-stucco upper bands, half-timber and second-storey porches added.

Regenerated from bespoke `pipeline/manual/02000968.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
