---
nrhp_ref: 09001217
nrhp_refs_all:
- 09001217
name: Hartline School
state: washington
county: Grant
county_slug: grant
city: Hartline
address: 92 Chelan St.
gers_id: 78a4ae85-f02a-45d9-aa5e-7fc010299773
status: finished
publishable: true
held_reason: null
lon: -119.1090289
lat: 47.6861117
eave_height_m: 7.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001217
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: T-plan text-only. Fix: Portico+T leg per
    S7.'
sculpt: sculpt.py
index: models/washington/grant/index.yaml
---

# 09001217 — Hartline School

92 Chelan St., Hartline, Grant County, Washington.

Status **finished** (ship everything, quality noted). GERS `78a4ae85-f02a-45d9-aa5e-7fc010299773`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.1090289, 47.6861117].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: Colonial Revival brick school T-plan, raised basement, central Doric portico, repeated windows symmetry, gym/auditorium rear leg hip roof. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: T-plan text-only
5. Fix loop + re-judge — Portico+T leg per S7

## Gaps / inferred

- Text-only photos
- 264ft arm scaled to footprint centre

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: T-plan text-only. Fix: Portico+T leg per S7.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
