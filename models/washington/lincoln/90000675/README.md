---
nrhp_ref: '90000675'
nrhp_refs_all:
- '90000675'
name: Mary Queen of Heaven Roman Catholic Church
state: washington
county: Lincoln
county_slug: lincoln
city: Sprague
address: N. First and B St.
gers_id: e877aaf6-83aa-4aa8-aa95-a4365dbfe733
status: finished
publishable: true
held_reason: null
lon: -117.9759709
lat: 47.3024711
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000675.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000675.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000675
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Spire/buttresses. Fix: Buttresses + spire
    verified vs photo.'
sculpt: sculpt.py
index: models/washington/lincoln/index.yaml
---

# 90000675 — Mary Queen of Heaven Roman Catholic Church

N. First and B St., Sprague, Lincoln County, Washington.

Status **finished** (ship everything, quality noted). GERS `e877aaf6-83aa-4aa8-aa95-a4365dbfe733`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-117.9759709, 47.3024711].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: masonry Gothic Revival brick, arched fenestration, stout buttresses, engaged steeple wooden spire well above, stone foundation. Photo: brick nave, white spire tower, arched side windows, buttresses.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Spire/buttresses
5. Fix loop + re-judge — Buttresses + spire verified vs photo

## Gaps / inferred

- Footprint includes parsonage/lot; nave centred, fit down
- Cross/rose window simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Spire/buttresses. Fix: Buttresses + spire verified vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
