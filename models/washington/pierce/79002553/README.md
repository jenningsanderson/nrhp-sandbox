---
nrhp_ref: '79002553'
nrhp_refs_all:
- '79002553'
name: Bowes Building
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 100 S. 9th St
gers_id: d1a37006-8abd-44ca-96cb-ab580c4039ae
status: finished
publishable: true
held_reason: null
lon: -122.4379995
lat: 47.2554191
eave_height_m: 12.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002553.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002553.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002553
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
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament. Fix: Bays/bands/storefront vs
    photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 79002553 — Bowes Building

100 S. 9th St, Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `d1a37006-8abd-44ca-96cb-ab580c4039ae`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4379995, 47.2554191].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7/photo: 3-story classical commercial pilasters window bays volutes capitals concrete third story, storefronts. Photo: ornate light facade corner.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Ornament
5. Fix loop + re-judge — Bays/bands/storefront vs photo

## Gaps / inferred

- Ornament simplified; footprint fill 0.56

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Ornament. Fix: Bays/bands/storefront vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
