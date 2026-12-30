---
nrhp_ref: '95000226'
nrhp_refs_all:
- '95000226'
name: Building at 712--716 Sixth Avenue
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 712--716 Sixth Ave.
gers_id: 156ea05d-2177-4e12-b705-3f5b8e0e39f2
status: finished
publishable: true
held_reason: null
lon: -122.4472592
lat: 47.2571842
eave_height_m: 4.6
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000226
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.6
  scores:
    massing: 3.5
    openings: 4.0
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Three storefronts. Fix: Three bays verified.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 95000226 — Building at 712--716 Sixth Avenue

712--716 Sixth Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `156ea05d-2177-4e12-b705-3f5b8e0e39f2`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4472592, 47.2571842].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: single-story brick 3 storefronts heavy timber, three bays brick piers pilasters transoms soldier course metal molding arches plaques, exposed basement rear. Photo: storefronts awnings.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Three storefronts
5. Fix loop + re-judge — Three bays verified

## Gaps / inferred

- Plaques/awnings simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Three storefronts. Fix: Three bays verified.
Final scores: {'massing': 3.5, 'openings': 4.0, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.6). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
