---
nrhp_ref: '85000350'
nrhp_refs_all:
- '85000350'
name: Spokane City Hall Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: N. 221 Wall St. and W. 711 Spokane Falls Blvd.
gers_id: 23ec8b31-4d6c-495a-9084-4e7236d0f1c1
status: finished
publishable: true
held_reason: null
lon: -117.4224845
lat: 47.6597665
eave_height_m: 20.4
total_height_m: 20.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000350
quality:
  verdict: finished
  score: 4.04
  mean: 4.04
  footprint_fit: 4.98
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 4.98
    mean: 4.04
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 85000350 — Spokane City Hall Building

N. 221 Wall St. and W. 711 Spokane Falls Blvd., Spokane, Spokane County, Washington.

Status **finished**. GERS `23ec8b31-4d6c-495a-9084-4e7236d0f1c1` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4224845, 47.6597665. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: On the northern edge of the city's Central Business District, bordering Riverfront Park, the building combines elements of both the Commercial Style and the Sullivanesque or Chicago School as defined in the works of such authorities as Whiffen, Blumenson and Poppeliers. (See bibliography.) It is straight-fronted, characterized by regular fenestration, flat-roofed with a projecting cornice, and is divided into three vertical components which correspond to the classic base, shaft, and capital of a column , the tripartite system of articulation credited by most architectural historians to Chicago's Louis Sullivan. Sited on a 19,946 square foot lot, the six-story structure is articulated by eight symmetrical bays along its 140 feet on Spokane Falls Boulevard and seven symmetrical bays along its 142 feet on Wall Street. The basic structure of the Old City Hall is post and beam, with a red bri
- Specified form: 6 stories, flat roof, brick walls, eave 20.4 m, peak 20.9 m, features ['columns'].
- Footprint local 44.2x43.3 m, area 1901 m2, bbox fill 0.99.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 6 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.92, footprint 4.98.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.04.

Verdict: PASS (mean 4.04, footprint fit 4.98); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
