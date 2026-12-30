---
nrhp_ref: '78002775'
nrhp_refs_all:
- '78002775'
name: First Congregational Church of Spokane
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 311--329 4th Ave.
gers_id: 8564c1a4-edb3-44ea-a497-471e4e4b5c98
status: finished
publishable: true
held_reason: null
lon: -117.4176072
lat: 47.6522212
eave_height_m: 9.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002775
quality:
  verdict: finished
  score: 3.97
  mean: 3.97
  footprint_fit: 4.55
  scores:
    massing: 3.8
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.55
    mean: 3.97
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 78002775 — First Congregational Church of Spokane

W. 311--329 4th Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `8564c1a4-edb3-44ea-a497-471e4e4b5c98` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4176072, 47.6522212. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Form No. 10-300 tfW . \Q-'1 UNITED STATES DEPARTMENT OF THE INTERIOR PATAJ NATIONAL PARK SERVICE NATIONAL REGISTER OF HISTORIC PLACES INVENTORY - NOMINATION FORM SEE INSTRUCTIONS IN HOWTO COMPLETE NATIONAL REGISTER FORMS __________TYPE ALL ENTRIES - COMPLETE APPLICABLE SECTIONS______ I NAME HISTORIC First rnnrpatlnnal r.hnrr.h nf AND/OR COMMON Westminster Congregational Church of Spokane [LOCATION STREETS.NUMBER South 401 - 411 Washington West 3TT - 329 Fourth —NOT FOR PUBLICATION CITY. Spokane 063 HCLASSIFICATION CATEGORY OWNERSHIP STATUS PRESENT USE —DISTRICT —PUBLIC X-OCCUPIED 1_AGRICULTURE —MUSEUM X-BUILDING(S) J(PRIVATE —UNOCCUPIED —COMMERCIAL —PARK —STRUCTURE —BOTH —WORK IN PROGRESS J(EDUCATIONAL —PRIVATE RESIDENCE —SITE PUBLIC ACQUISITION ACCESSIBLE —ENTERTAINMENT JCfiELIGIOUS —OBJECT _IN PROCESS —YES: RESTRICTED —GOVERNMENT —SCIENTIFIC —BEING CONSIDERED XYES: UNRESTRICTED —INDUST
- Specified form: 3 stories, gable_y roof, brick walls, eave 9.0 m, peak 12.4 m, features ['porch', 'tower', 'steeple', 'arch', 'special'].
- Footprint local 30.0x41.4 m, area 1102 m2, bbox fill 0.89.

## Stages / judge summary
1. Footprint lock + massing (gable_y roof, 3 stories).
2. Identity: regular front/side openings, door/steps, porch, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.85, footprint 4.55.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, rose window; regression-checked regular openings. Re-judge mean 3.97.

Verdict: PASS (mean 3.97, footprint fit 4.55); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
