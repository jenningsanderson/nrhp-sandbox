---
nrhp_ref: '86000895'
nrhp_refs_all:
- '86000895'
name: Cloverland Garage
state: washington
county: Asotin
county_slug: asotin
city: Cloverland
address: CR 01050
gers_id: 4177df6f-4d8e-4681-b88a-fa8f4215f168
status: finished
publishable: true
held_reason: null
lon: -117.2509015
lat: 46.2520125
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000895
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.7
  scores:
    massing: 3.5
    openings: 3.5
    features: 4.0
    materials: 3.5
    footprint: 4.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: False front/lean-to junction. Fix: False-front
    slab + lean-to verified vs photo.'
sculpt: sculpt.py
index: models/washington/asotin/index.yaml
---

# 86000895 — Cloverland Garage

CR 01050, Cloverland, Asotin County, Washington.

Status **finished** (ship everything, quality noted). GERS `4177df6f-4d8e-4681-b88a-fa8f4215f168`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-117.2509015, 46.2520125].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: two-story frame 24x40ft drop siding, false front east above gable, lean-to south 14x50ft, two brick chimneys, double-hung upper, storefront/garage conversion. Photo viewed.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: False front/lean-to junction
5. Fix loop + re-judge — False-front slab + lean-to verified vs photo

## Gaps / inferred

- Garage door read as storefront bay; rear stair omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: False front/lean-to junction. Fix: False-front slab + lean-to verified vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 4.0, 'materials': 3.5, 'footprint': 4.0} (mean 3.7). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
