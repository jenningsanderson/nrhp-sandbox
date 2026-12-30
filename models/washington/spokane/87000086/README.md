---
nrhp_ref: '87000086'
nrhp_refs_all:
- '87000086'
name: Amman
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 1516 Riverside
gers_id: 0719af4a-40cc-4975-a3b1-91f4283e3620
status: finished
publishable: true
held_reason: null
lon: -117.4347562
lat: 47.6567681
eave_height_m: 7.5
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000086
quality:
  verdict: finished
  score: 4.15
  mean: 4.15
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 5.0
    mean: 4.15
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 87000086 — Amman

W. 1516 Riverside, Spokane, Spokane County, Washington.

Status **finished**. GERS `0719af4a-40cc-4975-a3b1-91f4283e3620` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4347562, 47.6567681. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: QMS Apprort NO. 1024-0018 NFS Form 10-900-* (MB) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet Section number Page Owners of properties: Amman: W. 1516 Riverside Partnership c/o Doug Heiskell W. 1516 Riverside Spokane, WA 99201 San Marco: San Marco Limited Partnership c/o R. West 907 Riverside Avenue Spokane, WA 99201 NPS Form 1<WOO* 0MB Appro** No. 10244018 (MO) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet Section number 6 Page 2 Has this property been determined eligible? The San Marco Apartment Building is a contributing structure within the Riverside Avenue Historic District, listed in the National Register of Historic Places in 1976. NPS Form 1<W<»« °W ***** *>• 1024O01S (846) United States Department of the Interior National Park Service
- Specified form: 2.5 stories, hip roof, brick walls, eave 7.5 m, peak 10.7 m, features ['dormers', 'balcony', 'storefront', 'arch', 'columns'].
- Footprint local 26.5x14.4 m, area 380 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice, dormers. Judge (same-agent) scores mean 4.03, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.15.

Verdict: PASS (mean 4.15, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
