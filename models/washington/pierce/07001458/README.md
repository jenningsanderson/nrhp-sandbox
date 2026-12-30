---
nrhp_ref: 07001458
nrhp_refs_all:
- 07001458
name: Auditorium Dance Hall, The
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1308-1310 Fawcett Ave.
gers_id: ea386a7e-1650-4238-8ce4-7288660fce90
status: finished
publishable: true
held_reason: null
lon: -122.4438511
lat: 47.2522487
eave_height_m: 8.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001458.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001458.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001458
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.1
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Barrel vault. Fix: Stepped parapet centre.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 07001458 — Auditorium Dance Hall, The

1308-1310 Fawcett Ave., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `ea386a7e-1650-4238-8ce4-7288660fce90`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4438511, 47.2522487].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Sullivanesque stucco dance hall, central stepped parapet raked gable, subordinate wings vine motif cast stone, barrel vault bowstring roof behind parapet, blank side/rear. Photo small: arched facade.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Barrel vault
5. Fix loop + re-judge — Stepped parapet centre

## Gaps / inferred

- Barrel vault as gable; footprint merged fill 0.53

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Barrel vault. Fix: Stepped parapet centre.
Final scores: {'massing': 3.0, 'openings': 3.0, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.1). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
