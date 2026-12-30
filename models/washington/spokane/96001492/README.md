---
nrhp_ref: '96001492'
nrhp_refs_all:
- '96001492'
name: Central Steam Heat Plant
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 152 S. Post St. and 815 W. Railroad Ave.
gers_id: a6ff641a-be11-4c81-b082-603746ff6719
status: finished
publishable: true
held_reason: null
lon: -117.4242079
lat: 47.65531
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001492.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001492.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001492
quality:
  verdict: finished
  score: 4.09
  mean: 4.09
  footprint_fit: 4.71
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.71
    mean: 4.09
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 96001492 — Central Steam Heat Plant

152 S. Post St. and 815 W. Railroad Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `a6ff641a-be11-4c81-b082-603746ff6719` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4242079, 47.6553100. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The twin stacks of the Central Steam Heat Plant have been one of downtown Spokane's most familiar landmarks for eighty years. The plant is located in the southwest portion of the central business district, one block south of the Davenport Hotel and immediately south of the Burlington Northern Railroad's elevated tracks. The building construction features masonry bearing walls, reinforced concrete floors and a superstructure of exposed steel columns, beams and trusses. The exterior walls are red brick with white terra cotta trim emphasizing its arcading and its classical entablature. Once hidden from view by surrounding structures, the Steam Plant's two-story-high arched windows are now partially visible from Lincoln street.
- Specified form: 2 stories, flat roof, brick walls, eave 6.0 m, peak 6.5 m, features ['tower', 'chimney', 'storefront', 'arch', 'columns', 'special'].
- Footprint local 36.9x45.1 m, area 1544 m2, bbox fill 0.93.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple, storefront.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.97, footprint 4.71.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.09.

Verdict: PASS (mean 4.09, footprint fit 4.71); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
