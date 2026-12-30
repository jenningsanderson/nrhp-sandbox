---
nrhp_ref: 02000088
nrhp_refs_all:
- 02000088
name: Hutton, Levi and May Arkwright, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 2206 W. 17th Ave.
gers_id: 342004fd-6f19-4bb0-acad-c9e9696e2e71
status: finished
publishable: true
held_reason: null
lon: -117.3788292
lat: 47.6397956
eave_height_m: 8.1
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000088
quality:
  verdict: finished
  score: 4.01
  mean: 4.01
  footprint_fit: 4.44
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.44
    mean: 4.01
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 02000088 — Hutton, Levi and May Arkwright, House

2206 W. 17th Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `342004fd-6f19-4bb0-acad-c9e9696e2e71` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3788292, 47.6397956. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Summary Statement Listed on the Spokane Register of Historic Places, the Levi & May Arkwright Hutton House is one of the finest examples of the Neoclassical architectural style in Spokane. Built in 1914, the Hutton House is unaltered and remains a single-family residence. The home retains all seven elements of integrity including its original location, design, setting, materials, workmanship, and feeling, and has a deep-rooted association with early pioneers of Spokane. Current Appearance and Condition Site The Hutton House is built on Lot 1, Block 4 in the Riverview Addition and borders the western-most boundary of Lincoln Park. The property is bordered by Lincoln Park to the east, the steep bluff to the south, and single-family homes built from 1900 to 1960 to the west and north.
- Specified form: 2.5 stories, hip roof, clapboard walls, eave 8.1 m, peak 11.5 m, features ['porch', 'dormers', 'chimney', 'columns'].
- Footprint local 24.3x18.7 m, area 389 m2, bbox fill 0.86.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.89, footprint 4.44.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.01.

Verdict: PASS (mean 4.01, footprint fit 4.44); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
