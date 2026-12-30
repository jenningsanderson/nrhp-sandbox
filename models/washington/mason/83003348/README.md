---
nrhp_ref: '83003348'
nrhp_refs_all:
- '83003348'
name: Shelton Public Library and Town Hall
state: washington
county: Mason
county_slug: mason
city: Shelton
address: 5th St. and Railroad Ave.
gers_id: ff286dee-5ea0-413e-a2d0-ca95be8aae7a
status: finished
publishable: true
held_reason: null
lon: -123.1042943
lat: 47.2129295
eave_height_m: 5.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003348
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
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Portico pediment simplified. Fix: Portico
    columns/entablature verified vs photo.'
sculpt: sculpt.py
index: models/washington/mason/index.yaml
---

# 83003348 — Shelton Public Library and Town Hall

5th St. and Railroad Ave., Shelton, Mason County, Washington.

Status **finished** (ship everything, quality noted). GERS `ff286dee-5ea0-413e-a2d0-ca95be8aae7a`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-123.1042943, 47.2129295].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: 1-story classical block, parapet/cornice, central portico columns, arched windows, raised basement. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Portico pediment simplified
5. Fix loop + re-judge — Portico columns/entablature verified vs photo

## Gaps / inferred

- Pediment as entablature; rear inferred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Portico pediment simplified. Fix: Portico columns/entablature verified vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
