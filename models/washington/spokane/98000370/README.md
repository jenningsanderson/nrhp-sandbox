---
nrhp_ref: '98000370'
nrhp_refs_all:
- '98000370'
name: Miller Block
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 808 W. Sprague Ave.
gers_id: c510e469-74d7-4eec-a98c-6c5ce4e6dbc4
status: finished
publishable: true
held_reason: null
lon: -117.4239784
lat: 47.6574134
eave_height_m: 13.6
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000370
quality:
  verdict: finished
  score: 4.1
  mean: 4.1
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 5.0
    mean: 4.1
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 98000370 — Miller Block

808 W. Sprague Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `c510e469-74d7-4eec-a98c-6c5ce4e6dbc4` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4239784, 47.6574134. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Summary Statement Built in 1890, the Miller Block is one of Spokane's oldest and finest commercial buildings embracing the Romanesque Revival style. The prominent parapet, projecting ornamental colonettes, sandstone voussoirs and terra cotta rinceau facade detail establish the Miller Block as an excellent example of the Romanesque Revival style and the architect's creative adaptation of architectural elements. These design trends led to Romanesque styling with broader, arched windows applied to commercial buildings that became one of the hallmarks of the early Chicago style. Above street-level, the Miller Block's decorative and unique facade is well-preserved and retains good integrity. 1997 - Present Appearance and Condition The four-story Miller Block is located within Spokane's central business district and stands on Lot 11 of Block 23 in the Spokane Falls Resurvey Addition. Sandwiche
- Specified form: 4 stories, flat roof, brick walls, eave 13.6 m, peak 14.1 m, features ['storefront', 'arch', 'columns'].
- Footprint local 25.8x15.5 m, area 399 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 4 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.98, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.1.

Verdict: PASS (mean 4.1, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
