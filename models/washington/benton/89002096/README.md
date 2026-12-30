---
nrhp_ref: '89002096'
nrhp_refs_all:
- '89002096'
name: Carey, J. W., House
state: washington
county: Benton
county_slug: benton
city: Prosser
address: Byron Rd., W of Prosser
gers_id: 6c956e03-6ac7-42df-9ed8-65854e7409b0
status: finished
publishable: true
held_reason: null
lon: -119.8025258
lat: 46.1956192
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002096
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
  footprint_mismatch: Footprint shape vs cross plan.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Tower/cross plan vs footprint. Fix: Tower+porch+wing
    per S7/photo.'
sculpt: sculpt.py
index: models/washington/benton/index.yaml
---

# 89002096 — Carey, J. W., House

Byron Rd., W of Prosser, Prosser, Benton County, Washington.

Status **finished** (ship everything, quality noted). GERS `6c956e03-6ac7-42df-9ed8-65854e7409b0`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.8025258, 46.1956192].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 2-story Queen Anne cross plan intersecting gables, square tower pyramidal flared roof, clapboard, cedar shingles, tall narrow sash, two chimneys, wrap porch tower base, cutaway bays balconies. Photo: tower house porch.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Tower/cross plan vs footprint
5. Fix loop + re-judge — Tower+porch+wing per S7/photo

## Gaps / inferred

- Footprint narrow 6.5x18m vs cross plan; evidence form centred, fit down
- Spindlework/balconies omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Tower/cross plan vs footprint. Fix: Tower+porch+wing per S7/photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
