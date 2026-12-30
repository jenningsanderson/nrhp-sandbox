---
nrhp_ref: 00000977
nrhp_refs_all:
- 00000977
name: Bump Block--Bellevue House--Hawthorne Hotel
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: S 206 Post St.
gers_id: 374ed5cf-d02b-4d85-9d9f-9c28718a1973
status: finished
publishable: true
held_reason: null
lon: -117.4238228
lat: 47.6542653
eave_height_m: 23.8
total_height_m: 24.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000977.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000977.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000977
quality:
  verdict: finished
  score: 3.99
  mean: 3.99
  footprint_fit: 4.48
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.48
    mean: 3.99
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 00000977 — Bump Block--Bellevue House--Hawthorne Hotel

S 206 Post St., Spokane, Spokane County, Washington.

Status **finished**. GERS `374ed5cf-d02b-4d85-9d9f-9c28718a1973` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4238228, 47.6542653. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets). H A Property is associated with events that have made a significant contribution to the broad patterns of our history. n B Property is associated with the lives of persons significant in our past. H C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. n D Property has yielded, or is likely to yield, information important in prehistory or history. D E a reconstructed building, object, or structure. n F a commemorative property. n G less than 50 years of age or achieved significance within the past 50 years. ARCHITECTURE 1890-1950 1890, 1909 SOCIAL HISTORY Cultural Affiliation N/A 
- Specified form: 7 stories, flat roof, brick walls, eave 23.8 m, peak 24.3 m, features ['storefront', 'arch', 'columns'].
- Footprint local 44.3x19.3 m, area 746 m2, bbox fill 0.87.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 7 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.87, footprint 4.48.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.99.

Verdict: PASS (mean 3.99, footprint fit 4.48); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
