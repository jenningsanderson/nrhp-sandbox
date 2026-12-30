---
nrhp_ref: 07001387
nrhp_refs_all:
- 07001387
name: Underwood, Edward and Isabelle, Farm--Five Oaks Farm
state: washington
county: Skamania
county_slug: skamania
city: Underwood
address: 851 Orchard Ln.
gers_id: b203f667-2b6d-47e8-8124-480f35bcd3ee
status: finished
publishable: true
held_reason: null
lon: -121.5316441
lat: 45.7447942
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001387.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001387.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001387
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.9
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 1.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: Footprint far smaller than S7 house.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint outbuilding-sized, photo distant.
    Fix: S7 house form kept centred; dormers/chimney per S7.'
sculpt: sculpt.py
index: models/washington/skamania/index.yaml
---

# 07001387 — Underwood, Edward and Isabelle, Farm--Five Oaks Farm

851 Orchard Ln., Underwood, Skamania County, Washington.

Status **finished** (ship everything, quality noted). GERS `b203f667-2b6d-47e8-8124-480f35bcd3ee`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.5316441, 45.7447942].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 1.5-story house, steep side gables, composition shingles, gable/shed dormers, central chimney, wood shingle siding, raised concrete foundation, two south doors. Photo p1 landscape, house distant.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Footprint outbuilding-sized, photo distant
5. Fix loop + re-judge — S7 house form kept centred; dormers/chimney per S7

## Gaps / inferred

- Footprint 4x5.9m outbuilding-sized vs S7 house; evidence form centred, fit low
- Fenestration inferred from S7

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Footprint outbuilding-sized, photo distant. Fix: S7 house form kept centred; dormers/chimney per S7.
Final scores: {'massing': 3.5, 'openings': 3.0, 'features': 3.0, 'materials': 3.5, 'footprint': 1.5} (mean 2.9). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
