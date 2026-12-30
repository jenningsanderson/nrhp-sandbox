---
nrhp_ref: '74001951'
nrhp_refs_all:
- '74001951'
name: Garfield County Courthouse
state: washington
county: Garfield
county_slug: garfield
city: Pomeroy
address: 8th and Main Sts.
gers_id: f14c5186-0e61-45ed-a938-9c22624d662e
status: finished
publishable: true
held_reason: null
lon: -117.6020477
lat: 46.4749559
eave_height_m: 8.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001951.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001951.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001951
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.2
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 2.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint polygon incompatible with S7/photo plan.
  gaps_count: 3
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Corner turret missing/misplaced and hip
    ridge too low vs photo. Fix: Turret+spire at front corner, ridge raised to 12.4m, tower narrowed.'
sculpt: sculpt.py
index: models/washington/garfield/index.yaml
---

# 74001951 — Garfield County Courthouse

8th and Main Sts., Pomeroy, Garfield County, Washington.

Status **finished** (ship everything, quality noted). GERS `f14c5186-0e61-45ed-a938-9c22624d662e`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-117.6020477, 46.4749559].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: two-story brick Victorian painted white, rusticated stone foundation, south front in thirds by two projecting towers, octagonal clock tower with arched windows/GARFIELD/convex pyramid roof/clock dormer, entrance porch 1901, belt courses, stepped medium hip roof, east gable dormer, chimney behind tower. Photo viewed.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Corner turret missing/misplaced and hip ridge too low vs photo
5. Fix loop + re-judge — Turret+spire at front corner, ridge raised to 12.4m, tower narrowed

## Gaps / inferred

- Footprint long thin diagonal polygon incompatible with plan; evidence form 24x13m centred on anchor, footprint fit low
- Clock/lettering simplified; semicircular east bay omitted
- Rear inferred plain

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Corner turret missing/misplaced and hip ridge too low vs photo. Fix: Turret+spire at front corner, ridge raised to 12.4m, tower narrowed.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.0} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
