---
nrhp_ref: '75001860'
nrhp_refs_all:
- '75001860'
name: Whitcomb Cabin
state: washington
county: Klickitat
county_slug: klickitat
city: Glenwood
address: 100 Wildlife Refuge Rd., 6 mi. W of Glenwood
gers_id: dfea5311-116d-4137-8eb8-22e5f9686586
status: finished
publishable: true
held_reason: null
lon: -121.3437161
lat: 45.963215
eave_height_m: 3.0
total_height_m: 5.72
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001860.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001860.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001860
quality:
  verdict: finished
  score: 4.1
  mean: 4.1
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 5.0
    mean: 4.1
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/klickitat/index.yaml
---

# 75001860 — Whitcomb Cabin

100 Wildlife Refuge Rd., 6 mi. W of Glenwood, Glenwood, Klickitat County, Washington.

Status **finished**. GERS `dfea5311-116d-4137-8eb8-22e5f9686586` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -121.3437161, 45.9632150. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The Whitcomb-Cole Hewn Log House is a late-nineteenth century, 1-1/2 story side gable dwelling originally sited on the Glenwood-BZ Corners Road. The log house was deteriorating and efforts to restore the building required relocating it to a secure setting. This narrative provides documentation of the move, describes the new setting, and details the restoration work completed. Washington Name of Property________________________________________________County and State The following building description is expanded from the original Nomination Form to include details observed during the move and restoration process. Exterior Overall dimensions: The Whitcomb-Cole Hewn Log House is a side-gable, 1-1/2 story residence with a 1-story wood frame kitchen and porch addition.
- Specified form: 1 stories, gable_x roof, log walls, eave 3.0 m, peak 5.72 m, features ['porch', 'chimney', 'columns', 'special'].
- Footprint local 12.9x6.0 m, area 77 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: log texture, foundation, chimney. Judge (same-agent) scores mean 3.98, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.1.

Verdict: PASS (mean 4.1, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
