---
nrhp_ref: '100010893'
nrhp_refs_all:
- '100010893'
name: Post Office and Federal Office Building
state: washington
county: Benton
county_slug: benton
city: Richland
address: 825 Jadwin Avenue
gers_id: ec7e101a-461d-4780-a3e1-2867883a642f
status: finished
publishable: true
held_reason: null
lon: -119.2759719
lat: 46.2775882
eave_height_m: 11.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010893.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010893.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010893
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 2.3
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint: 1.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: Merged complex footprint.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: No sources merged footprint. Fix: None;
    inferred federal block.'
sculpt: sculpt.py
index: models/washington/benton/index.yaml
---

# 100010893 — Post Office and Federal Office Building

825 Jadwin Avenue, Richland, Benton County, Washington.

Status **finished** (ship everything, quality noted). GERS `ec7e101a-461d-4780-a3e1-2867883a642f`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.2759719, 46.2775882].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

NOT DIGITIZED. Footprint huge merged federal complex 7815m2; plain federal office block modelled centred labelled inference.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: No sources merged footprint
5. Fix loop + re-judge — None; inferred federal block

## Gaps / inferred

- No sources; merged footprint fit low
- Form inferred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: No sources merged footprint. Fix: None; inferred federal block.
Final scores: {'massing': 2.5, 'openings': 2.5, 'features': 2.5, 'materials': 2.5, 'footprint': 1.5} (mean 2.3). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
