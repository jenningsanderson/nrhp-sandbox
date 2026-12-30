---
nrhp_ref: '95000262'
nrhp_refs_all:
- '95000262'
name: Grande Ronde River Bridge
state: washington
county: Asotin
county_slug: asotin
city: Asotin
address: WA 129 over the Grande Ronde R.
gers_id: b4582b0f-b104-4195-88a1-740a3fd6d041
status: finished
publishable: true
held_reason: null
lon: -117.2539988
lat: 46.0413712
eave_height_m: 1.0
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000262
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.2
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint: 2.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: Diagonal river polygon; deck along azimuth.
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Deck/piers proportion. Fix: Parapets+girder
    line added stage 2/3, verified.'
sculpt: sculpt.py
index: models/washington/asotin/index.yaml
---

# 95000262 — Grande Ronde River Bridge

WA 129 over the Grande Ronde R., Asotin, Asotin County, Washington.

Status **finished** (ship everything, quality noted). GERS `b4582b0f-b104-4195-88a1-740a3fd6d041`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-117.2539988, 46.0413712].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: riveted steel girder bridge, steel+reinforced concrete. Photo: flat deck, two concrete piers, low parapets.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Deck/piers proportion
5. Fix loop + re-judge — Parapets+girder line added stage 2/3, verified

## Gaps / inferred

- Structure not building; approaches/terrain omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Deck/piers proportion. Fix: Parapets+girder line added stage 2/3, verified.
Final scores: {'massing': 3.5, 'openings': 3.0, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
