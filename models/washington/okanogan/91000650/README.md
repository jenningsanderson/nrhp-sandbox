---
nrhp_ref: '91000650'
nrhp_refs_all:
- '91000650'
name: US Post Office--Okanogan Main
state: washington
county: Okanogan
county_slug: okanogan
city: Okanogan
address: 212 Second Ave. N.
gers_id: 7c99d149-975a-4da0-ae14-9c8593fcbef2
status: finished
publishable: true
held_reason: null
lon: -119.5793705
lat: 48.3645172
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000650.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000650.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000650
quality:
  verdict: finished
  score: 3.96
  mean: 3.96
  footprint_fit: 4.16
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.16
    mean: 3.96
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/okanogan/index.yaml
---

# 91000650 — US Post Office--Okanogan Main

212 Second Ave. N., Okanogan, Okanogan County, Washington.

Status **finished**. GERS `7c99d149-975a-4da0-ae14-9c8593fcbef2` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -119.5793705, 48.3645172. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The Okanogan Main Post Office is a two-story red brick building on a raised concrete basement platform. It is con­ structed with reinforced concrete footings, floor slabs, and support columns with walls of brick. Divided into seven flat-arched bays with a centered entry bay, the front facade is flat and sym­ metrical. A gable roof clad with terra­ cotta tile shingles covers the front portion of the building and a flat tar composition roof covers the rear. PHYSICAL APPEARANCE The front facade (west, facing Second Avenue) is hori­ zontal in orientation and symmetrically-arranged.
- Specified form: 2 stories, flat roof, brick walls, eave 6.0 m, peak 6.5 m, features ['chimney', 'marquee', 'storefront', 'columns'].
- Footprint local 26.1x24.4 m, area 504 m2, bbox fill 0.79.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps, marquee, storefront.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.84, footprint 4.16.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.96.

Verdict: PASS (mean 3.96, footprint fit 4.16); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
