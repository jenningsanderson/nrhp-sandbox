---
nrhp_ref: '100004099'
nrhp_refs_all:
- '100004099'
name: Columbia Basin Project Irrigation Division Headquarters Office
state: washington
county: Grant
county_slug: grant
city: Ephrata
address: 32 C St. NW
gers_id: b1e52263-e0e7-4aad-9cb0-0116d3b70ac7
status: finished
publishable: true
held_reason: null
lon: -119.5523719
lat: 47.3213097
eave_height_m: 11.4
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004099
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.2
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only stripped classical. Fix: Bands/parapet
    per S7.'
sculpt: sculpt.py
index: models/washington/grant/index.yaml
---

# 100004099 — Columbia Basin Project Irrigation Division Headquarters Office

32 C St. NW, Ephrata, Grant County, Washington.

Status **finished** (ship everything, quality noted). GERS `b1e52263-e0e7-4aad-9cb0-0116d3b70ac7`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.5523719, 47.3213097].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 text-only: Modern Stripped Classical brick/concrete, raised concrete foundation, racked brick veneer horizontal bands Flemish/common, projecting header wraps. Photos not digitized.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only stripped classical
5. Fix loop + re-judge — Bands/parapet per S7

## Gaps / inferred

- Text-only
- Footprint complex fill 0.46; block centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only stripped classical. Fix: Bands/parapet per S7.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 2.5} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
