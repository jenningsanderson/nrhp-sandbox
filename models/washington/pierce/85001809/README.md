---
nrhp_ref: '85001809'
nrhp_refs_all:
- '85001809'
name: Sunset Telephone & Telegraph Building
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1101 Fawcett Ave.
gers_id: ad51ac0e-0954-467b-a13c-24c0a1832368
status: finished
publishable: true
held_reason: null
lon: -122.4425323
lat: 47.2527514
eave_height_m: 9.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001809.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001809.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001809
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Telephone detail. Fix: Hip/arches vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 85001809 — Sunset Telephone & Telegraph Building

1101 Fawcett Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `ad51ac0e-0954-467b-a13c-24c0a1832368`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4425323, 47.2527514].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Sunset Telephone 3-story brick hip roof arched ground floor. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Telephone detail
5. Fix loop + re-judge — Hip/arches vs photo

## Gaps / inferred

- Detail simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Telephone detail. Fix: Hip/arches vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
