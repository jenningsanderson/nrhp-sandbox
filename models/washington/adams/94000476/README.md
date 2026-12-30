---
nrhp_ref: '94000476'
nrhp_refs_all:
- '94000476'
name: Ritzville High School
state: washington
county: Adams
county_slug: adams
city: Ritzville
address: 7th Ave., between Columbia and Division Sts.
gers_id: c84fdaae-0b71-4b6e-9550-d971e87ce8a7
status: finished
publishable: true
held_reason: null
lon: -118.3716509
lat: 47.1232638
eave_height_m: 10.7
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000476.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000476.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000476
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Entry crown/wings. Fix: Crown+parapet per
    S7.'
sculpt: sculpt.py
index: models/washington/adams/index.yaml
---

# 94000476 — Ritzville High School

7th Ave., between Columbia and Division Sts., Ritzville, Adams County, Washington.

Status **finished** (ship everything, quality noted). GERS `c84fdaae-0b71-4b6e-9550-d971e87ce8a7`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.3716509, 47.1232638].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 2-story Collegiate Gothic brick salmon veneer metal cornice coping parapets, tower-like entry stepped crown, symmetrical sash, brick arch portico steps piers, ~35ft parapet. Photo p1 distant/cover.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Entry crown/wings
5. Fix loop + re-judge — Crown+parapet per S7

## Gaps / inferred

- Footprint fill 0.49 wings; block centred
- Shield ornament omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Entry crown/wings. Fix: Crown+parapet per S7.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
