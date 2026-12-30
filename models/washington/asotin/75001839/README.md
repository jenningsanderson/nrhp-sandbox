---
nrhp_ref: '75001839'
nrhp_refs_all:
- '75001839'
name: Van Arsdol, C. C., House
state: washington
county: Asotin
county_slug: asotin
city: Clarkston
address: 15th and Chestnut Sts.
gers_id: 0ba6d062-ab9c-4582-821d-b01f75658674
status: finished
publishable: true
held_reason: null
lon: -117.0687277
lat: 46.4105898
eave_height_m: 4.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001839.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001839.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001839
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 4.0
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Wing/cottage junction simplified. Fix:
    East wing+dormer+porch verified vs S7/photo.'
sculpt: sculpt.py
index: models/washington/asotin/index.yaml
---

# 75001839 — Van Arsdol, C. C., House

15th and Chestnut Sts., Clarkston, Asotin County, Washington.

Status **finished** (ship everything, quality noted). GERS `0ba6d062-ab9c-4582-821d-b01f75658674`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-117.0687277, 46.4105898].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: cottage+1.5-story house assembly, medium gable, gable porch front, bay west, clapboard, fancy shingle gables, corbelled chimney, east wing right-angle gable+dormer. Photo viewed.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Wing/cottage junction simplified
5. Fix loop + re-judge — East wing+dormer+porch verified vs S7/photo

## Gaps / inferred

- Junctions simplified; shinglework/bay omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Wing/cottage junction simplified. Fix: East wing+dormer+porch verified vs S7/photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 4.0} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
