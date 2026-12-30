---
nrhp_ref: '05001063'
nrhp_refs_all:
- '05001063'
name: Trout Lake Tourist Club
state: washington
county: Klickitat
county_slug: klickitat
city: Trout Lake
address: 15 Guler Rd.
gers_id: 4816aaa4-3a5a-4a4d-9cf8-98c4ea48b743
status: finished
publishable: true
held_reason: null
lon: -121.5394943
lat: 46.0021272
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001063
quality:
  verdict: finished
  score: 3.97
  mean: 3.97
  footprint_fit: 4.34
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.34
    mean: 3.97
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/klickitat/index.yaml
---

# 05001063 — Trout Lake Tourist Club

15 Guler Rd., Trout Lake, Klickitat County, Washington.

Status **finished**. GERS `4816aaa4-3a5a-4a4d-9cf8-98c4ea48b743` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -121.5394943, 46.0021272. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET TROUT LAKE TOURIST CLUB KLICKITAT COUNTY . Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) COMMERCE x A Property is associated with events that have ENTERTAINMENT/ RECREATION made a significant contribution to the broad patterns ARCHITECTURE of our history. __ B Property is associated with the lives of persons significant in our past. x C Property embodies the distinctive characteristics of a type, period, or method of construction or Period of Significance represents the work of a master, or possesses high artistic values, or represents a significant 1904 -1936 and distinguishable entity whose components lack individual distin
- Specified form: 2 stories, hip roof, clapboard walls, eave 6.0 m, peak 10.2 m, features ['porch', 'dormers', 'storefront'].
- Footprint local 31.3x16.1 m, area 420 m2, bbox fill 0.84.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch, storefront.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.85, footprint 4.34.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.97.

Verdict: PASS (mean 3.97, footprint fit 4.34); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
