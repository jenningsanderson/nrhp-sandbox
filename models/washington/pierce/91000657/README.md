---
nrhp_ref: '91000657'
nrhp_refs_all:
- '91000657'
name: US Post Office--Tacoma Downtown Station--Federal Building
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1102 S. A St.
gers_id: 1c7369d9-1951-4944-a0b3-6ef04eea1dff
status: finished
publishable: true
held_reason: null
lon: -122.4375333
lat: 47.2530145
eave_height_m: 15.6
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000657.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000657.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000657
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
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Federal complex. Fix: Arches/bands vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 91000657 — US Post Office--Tacoma Downtown Station--Federal Building

1102 S. A St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `1c7369d9-1951-4944-a0b3-6ef04eea1dff`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4375333, 47.2530145].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: Federal Building rusticated stone 3 stories arched ground floor cornice balustrade. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Federal complex
5. Fix loop + re-judge — Arches/bands vs photo

## Gaps / inferred

- Footprint complex

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Federal complex. Fix: Arches/bands vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
