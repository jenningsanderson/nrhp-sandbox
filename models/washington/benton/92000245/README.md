---
nrhp_ref: '92000245'
nrhp_refs_all:
- '92000245'
name: Hanford B Reactor
state: washington
county: Benton
county_slug: benton
city: Richland
address: Near jct. of WA 24 and WA 240, Hanford Site
gers_id: 0823f504-f378-4767-ab77-61d2d79e8f57
status: finished
publishable: true
held_reason: null
lon: -119.647369
lat: 46.6303956
eave_height_m: 18.0
total_height_m: 62.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000245
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.1
  scores:
    massing: 3.5
    openings: 2.5
    features: 3.5
    materials: 3.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: Complex footprint.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Industrial complex scale. Fix: Block+stack+work
    area per S7/photo.'
sculpt: sculpt.py
index: models/washington/benton/index.yaml
---

# 92000245 — Hanford B Reactor

Near jct. of WA 24 and WA 240, Hanford Site, Richland, Benton County, Washington.

Status **finished** (ship everything, quality noted). GERS `0823f504-f378-4767-ab77-61d2d79e8f57`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.647369, 46.6303956].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 105-B light-gray building-block industrial reinforced concrete/block/steel, concrete roof, large concrete work area west. Photo 1944: reactor block + tall stack.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Industrial complex scale
5. Fix loop + re-judge — Block+stack+work area per S7/photo

## Gaps / inferred

- Footprint 4236m2 complex; reactor block+stack modelled centred, fit down
- Industrial detail simplified; stack height inferred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Industrial complex scale. Fix: Block+stack+work area per S7/photo.
Final scores: {'massing': 3.5, 'openings': 2.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.1). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
