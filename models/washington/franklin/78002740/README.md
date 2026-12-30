---
nrhp_ref: '78002740'
nrhp_refs_all:
- '78002740'
name: Franklin County Courthouse
state: washington
county: Franklin
county_slug: franklin
city: Pasco
address: 1016 N. 4th St.
gers_id: 29781709-49be-4d82-a7ff-5022bcdf9c9f
status: finished
publishable: true
held_reason: null
lon: -119.0958905
lat: 46.2370122
eave_height_m: 10.2
total_height_m: 20.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002740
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
  confidence: high
  provisional: false
  footprint_mismatch: Merged historic+annex footprint.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Dome too small/conical, annex too tall.
    Fix: Dome radius/height enlarged to 36ft read, annex lowered.'
sculpt: sculpt.py
index: models/washington/franklin/index.yaml
---

# 78002740 — Franklin County Courthouse

1016 N. 4th St., Pasco, Franklin County, Washington.

Status **finished** (ship everything, quality noted). GERS `29781709-49be-4d82-a7ff-5022bcdf9c9f`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.0958905, 46.2370122].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: two-story grey-buff brick terra cotta, daylight basement, parapet roof, paneled dome 36ft on polygonal drum clerestory, east Ionic portico, arched windows, bracketed cornice. Photo: domed block + modern annex.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Dome too small/conical, annex too tall
5. Fix loop + re-judge — Dome radius/height enlarged to 36ft read, annex lowered

## Gaps / inferred

- Merged footprint historic+annex; annex plain, fit low
- Portico/ornament simplified

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Dome too small/conical, annex too tall. Fix: Dome radius/height enlarged to 36ft read, annex lowered.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.0} (mean 3.2). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
