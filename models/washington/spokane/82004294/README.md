---
nrhp_ref: '82004294'
nrhp_refs_all:
- '82004294'
name: Washington Street Bridge
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: Spans Spokane River
gers_id: 3089e000-17dd-4397-81cb-2f9f0aa38e00
status: held
publishable: false
held_reason: Footprint fill 0.57 in local bbox; roof over bbox, recesses/courts simplified;
  Large/merged footprint 8054 m2; matched building modelled, complex simplification
  flagged; Structure/object, not a building; sculpted as listed form, held
lon: -117.4193221
lat: 47.6625991
eave_height_m: 3.0
total_height_m: 3.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004294
quality:
  verdict: held
  score: 3.45
  mean: 3.45
  footprint_fit: 1.67
  scores:
    massing: 4.1
    openings: 4.0
    features: 3.78
    materials: 3.7
    footprint: 1.67
    mean: 3.45
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 82004294 — Washington Street Bridge

Spans Spokane River, Spokane, Spokane County, Washington.

Status **held** — held: Footprint fill 0.57 in local bbox; roof over bbox, recesses/courts simplified; Large/merged footprint 8054 m2; matched building modelled, complex simplification flagged; Structure/object, not a building; sculpted as listed form, held. GERS `3089e000-17dd-4397-81cb-2f9f0aa38e00` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4193221, 47.6625991. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: DESCRIPTION AND BACKGROUND HISTORY, INCLUDING CONSTRUCTION DATE(S). HISTORICAL DATE(S), PHYSICAL DIMENSIONS, MATERIALS, EXTANT EQUIPMENT, AND IMPORTANT BUILDERS, ENGINEERS, ETC. . , . , nno ., The Washington Street Bridge is a three spanne^re^orx^ Spokane River. The Wallace-Coates Engineering Company constructed the bridge. REFERENCES—HISTORICAL REFERENCES, PERSONAL CONTACTS, AND/OR OTHER City engineering department files. "Plans for Spokane," Pacific Builder and Engineer, 9- March 1907, (CONTOVER) 20. LOCATED IN AN HISTORIC DISTRICT? • 11 DNO D UNKNOWN INDEXER DYES BNO NAME DISTRICT I.D.
- Specified form: 1 stories, flat roof, clapboard walls, eave 3.0 m, peak 3.5 m, features ['storefront', 'special'].
- Footprint local 126.3x112.4 m, area 8054 m2, bbox fill 0.57.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 1 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: clapboard texture, foundation. Judge (same-agent) scores mean 3.26, footprint 1.67.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.38.
6. Secondary elevations + frieze; re-judge mean 3.45, ships held with quality noted.
Verdict: HELD (mean 3.45, footprint fit 1.67); ships with quality noted.

## Gaps
- Footprint fill 0.57 in local bbox; roof over bbox, recesses/courts simplified
- Large/merged footprint 8054 m2; matched building modelled, complex simplification flagged
- Structure/object, not a building; sculpted as listed form, held
- Unseen elevations inferred plain; ornament simplified
