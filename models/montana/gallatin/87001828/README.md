---
nrhp_ref: '87001828'
nrhp_refs_all:
- '87001828'
name: Panton House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 801 S. Seventh
gers_id: 366a865f-f021-4336-8e02-650994fa75f9
status: finished
publishable: true
held_reason: null
lon: -111.0469903
lat: 45.6710562
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001828
  review: pipeline/manual-review/87001828-REVIEW.md
quality:
  verdict: legacy-review-publishable
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict publishable recorded in judge_summary; no rubric scores and no JUDGE.md, so sculpting package verdict is UNJUDGED. Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'Rectangle 13.9x11.8 m vs text L-plan: ell/bay/porch read into south/east edges,
    labelled.'
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable (assumptive reassignment flagged).'
sculpt: sculpt.py
source_script: pipeline/manual/87001828.py
model_file: models/montana/gallatin/models-by-gers/366a865f-f021-4336-8e02-650994fa75f9.gltf
index: models/montana/gallatin/index.yaml
---

# 87001828 — Panton House

801 S. Seventh, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `366a865f-f021-4336-8e02-650994fa75f9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001828.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached two-and-one-half story L-shaped plan, open front porch, paneled supports, beveled apron
- two offset front entrances, frame vestibule before north entrance, half-hexagonal two-story bay on southern ell
- brick veneer, cross gable roof black-brown shingles, gable dormers, boxed eaves, central brick chimney
- photo p.1 looking SW: east front, cottage window, porch across facade

## Footprint mismatch

Rectangle 13.9x11.8 m vs text L-plan: ell/bay/porch read into south/east edges, labelled.

## Gaps

- Overture ML height 4.93 m rejected for 2.5 storeys; heights by photo proportion
- Footprint rectangle merges L-plan/porch/bay; bay and porch sculpted proud
- Infilled first-floor ell windows not distinguished

## Judge / review summary

Review verdicts: Verdict: publishable (assumptive reassignment flagged).
