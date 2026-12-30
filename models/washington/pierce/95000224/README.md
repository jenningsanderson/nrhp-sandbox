---
nrhp_ref: '95000224'
nrhp_refs_all:
- '95000224'
name: House at 708--710 South 8th Street
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 708--710 S. 8th St.
gers_id: 6013485a-7b7f-4c85-82cd-19af9d34cd24
status: finished
publishable: true
held_reason: null
lon: -122.4491642
lat: 47.2551728
eave_height_m: 7.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000224
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Duplex scale. Fix: Hip/porch vs photo.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 95000224 — House at 708--710 South 8th Street

708--710 S. 8th St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `6013485a-7b7f-4c85-82cd-19af9d34cd24`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4491642, 47.2551728].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

Photo: large 2-story duplex hip roof porch bays. S7 cached.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Duplex scale
5. Fix loop + re-judge — Hip/porch vs photo

## Gaps / inferred

- Footprint includes additions

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Duplex scale. Fix: Hip/porch vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 3.0} (mean 3.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
