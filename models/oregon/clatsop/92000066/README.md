---
nrhp_ref: '92000066'
nrhp_refs_all:
- '92000066'
name: West, Oswald, Coastal Retreat
state: oregon
county: Clatsop
county_slug: clatsop
city: Cannon Beach
address: 1981 Pacific Ave.
gers_id: 13b82d5f-7800-4bdd-99c8-d05db1654717
status: held
publishable: false
held_reason: Footprint 265m2/17x17m oversize vs 40x48ft log house (178m2); includes porch/spring-house
  or reconstructed mass, needs rematch
lon: -123.962768
lat: 45.8817015
eave_height_m: 3.5
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000066
quality:
  verdict: held
  held_reason: Footprint 265m2/17x17m oversize vs 40x48ft log house (178m2); includes porch/spring-house
    or reconstructed mass, needs rematch
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint-oversize-log-house
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 265m2/17x17m oversize vs 40x48ft log house
    (178m2); includes porch/spring-house or reconstructed mass, needs rematch | Verdict: HELD after independent
    review.'
sculpt: sculpt.py
source_script: pipeline/manual/92000066.py
model_file: models/oregon/clatsop/models-by-gers/13b82d5f-7800-4bdd-99c8-d05db1654717.gltf
index: models/oregon/clatsop/index.yaml
---

# 92000066 — West, Oswald, Coastal Retreat

1981 Pacific Ave., Cannon Beach, Clatsop County, Oregon.

Status **held** — held: Footprint 265m2/17x17m oversize vs 40x48ft log house (178m2); includes porch/spring-house or reconstructed mass, needs rematch. GERS `13b82d5f-7800-4bdd-99c8-d05db1654717`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000066.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-log-house

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 265m2/17x17m oversize vs 40x48ft log house (178m2); includes porch/spring-house or reconstructed mass, needs rematch | Verdict: HELD after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000066 — West, Oswald, Coastal Retreat (Cannon Beach)**

Verdict: HELD — Footprint 265m2/17x17m oversize vs 40x48ft log house (178m2); includes porch/spring-house or reconstructed mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 1st+upper-in-roof Adirondack log house 40x48ft, ocean facade inset broad covered porch, pitched split-cedar shingle roof 6/12, wide shed dormers, exposed logs, stone fireplace/chimney, red windows/doors; photos site + SW log house 1913; arson 1991/reconstruction noted

Model: bespoke `pipeline/manual/92000066.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 265 m2, GERS `13b82d5f-7800-4bdd-99c8-d05db1654717`).
Eave 3.5 m, total 6.9 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.
Footprint mismatch: footprint-oversize-log-house — held, do not publish as sited; needs rematch.

Files: script `pipeline/manual/92000066.py`; packet `models/oregon/by-gers/13b82d5f-7800-4bdd-99c8-d05db1654717/model.gltf` +
`metadata.json` (63818 bytes, sha256 d81b016d2ba6aaa3…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 265m2/17x17m oversize vs 40x48ft log house (178m2); includes porch/spring-house or reconstructed mass, needs rematch.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: pitched cedar-shingle roof prism overshot the oversize footprint; rebuilt footprint-following. Still held for rematch.

Regenerated from bespoke `pipeline/manual/92000066.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
