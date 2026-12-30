---
nrhp_ref: '87000095'
nrhp_refs_all:
- '87000095'
name: Breslin
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: S. 729 Bernard
gers_id: bf9760f3-6329-4b20-b019-aa8dff7fd20f
status: finished
publishable: true
held_reason: null
lon: -117.4160536
lat: 47.6486671
eave_height_m: 20.4
total_height_m: 20.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000095
quality:
  verdict: finished
  score: 3.78
  mean: 3.78
  footprint_fit: 3.28
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 3.28
    mean: 3.78
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 87000095 — Breslin

S. 729 Bernard, Spokane, Spokane County, Washington.

Status **finished**. GERS `bf9760f3-6329-4b20-b019-aa8dff7fd20f` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4160536, 47.6486671. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: QMS Apprort NO. 1024-0018 NFS Form 10-900-* (MB) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet Section number Page Owners of properties: Amman: W. 1516 Riverside Partnership c/o Doug Heiskell W. 1516 Riverside Spokane, WA 99201 San Marco: San Marco Limited Partnership c/o R. West 907 Riverside Avenue Spokane, WA 99201 NPS Form 1<WOO* 0MB Appro** No. 10244018 (MO) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet Section number 6 Page 2 Has this property been determined eligible? The San Marco Apartment Building is a contributing structure within the Riverside Avenue Historic District, listed in the National Register of Historic Places in 1976. OMB Apprwtl No. 1024-0018 NFS Form 10-90&-a (M6) United States Department of the Interior National Park Se
- Specified form: 6 stories, flat roof, brick walls, eave 20.4 m, peak 20.9 m, features ['chimney', 'balcony', 'storefront', 'columns'].
- Footprint local 45.1x29.8 m, area 765 m2, bbox fill 0.57.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 6 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.66, footprint 3.28.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.78.

Verdict: PASS (mean 3.78, footprint fit 3.28); ships with quality noted.

## Gaps
- Footprint fill 0.57 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
