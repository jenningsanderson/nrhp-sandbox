---
nrhp_ref: '11000986'
nrhp_refs_all:
- '11000986'
name: Kristoferson Dairy
state: washington
county: Island
county_slug: island
city: Stanwood
address: 393 N. East Camano Dr.
gers_id: d51cce97-cad6-477a-b128-4f74e9f77bf7
status: finished
publishable: true
held_reason: null
lon: -122.4809764
lat: 48.2240647
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000986.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000986.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000986
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.6
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint: 4.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only barn monitor. Fix: Monitor +
    red siding per S7.'
sculpt: sculpt.py
index: models/washington/island/index.yaml
---

# 11000986 — Kristoferson Dairy

393 N. East Camano Dr., Stanwood, Island County, Washington.

Status **finished** (ship everything, quality noted). GERS `d51cce97-cad6-477a-b128-4f74e9f77bf7`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4809764, 48.2240647].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 text-only: dairy barn, red horizontal drop siding, gable roof hay hoods both ends, gable monitor midline paired windows, hay doors gable ends, sliding doors ground, 6-lite hoppers, concrete foundation. Footprint long barn 46.7m.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only barn monitor
5. Fix loop + re-judge — Monitor + red siding per S7

## Gaps / inferred

- Photos not digitized; text-only
- Monitor/hay hood simplified; other dairy buildings excluded

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only barn monitor. Fix: Monitor + red siding per S7.
Final scores: {'massing': 3.5, 'openings': 3.0, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5} (mean 3.6). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
