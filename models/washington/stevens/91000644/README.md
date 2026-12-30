---
nrhp_ref: '91000644'
nrhp_refs_all:
- '91000644'
name: US Post Office--Colville Main
state: washington
county: Stevens
county_slug: stevens
city: Colville
address: 204 S. Oak
gers_id: e6ff8e9d-5a77-4cb0-b480-7dd18d193c1a
status: finished
publishable: true
held_reason: null
lon: -117.9047742
lat: 48.5430728
eave_height_m: 3.0
total_height_m: 3.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000644.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000644.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000644
quality:
  verdict: finished
  score: 3.98
  mean: 3.98
  footprint_fit: 4.14
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.14
    mean: 3.98
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/stevens/index.yaml
---

# 91000644 — US Post Office--Colville Main

204 S. Oak, Colville, Stevens County, Washington.

Status **finished**. GERS `e6ff8e9d-5a77-4cb0-b480-7dd18d193c1a` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.9047742, 48.5430728. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The Colville Main Post Office is a one-story buff-color- ed brick building which rests on a raised basement platform. Its structure consists of reinforced concrete footings and floor slabs, brick walls, and steel framing. The exterior, including the basement, is faced with brick in Common bond. Five flat-arched bays divide the facade—two window bays flanking a centered entry bay. PHYSICAL APPEARANCE The front facade (south) is horizontal in orientation and symmetrically-arranged.
- Specified form: 1 stories, flat roof, brick walls, eave 3.0 m, peak 3.5 m, features ['tower', 'chimney', 'marquee', 'storefront', 'columns'].
- Footprint local 17.9x25.1 m, area 352 m2, bbox fill 0.78.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 1 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple, marquee, storefront.
3. Materials + refinement: brick texture, foundation, chimney. Judge (same-agent) scores mean 3.86, footprint 4.14.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.98.

Verdict: PASS (mean 3.98, footprint fit 4.14); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
