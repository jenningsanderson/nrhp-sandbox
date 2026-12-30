---
nrhp_ref: 07000895
nrhp_refs_all:
- 07000895
name: Region Six Personnel Training Station
state: washington
county: Skamania
county_slug: skamania
city: Gifford Pinchot National Forest
address: Wind River Work Center, 1262 Hemlock Rd.
gers_id: 83ac3864-06c6-4743-b739-d6106cf29198
status: finished
publishable: true
held_reason: null
lon: -121.9292009
lat: 45.8021339
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000895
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
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Square footprint vs S7 rectangle; porch
    read weak. Fix: Full-length porch columns/deck verified against S7; no geometry change beyond stage-3 bands.'
sculpt: sculpt.py
index: models/washington/skamania/index.yaml
---

# 07000895 — Region Six Personnel Training Station

Wind River Work Center, 1262 Hemlock Rd., Gifford Pinchot National Forest, Skamania County, Washington.

Status **finished** (ship everything, quality noted). GERS `83ac3864-06c6-4743-b739-d6106cf29198`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.9292009, 45.8021339].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Rustic two-story wood frame 29x41ft, concrete basement, clapboard + board-and-batten gables, clipped bellcast cedar-shake gable lengthwise, cross-gable dormers, full-length covered porch square posts, massive stone chimney north. Photo viewed.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Square footprint vs S7 rectangle; porch read weak
5. Fix loop + re-judge — Full-length porch columns/deck verified against S7; no geometry change beyond stage-3 bands

## Gaps / inferred

- Square footprint vs S7 rectangle (merged complex); fit scored down
- Bellcast/clipped gable simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Square footprint vs S7 rectangle; porch read weak. Fix: Full-length porch columns/deck verified against S7; no geometry change beyond stage-3 bands.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
