---
nrhp_ref: '87001164'
nrhp_refs_all:
- '87001164'
name: Longbranch School Gymnasium
state: washington
county: Pierce
county_slug: pierce
city: Lakebay
address: Gig Harbor-Longbranch Rd.
gers_id: 8454aa0f-c7d1-416b-87e7-da7983a2b2a2
status: finished
publishable: true
held_reason: null
lon: -122.7597368
lat: 47.2179108
eave_height_m: 3.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001164
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.7
  scores:
    massing: 4.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 4.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Gym roof. Fix: Steep gable vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 87001164 — Longbranch School Gymnasium

Gig Harbor-Longbranch Rd., Lakebay, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `8454aa0f-c7d1-416b-87e7-da7983a2b2a2`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7597368, 47.2179108].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: gymnasium huge steep gable roof low walls. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Gym roof
5. Fix loop + re-judge — Steep gable vs photo

## Gaps / inferred

- Interior court unseen

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Gym roof. Fix: Steep gable vs photo.
Final scores: {'massing': 4.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 4.5} (mean 3.7). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
