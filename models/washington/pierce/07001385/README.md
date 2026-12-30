---
nrhp_ref: 07001385
nrhp_refs_all:
- 07001385
name: Lord--Heuston House
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 2902 N. Cedar St.
gers_id: 4e90a193-c804-4543-8384-62671de7b066
status: finished
publishable: true
held_reason: null
lon: -122.4764781
lat: 47.2740347
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001385
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.7
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 4.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: House detail. Fix: Hip/dormer vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 07001385 — Lord--Heuston House

2902 N. Cedar St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `4e90a193-c804-4543-8384-62671de7b066`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4764781, 47.2740347].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo+S7 cached house form.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: House detail
5. Fix loop + re-judge — Hip/dormer vs photo

## Gaps / inferred

- Ornament simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: House detail. Fix: Hip/dormer vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5} (mean 3.7). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
