---
nrhp_ref: '87001336'
nrhp_refs_all:
- '87001336'
name: Paradise Inn
state: washington
county: Pierce
county_slug: pierce
city: Mount Rainier National Park
address: Paradise
gers_id: 3c6111c2-2520-414b-a81c-c532cb7d770d
status: finished
publishable: true
held_reason: null
lon: -121.7337999
lat: 46.7867898
eave_height_m: 6.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001336
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.2
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 2.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Buttresses/complex. Fix: Dormers vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 87001336 — Paradise Inn

Paradise, Mount Rainier National Park, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `3c6111c2-2520-414b-a81c-c532cb7d770d`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.7337999, 46.7867898].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Paradise Inn long rustic lodge steep roof dormers log buttresses. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Buttresses/complex
5. Fix loop + re-judge — Dormers vs photo

## Gaps / inferred

- Buttresses omitted; footprint complex fill 0.41

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Buttresses/complex. Fix: Dormers vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.0} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
