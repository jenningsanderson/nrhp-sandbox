---
nrhp_ref: '76001905'
nrhp_refs_all:
- '76001905'
name: Wilkeson School
state: washington
county: Pierce
county_slug: pierce
city: Wilkeson
address: Off WA 165
gers_id: 54f0d4c5-afb3-49dd-9003-c98947bf234a
status: finished
publishable: true
held_reason: null
lon: -122.0432837
lat: 47.1015071
eave_height_m: 8.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001905.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001905.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001905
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
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: School campus. Fix: Hip/cupola vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 76001905 — Wilkeson School

Off WA 165, Wilkeson, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `54f0d4c5-afb3-49dd-9003-c98947bf234a`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.0432837, 47.1015071].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Wilkeson School stone 2-story hip roof cupola grouped windows entry. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: School campus
5. Fix loop + re-judge — Hip/cupola vs photo

## Gaps / inferred

- Footprint campus fill 0.49

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: School campus. Fix: Hip/cupola vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
