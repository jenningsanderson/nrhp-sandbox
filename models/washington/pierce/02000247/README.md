---
nrhp_ref: '02000247'
nrhp_refs_all:
- '02000247'
name: Albers Brothers Mill
state: washington
county: Pierce
county_slug: pierce
city: Tacoma
address: 1821 Dock St.
gers_id: b6389bdf-564c-4733-a497-a4aee021da13
status: finished
publishable: true
held_reason: null
lon: -122.4337039
lat: 47.2451027
eave_height_m: 19.5
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000247.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000247.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000247
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Silo/dock/signage. Fix: Silo+dock+bands
    verified.'
sculpt: sculpt.py
index: models/washington/pierce/index.yaml
---

# 02000247 — Albers Brothers Mill

1821 Dock St., Tacoma, Pierce County, Washington.

Status **finished** (ship everything, quality noted). GERS `b6389bdf-564c-4733-a497-a4aee021da13`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4337039, 47.2451027].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: rectangular brick mill 60x90ft, 12ft square silo east, loading dock 3 sides, stacked loading doors, upper 3-over-3 sash low arched sandstone sills. Photo: tall brick mill painted sign.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Silo/dock/signage
5. Fix loop + re-judge — Silo+dock+bands verified

## Gaps / inferred

- Signage omitted; footprint larger complex, S7 plan centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Silo/dock/signage. Fix: Silo+dock+bands verified.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
