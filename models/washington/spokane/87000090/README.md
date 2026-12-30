---
nrhp_ref: '87000090'
nrhp_refs_all:
- '87000090'
name: San Marco
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 1229 Riverside
gers_id: 12084b2a-a082-4776-b92f-48b02b65c556
status: finished
publishable: true
held_reason: null
lon: -117.4312348
lat: 47.6573901
eave_height_m: 10.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000090
quality:
  verdict: finished
  score: 3.85
  mean: 3.85
  footprint_fit: 3.35
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 3.35
    mean: 3.85
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 87000090 — San Marco

W. 1229 Riverside, Spokane, Spokane County, Washington.

Status **finished**. GERS `12084b2a-a082-4776-b92f-48b02b65c556` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4312348, 47.6573901. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: QMS Apprort NO. 1024-0018 NFS Form 10-900-* (MB) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet Section number Page Owners of properties: Amman: W. 1516 Riverside Partnership c/o Doug Heiskell W. 1516 Riverside Spokane, WA 99201 San Marco: San Marco Limited Partnership c/o R. West 907 Riverside Avenue Spokane, WA 99201 NPS Form 1<WOO* 0MB Appro** No. 10244018 (MO) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet Section number 6 Page 2 Has this property been determined eligible? The San Marco Apartment Building is a contributing structure within the Riverside Avenue Historic District, listed in the National Register of Historic Places in 1976. QMS Appro** No. 10244018 NPS Form 10-900-a (M6) United States Department of the Interior National Park Ser
- Specified form: 3 stories, flat roof, brick walls, eave 10.2 m, peak 10.7 m, features ['dormers', 'chimney', 'balcony', 'storefront', 'arch', 'columns'].
- Footprint local 50.3x41.9 m, area 1237 m2, bbox fill 0.59.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.73, footprint 3.35.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.85.

Verdict: PASS (mean 3.85, footprint fit 3.35); ships with quality noted.

## Gaps
- Footprint fill 0.59 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
