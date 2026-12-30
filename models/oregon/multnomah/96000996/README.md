---
nrhp_ref: '96000996'
nrhp_refs_all:
- '96000996'
name: American Can Company Complex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2127 26th Ave., NW
gers_id: e10910f6-9def-4928-8d0f-e1de3a4a0bf4
status: held
publishable: false
held_reason: Footprint 8814m2 merges whole American Can complex (office/manufacturing/service buildings
  of differing heights) into one mass; modelled on footprint, needs split/rematch
lon: -122.705579
lat: 45.538528
eave_height_m: 12.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000996.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000996.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000996
quality:
  verdict: held
  held_reason: Footprint 8814m2 merges whole American Can complex (office/manufacturing/service buildings
    of differing heights) into one mass; modelled on footprint, needs split/rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merged-complex
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 8814m2 merges whole American Can complex
    (office/manufacturing/service buildings of differing heights) into one mass; modelled on footprint,
    needs split/rematch | Verdict: Held for rematch after independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/96000996.py
model_file: models/oregon/multnomah/models-by-gers/e10910f6-9def-4928-8d0f-e1de3a4a0bf4.gltf
index: models/oregon/multnomah/index.yaml
---

# 96000996 — American Can Company Complex

2127 26th Ave., NW, Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 8814m2 merges whole American Can complex (office/manufacturing/service buildings of differing heights) into one mass; modelled on footprint, needs split/rematch. GERS `e10910f6-9def-4928-8d0f-e1de3a4a0bf4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000996.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-complex

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 8814m2 merges whole American Can complex (office/manufacturing/service buildings of differing heights) into one mass; modelled on footprint, needs split/rematch | Verdict: Held for rematch after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000996 — American Can Company Complex (Portland)**

Verdict: HELD — Footprint 8814m2 merges whole American Can complex (office/manufacturing/service buildings of differing heights) into one mass; modelled on footprint, needs split/rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Industrial complex: reinforced concrete/brick/hollow tile, yellow brick, cream concrete accents, flat tar roofs, 3st office with central projecting entry bay+flagpole, paired 1/1 sash, pilasters; photo looking NW at E+S elevations

Model: bespoke `pipeline/manual/96000996.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 8814 m2, GERS `e10910f6-9def-4928-8d0f-e1de3a4a0bf4`).
Eave 12.0 m, total 12.6 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: window grid too dense for industrial sash pairs; spacing widened, held complex mass unchanged. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/96000996.py`; packet `models/oregon/by-gers/e10910f6-9def-4928-8d0f-e1de3a4a0bf4/model.gltf` +
`metadata.json` (830456 bytes, sha256 02c60408b5c4…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held for rematch after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: held complex read as one flat mass; office entry bay with flagpole, belt courses, massive brick smoke stack and manufacturing water tower added (still held, merged footprint).

Regenerated from bespoke `pipeline/manual/96000996.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
