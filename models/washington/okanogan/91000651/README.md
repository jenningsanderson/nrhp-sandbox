---
nrhp_ref: '91000651'
nrhp_refs_all:
- '91000651'
name: US Post Office--Omak Main
state: washington
county: Okanogan
county_slug: okanogan
city: Omak
address: 104 S. Main St.
gers_id: ecff2c33-f6bd-42eb-a969-060cfa9a6b51
status: finished
publishable: true
held_reason: null
lon: -119.5289824
lat: 48.4092217
eave_height_m: 3.0
total_height_m: 3.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000651.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000651.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000651
quality:
  verdict: finished
  score: 3.9
  mean: 3.9
  footprint_fit: 4.02
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.02
    mean: 3.9
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/okanogan/index.yaml
---

# 91000651 — US Post Office--Omak Main

104 S. Main St., Omak, Okanogan County, Washington.

Status **finished**. GERS `ecff2c33-f6bd-42eb-a969-060cfa9a6b51` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -119.5289824, 48.4092217. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The Omak Main Post Office is a one-story red brick building which rests upon a raised basement platform. Its structure consists of reinforced concrete footings and floor slabs, structural steel framing, and brick walls. Five flat-arched bays divide the front facade—two window bays flanking a centered entry bay. A gable roof with terra-cotta shingles covers the front portion of the building and a flat built-up tar compo- sition roof, the rear. PHYSICAL APPEARANCE The front facade (east) is horizontal in orientation and symmetrically-arranged.
- Specified form: 1 stories, flat roof, brick walls, eave 3.0 m, peak 3.5 m, features ['chimney', 'marquee', 'storefront'].
- Footprint local 28.3x30.4 m, area 648 m2, bbox fill 0.75.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 1 stories).
2. Identity: regular front/side openings, door/steps, marquee, storefront.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.78, footprint 4.02.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.9.

Verdict: PASS (mean 3.9, footprint fit 4.02); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
