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

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001828 — Panton House, 801 S. Seventh, Bozeman**

Verdict: publishable (assumptive reassignment flagged).
Match: NRHP point ~1 km E of 801 S 7th Ave. Queue candidates rejected by
contained addresses (131/129/133 E Alderson, 114 E College). Latest Overture
2026-12-16.0: reassigned 366a865f-f021-4336-8e02-650994fa75f9, first house S
of College on W side of S 7th Ave, 803 S 7th address point inside footprint
(801 absent), 161.0 m2, front east.
Evidence: nomination text read, Photos p.1 viewed (looking SW).
Iterations: render1 bay windows floating, apron tall -> render2 flush bay,
seated dormers -> judge render3 south panels deconflicted from bay.
Judge scores: 3.5/3.5/4/4/3. Footprint rectangle merges L-plan/porch/bay.
Gaps: ML height 4.93 rejected for 2.5 storeys. Script pipeline/manual/87001828.py.

Independent judge 2026-12-28 (agent 5321ac91-61c8-4fac-8664-dc46443df197, did not sculpt; re-read nomination text + viewed cached photos vs render): scores 3.5/3/3.5/4/3. Largest: half-hex bay point-south, bay windows floating dark slits -> prism phase=0 flat south face, windows flush S/SW/SE both floors, re-render3. Remaining: rectangle footprint merges L-plan/porch/bay, dormers weak in render, 803-not-801 address convergence assumptive. Footprint 3.0 >=2.5, not held. Index bytes/sha256/triangles/reviewer/judgeScores updated. No site/other counties/push.
