---
nrhp_ref: '100008426'
nrhp_refs_all:
- '100008426'
name: Haller, Colonel Granville & Henrietta, House
state: washington
county: Island
county_slug: island
city: Coupeville
address: 1 NE Front St.
gers_id: 96f258d9-feb5-4f2b-b493-a9bf66324605
status: finished
publishable: true
held_reason: null
lon: -122.6858007
lat: 48.2206728
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008426
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.7
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: No digitized sources. Fix: None; labelled
    inference.'
sculpt: sculpt.py
index: models/washington/island/index.yaml
---

# 100008426 — Haller, Colonel Granville & Henrietta, House

1 NE Front St., Coupeville, Island County, Washington.

Status **finished** (ship everything, quality noted). GERS `96f258d9-feb5-4f2b-b493-a9bf66324605`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.6858007, 48.2206728].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

NOT DIGITIZED text/photos. Footprint 13.8x6.1m 2-story house form inferred, labelled.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: No digitized sources
5. Fix loop + re-judge — None; labelled inference

## Gaps / inferred

- No sources; inferred
- Queued re-sculpt

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: No digitized sources. Fix: None; labelled inference.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.5} (mean 2.7). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
