---
nrhp_ref: '86002840'
nrhp_refs_all:
- '86002840'
name: Starr, Edwin and Anna, House
state: oregon
county: Benton
county_slug: benton
city: Monroe
address: 26845 McFarland Rd.
gers_id: 9808a9c3-8656-4275-a6fc-51acb3607a18
status: held
publishable: false
held_reason: Footprint 215m2/12x20m oversize vs 49ft T-plan house (~110m2); merges extra mass, modelled
  on footprint, needs rematch
lon: -123.3208498
lat: 44.3686987
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002840.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002840.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002840
quality:
  verdict: held
  held_reason: Footprint 215m2/12x20m oversize vs 49ft T-plan house (~110m2); merges extra mass, modelled
    on footprint, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 215m2/12x20m oversize vs 49ft T-plan house
    (~110m2); merges extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch after
    independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/86002840.py
model_file: models/oregon/benton/models-by-gers/9808a9c3-8656-4275-a6fc-51acb3607a18.gltf
index: models/oregon/benton/index.yaml
---

# 86002840 — Starr, Edwin and Anna, House

26845 McFarland Rd., Monroe, Benton County, Oregon.

Status **held** — held: Footprint 215m2/12x20m oversize vs 49ft T-plan house (~110m2); merges extra mass, modelled on footprint, needs rematch. GERS `9808a9c3-8656-4275-a6fc-51acb3607a18`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002840.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 215m2/12x20m oversize vs 49ft T-plan house (~110m2); merges extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002840 — Starr, Edwin and Anna, House (Monroe)**

Verdict: HELD — Footprint 215m2/12x20m oversize vs 49ft T-plan house (~110m2); merges extra mass, modelled on footprint, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st vernacular Gothic T-plan 49ft, steep gable, Italianate bay window, plank/box construction brick pier foundation; photo north elevation distant

Model: bespoke `pipeline/manual/86002840.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 215 m2, GERS `9808a9c3-8656-4275-a6fc-51acb3607a18`).
Eave 4.4 m, total 7.0 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: roof slope over full 20m depth confirmed footprint oversize vs 49ft house; held flag set, ridge lowered. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/86002840.py`; packet `models/oregon/by-gers/9808a9c3-8656-4275-a6fc-51acb3607a18/model.gltf` +
`metadata.json` (57762 bytes, sha256 8d3296bd4ff1…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held for rematch after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: held T-plan steep Gothic gable, north Italianate bay and twin gable-peak chimneys missing; bay and peak chimneys added (still held, oversize footprint).

Regenerated from bespoke `pipeline/manual/86002840.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
