---
nrhp_ref: '75001850'
nrhp_refs_all:
- '75001850'
name: Grant County Courthouse
state: washington
county: Grant
county_slug: grant
city: Ephrata
address: C St., NW
gers_id: 9577d1c9-175b-4ef0-8149-a68b1a67227d
status: finished
publishable: true
held_reason: null
lon: -119.5534559
lat: 47.3219108
eave_height_m: 11.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001850.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001850.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001850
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Portico/annex merge. Fix: Columns+entablature
    verified.'
sculpt: sculpt.py
index: models/washington/grant/index.yaml
---

# 75001850 — Grant County Courthouse

C St., NW, Ephrata, Grant County, Washington.

Status **finished** (ship everything, quality noted). GERS `9577d1c9-175b-4ef0-8149-a68b1a67227d`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.5534559, 47.3219108].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 1917 2-story flat brick/terra cotta daylight basement neoclassical symmetrical, pedimented portico 4 Corinthian columns full stairs, pilaster bays entablature parapet. Photo: courthouse portico + annex.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Portico/annex merge
5. Fix loop + re-judge — Columns+entablature verified

## Gaps / inferred

- Footprint merges annex; historic block centred
- Pediment simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Portico/annex merge. Fix: Columns+entablature verified.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
