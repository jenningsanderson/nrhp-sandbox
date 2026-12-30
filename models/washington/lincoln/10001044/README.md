---
nrhp_ref: '10001044'
nrhp_refs_all:
- '10001044'
name: Lincoln Hotel
state: washington
county: Lincoln
county_slug: lincoln
city: Harrington
address: 301 W Sherlock St
gers_id: 9faeb1bd-821e-4552-a360-56e80ebf56d4
status: finished
publishable: true
held_reason: null
lon: -118.2549135
lat: 47.479091
eave_height_m: 8.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001044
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
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Text-only. Fix: Parapet chimneys/bands
    per S7.'
sculpt: sculpt.py
index: models/washington/lincoln/index.yaml
---

# 10001044 — Lincoln Hotel

301 W Sherlock St, Harrington, Lincoln County, Washington.

Status **finished** (ship everything, quality noted). GERS `9faeb1bd-821e-4552-a360-56e80ebf56d4`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.2549135, 47.479091].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7 text-only: 2-story south/3-story north brick SRO hotel, basalt foundation, flat roof ornate brick parapet perimeter chimneys, symmetrical south/east, centre recessed entry, storefront, 1/1 sash brick arches.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Text-only
5. Fix loop + re-judge — Parapet chimneys/bands per S7

## Gaps / inferred

- Photos not digitized; text-only
- Grade slope simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Text-only. Fix: Parapet chimneys/bands per S7.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 4.0} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
