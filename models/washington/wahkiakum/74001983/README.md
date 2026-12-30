---
nrhp_ref: '74001983'
nrhp_refs_all:
- '74001983'
name: Deep River Pioneer Lutheran Church
state: washington
county: Wahkiakum
county_slug: wahkiakum
city: Deep River
address: N of Deep River
gers_id: c5345629-22d6-4f5f-a684-e4d965160b51
status: finished
publishable: true
held_reason: null
lon: -123.6832117
lat: 46.3596048
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001983.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001983.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001983
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Spire/tower proportion vs photo. Fix: Tall
    spire + arched side windows verified.'
sculpt: sculpt.py
index: models/washington/wahkiakum/index.yaml
---

# 74001983 — Deep River Pioneer Lutheran Church

N of Deep River, Deep River, Wahkiakum County, Washington.

Status **finished** (ship everything, quality noted). GERS `c5345629-22d6-4f5f-a684-e4d965160b51`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-123.6832117, 46.3596048].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: three arched windows high each side, double ornate doors front, porch identical original, steeple ornamental cedar shingles. Photo: white gable church, tall dark spire tower front, round window, side arched windows.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Spire/tower proportion vs photo
5. Fix loop + re-judge — Tall spire + arched side windows verified

## Gaps / inferred

- Footprint fill 0.47 irregular; nave modelled centred
- Round window/ornate doors simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Spire/tower proportion vs photo. Fix: Tall spire + arched side windows verified.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
