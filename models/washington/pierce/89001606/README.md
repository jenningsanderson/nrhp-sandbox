---
nrhp_ref: '89001606'
nrhp_refs_all:
- '89001606'
name: Holy Trinity Orthodox Church
state: washington
county: Pierce
county_slug: pierce
city: Wilkeson
address: 433 Long St.
gers_id: ac2529fe-dbc5-493c-be24-26cccb29779d
status: finished
publishable: true
held_reason: null
lon: -122.0464093
lat: 47.1084382
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001606.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001606.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001606
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.6
  scores:
    massing: 3.5
    openings: 3.5
    features: 4.0
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Onion dome. Fix: Belfry/lancets vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 89001606 — Holy Trinity Orthodox Church

433 Long St., Wilkeson, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `ac2529fe-dbc5-493c-be24-26cccb29779d`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.0464093, 47.1084382].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: frame Gothic church 19x46ft weatherboard wood shingles steep gable lancet windows, pedimented portico, octagonal belfry onion dome Slavic cross. Photo matches.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Onion dome
5. Fix loop + re-judge — Belfry/lancets vs photo

## Gaps / inferred

- Onion dome as cone; cross omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Onion dome. Fix: Belfry/lancets vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 4.0, 'materials': 3.5, 'footprint': 3.5} (mean 3.6). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
