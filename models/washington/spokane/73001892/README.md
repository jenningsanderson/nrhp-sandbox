---
nrhp_ref: '73001892'
nrhp_refs_all:
- '73001892'
name: Glover House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 321 8th Ave.
gers_id: 19288c66-7907-48c2-be44-71c09fa21481
status: finished
publishable: true
held_reason: null
lon: -117.4169919
lat: 47.6480942
eave_height_m: 9.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001892.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001892.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001892
quality:
  verdict: finished
  score: 4.08
  mean: 4.08
  footprint_fit: 4.65
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.65
    mean: 4.08
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 73001892 — Glover House

W. 321 8th Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `19288c66-7907-48c2-be44-71c09fa21481` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4169919, 47.6480942. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: STATE: Form 10-300 UNITED STATES DEPARTMENT OF THE INTERIOR (Rev. 6-72) NATIONAL PARK SERVICE Washington COUNTY: NATIONAL REGISTER OF HISTORIC PLACES Spokane INVENTORY - NOMINATION FORM FOR NPS USE ONLY ENTRY DATE (Type all entries complete applicable sections) JHfcJJJ * Spokane Unitarian Church AND/OR HISTORIC: Glover House STREET AND, NUMBER: West 321 8th Avenue CITY OR TOWN: CONGRESSIONAL DISTRICT: Spokane #5 - Honorable Thomas S. Foley COUNTY: CODE Washington 53 Spokane 063 ACCESSIBLE OWNERSHIP STATUS TO THE PUBLIC District (x| Building D Public Public Acquisition: Occupied Yes: Private Q In Process (xl Restricted Site n Structure F1 Unoccupied Both [ | Being Considered Q Unrestricted D Object I I Preservation work in progress a NO PRESENT USE (Check One or Afore as Appropriate) f~l Agricultural P Government D Park P Transportation I | Comments [~1 .Commercial [~~] Industrial P Priva
- Specified form: 3 stories, hip roof, clapboard walls, eave 9.0 m, peak 12.2 m, features ['porch', 'dormers', 'chimney', 'balcony', 'bay_window'].
- Footprint local 24.6x23.8 m, area 535 m2, bbox fill 0.91.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 3 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.96, footprint 4.65.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.08.

Verdict: PASS (mean 4.08, footprint fit 4.65); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
