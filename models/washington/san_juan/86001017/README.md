---
nrhp_ref: '86001017'
nrhp_refs_all:
- '86001017'
name: Doe Bay General Store and Post Office
state: washington
county: San Juan
county_slug: san_juan
city: Doe Bay, Orcas Island
address: End of County Rd.
gers_id: 736182cc-308c-48fd-ae58-53ef73e616c3
status: finished
publishable: true
held_reason: null
lon: -122.7809071
lat: 48.6411928
eave_height_m: 4.5
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001017
quality:
  verdict: finished
  score: 4.05
  mean: 4.05
  footprint_fit: 4.62
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.62
    mean: 4.05
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/san_juan/index.yaml
---

# 86001017 — Doe Bay General Store and Post Office

End of County Rd., Doe Bay, Orcas Island, San Juan County, Washington.

Status **finished**. GERS `736182cc-308c-48fd-ae58-53ef73e616c3` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.7809071, 48.6411928. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (if known) physical appearance The Doe Bay General Store and Post Office stands on its original site at the eastern terminus of the County Road near Doe Bay on Orcas Island. Built in 1908, the store is perched on a 30 foot high rock bluff overlooking Rosario Straight to the south and east and fronted by the roadway to the west. A single story wood frame structure, the Doe Bay General Store is rectangular in plan, measuring 42 by 54 feet, supported with posts and beams that rest on the large rock outcropping that drops away to the east. The dual pitch gable roof is set behind a false or "Western Front" parapet wall which now displays the store name. A full width shel- tered porch provides access to what was once the post office on the north bay (10 by 42 feet), the store in the center bay (34 by 42 feet), and a tavern on the south bay (ten by 42 feet).
- Specified form: 1.5 stories, flat roof, brick walls, eave 4.5 m, peak 5.0 m, features ['porch', 'chimney', 'storefront', 'columns'].
- Footprint local 15.4x21.0 m, area 292 m2, bbox fill 0.91.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch, storefront.
3. Materials + refinement: brick texture, foundation, chimney. Judge (same-agent) scores mean 3.93, footprint 4.62.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.05.

Verdict: PASS (mean 4.05, footprint fit 4.62); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
