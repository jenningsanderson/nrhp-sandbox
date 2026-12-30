---
nrhp_ref: '92001288'
nrhp_refs_all:
- '92001288'
name: Harrington Bank Block and Opera House
state: washington
county: Lincoln
county_slug: lincoln
city: Harrington
address: Jct. of Third and Willis Sts., NW corner
gers_id: afc5a19c-3ccc-4c4f-8f02-324cbea0b045
status: finished
publishable: true
held_reason: null
lon: -118.2549517
lat: 47.4800581
eave_height_m: 8.6
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001288
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.7
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 4.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Dormers/pediments. Fix: Three dormers +
    cornice verified vs photo.'
sculpt: sculpt.py
index: models/washington/lincoln/index.yaml
---

# 92001288 — Harrington Bank Block and Opera House

Jct. of Third and Willis Sts., NW corner, Harrington, Lincoln County, Washington.

Status **finished** (ship everything, quality noted). GERS `afc5a19c-3ccc-4c4f-8f02-324cbea0b045`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.2549517, 47.4800581].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 2-story brick bank/opera, 50x40ft, steep hip over auditorium, pediments stone lintels arched entry, cornice dentil frieze, stringcourse, storefronts transoms, three hipped dormers south slope. Photo: brick block steep roof dormers storefronts.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Dormers/pediments
5. Fix loop + re-judge — Three dormers + cornice verified vs photo

## Gaps / inferred

- Pediments/lettering simplified; two-unit roofline unified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Dormers/pediments. Fix: Three dormers + cornice verified vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5} (mean 3.7). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
