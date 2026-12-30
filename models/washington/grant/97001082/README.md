---
nrhp_ref: '97001082'
nrhp_refs_all:
- '97001082'
name: Bell Hotel
state: washington
county: Grant
county_slug: grant
city: Ephrata
address: 210 W. Division St.
gers_id: 1822c129-d5bb-4401-b189-e3ddfdb4a7bf
status: finished
publishable: true
held_reason: null
lon: -119.5521776
lat: 47.3205667
eave_height_m: 10.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001082
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.2
  scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: U-plan courtyard. Fix: Hip wings+additions
    vs photo.'
sculpt: sculpt.py
index: models/washington/grant/index.yaml
---

# 97001082 — Bell Hotel

210 W. Division St., Ephrata, Grant County, Washington.

Status **finished** (ship everything, quality noted). GERS `1822c129-d5bb-4401-b189-e3ddfdb4a7bf`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.5521776, 47.3205667].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 3-story U-plan brick hotel low hip shingle roof, wings courtyard arcade entry, 1947 1-story stucco commercial additions parapet. Photo: two hip wings additions street.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: U-plan courtyard
5. Fix loop + re-judge — Hip wings+additions vs photo

## Gaps / inferred

- U courtyard simplified solid; footprint fill 0.51

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: U-plan courtyard. Fix: Hip wings+additions vs photo.
Final scores: {'massing': 3.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.0} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
