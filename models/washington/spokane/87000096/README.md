---
nrhp_ref: '87000096'
nrhp_refs_all:
- '87000096'
name: Knickerbocker
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: S. 501--507 Howard
gers_id: 2da17081-112d-4ad4-8fb8-3c89f336350c
status: finished
publishable: true
held_reason: null
lon: -117.4206767
lat: 47.651136
eave_height_m: 10.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000096
quality:
  verdict: finished
  score: 3.81
  mean: 3.81
  footprint_fit: 4.0
  scores:
    massing: 3.8
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.0
    mean: 3.81
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 87000096 — Knickerbocker

S. 501--507 Howard, Spokane, Spokane County, Washington.

Status **finished**. GERS `2da17081-112d-4ad4-8fb8-3c89f336350c` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4206767, 47.6511360. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: QMS Apprort NO. 1024-0018 NFS Form 10-900-* (MB) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet Section number Page Owners of properties: Amman: W. 1516 Riverside Partnership c/o Doug Heiskell W. 1516 Riverside Spokane, WA 99201 San Marco: San Marco Limited Partnership c/o R. West 907 Riverside Avenue Spokane, WA 99201 NPS Form 1CWJOO* United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet Section number 7 Page 5 The interior of the Breslin features a small lobby with stairwell. Each unit has an outdoor view and structural brick walls, running from basement to ceiling, separate the units and provide soundproofing and fire protection. To the east of the building is a strip of land about 25 feet wide which provides parking space and insures that no struc- 
- Specified form: 3 stories, mansard roof, brick walls, eave 10.2 m, peak 14.4 m, features ['storefront', 'columns'].
- Footprint local 31.0x43.0 m, area 999 m2, bbox fill 0.75.

## Stages / judge summary
1. Footprint lock + massing (mansard roof, 3 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.69, footprint 4.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.81.

Verdict: PASS (mean 3.81, footprint fit 4.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
