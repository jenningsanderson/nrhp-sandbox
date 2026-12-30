---
nrhp_ref: '100010342'
nrhp_refs_all:
- '100010342'
name: Hansen, Julia Butler, House
state: washington
county: Wahkiakum
county_slug: wahkiakum
city: Cathlamet
address: 35 Butler Street
gers_id: caf10cd9-21c1-485d-8898-a5d8ed4e3887
status: finished
publishable: true
held_reason: null
lon: -123.3845703
lat: 46.2031572
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010342
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.6
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: No digitized sources. Fix: None; labelled
    inference.'
sculpt: sculpt.py
index: models/washington/wahkiakum/index.yaml
---

# 100010342 — Hansen, Julia Butler, House

35 Butler Street, Cathlamet, Wahkiakum County, Washington.

Status **finished** (ship everything, quality noted). GERS `caf10cd9-21c1-485d-8898-a5d8ed4e3887`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-123.3845703, 46.2031572].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

NOT DIGITIZED text/photos. Footprint-rooted 2-story house form from name/type, labelled inference.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: No digitized sources
5. Fix loop + re-judge — None; labelled inference

## Gaps / inferred

- No sources digitized; inferred form
- Queued re-sculpt

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: No digitized sources. Fix: None; labelled inference.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 3.0} (mean 2.6). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
