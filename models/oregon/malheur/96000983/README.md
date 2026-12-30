---
nrhp_ref: '96000983'
nrhp_refs_all:
- '96000983'
name: Vinsonhaler Blacksmith Shop
state: oregon
county: Malheur
county_slug: malheur
city: Nyssa
address: 122 Good Ave.
gers_id: a168165a-ab1e-478c-be43-ecc168981f70
status: held
publishable: false
held_reason: Footprint 449m2 merges 30x50ft shop (139m2)+20x20 garage (37m2) with adjacent mass/yard;
  modelled on footprint, needs rematch
lon: -116.9947959
lat: 43.8760724
eave_height_m: 3.7
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000983.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000983.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000983
quality:
  verdict: held
  held_reason: Footprint 449m2 merges 30x50ft shop (139m2)+20x20 garage (37m2) with adjacent mass/yard;
    modelled on footprint, needs rematch
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint-merged-shop-garage-adjacent
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 449m2 merges 30x50ft shop (139m2)+20x20 garage
    (37m2) with adjacent mass/yard; modelled on footprint, needs rematch | Verdict: HELD after independent
    review.'
sculpt: sculpt.py
source_script: pipeline/manual/96000983.py
model_file: models/oregon/malheur/models-by-gers/a168165a-ab1e-478c-be43-ecc168981f70.gltf
index: models/oregon/malheur/index.yaml
---

# 96000983 — Vinsonhaler Blacksmith Shop

122 Good Ave., Nyssa, Malheur County, Oregon.

Status **held** — held: Footprint 449m2 merges 30x50ft shop (139m2)+20x20 garage (37m2) with adjacent mass/yard; modelled on footprint, needs rematch. GERS `a168165a-ab1e-478c-be43-ecc168981f70`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000983.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-shop-garage-adjacent

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 449m2 merges 30x50ft shop (139m2)+20x20 garage (37m2) with adjacent mass/yard; modelled on footprint, needs rematch | Verdict: HELD after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000983 — Vinsonhaler Blacksmith Shop (Nyssa)**

Verdict: HELD — Footprint 449m2 merges 30x50ft shop (139m2)+20x20 garage (37m2) with adjacent mass/yard; modelled on footprint, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 1st vernacular industrial shop 30x50ft concrete lower/brick upper, stepped wood false front south with signage, large swinging doors, gable comp shingles, 2 brick chimneys; separate 20x20 brick garage; photos south/north/garage

Model: bespoke `pipeline/manual/96000983.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 449 m2, GERS `a168165a-ab1e-478c-be43-ecc168981f70`).
Eave 3.7 m, total 5.8 m, roof `gable_prism`.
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
Footprint mismatch: footprint-merged-shop-garage-adjacent — held, do not publish as sited; needs rematch.

Files: script `pipeline/manual/96000983.py`; packet `models/oregon/by-gers/a168165a-ab1e-478c-be43-ecc168981f70/model.gltf` +
`metadata.json` (77514 bytes, sha256 8ca6011033b2cad3…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 449m2 merges 30x50ft shop (139m2)+20x20 garage (37m2) with adjacent mass/yard; modelled on footprint, needs rematch.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: gable prism overshot the merged shop+garage footprint; rebuilt footprint-following. Stepped false front retained. Still held.

Regenerated from bespoke `pipeline/manual/96000983.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
