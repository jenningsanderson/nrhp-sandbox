---
nrhp_ref: '98001186'
nrhp_refs_all:
- '98001186'
name: Utsalady Ladies Aid Building
state: washington
county: Island
county_slug: island
city: Camano Island
address: 79 Utsalady Rd.
gers_id: 7e345305-bbb9-4f47-b625-81c95a2ed3dd
status: finished
publishable: true
held_reason: null
lon: -122.4783299
lat: 48.2518896
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001186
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
  footprint_mismatch: Footprint 272m2 vs S7 plan 117m2.
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint vs S7 plan. Fix: S7 plan + central
    porch verified vs photo.'
sculpt: sculpt.py
index: models/washington/island/index.yaml
---

# 98001186 — Utsalady Ladies Aid Building

79 Utsalady Rd., Camano Island, Island County, Washington.

Status **finished** (ship everything, quality noted). GERS `7e345305-bbb9-4f47-b625-81c95a2ed3dd`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4783299, 48.2518896].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 1-story clipped-gable hall 42x30ft, central open porch NW, drop siding board-batten skirting, double doors flanked paired 6-over-1, gabled porch, brick chimney, raised concrete foundation. Photo: hall, central gable porch, paired windows.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Footprint vs S7 plan
5. Fix loop + re-judge — S7 plan + central porch verified vs photo

## Gaps / inferred

- Clipped gable as gable; footprint larger irregular, S7 plan used

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Footprint vs S7 plan. Fix: S7 plan + central porch verified vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
