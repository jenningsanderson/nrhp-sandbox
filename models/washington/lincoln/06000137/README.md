---
nrhp_ref: '06000137'
nrhp_refs_all:
- '06000137'
name: Almira Hotel
state: washington
county: Lincoln
county_slug: lincoln
city: Almira
address: 3 N. Third Ave.
gers_id: 69c52452-9117-4c8a-ae84-113ea8f92eca
status: finished
publishable: true
held_reason: null
lon: -118.9414274
lat: 47.7112272
eave_height_m: 11.4
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000137
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.1
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 2.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: true
  footprint_mismatch: Merged joined commercial buildings.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Merged footprint. Fix: Hotel block centred,
    storefronts/bands.'
sculpt: sculpt.py
index: models/washington/lincoln/index.yaml
---

# 06000137 — Almira Hotel

3 N. Third Ave., Almira, Lincoln County, Washington.

Status **finished** (ship everything, quality noted). GERS `69c52452-9117-4c8a-ae84-113ea8f92eca`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.9414274, 47.7112272].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 3-story unreinforced brick SRO hotel 1917, flat roof metal parapet wide eaves, symmetrical fenestration, street storefronts, joined 2-story brick north + 1-story west. Photo distant: long 3-story brick block.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Merged footprint
5. Fix loop + re-judge — Hotel block centred, storefronts/bands

## Gaps / inferred

- Footprint merges joined buildings 1889m2; hotel block modelled centred, fit low
- Eave overhang simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Merged footprint. Fix: Hotel block centred, storefronts/bands.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 2.0} (mean 3.1). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
