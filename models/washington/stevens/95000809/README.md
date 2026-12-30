---
nrhp_ref: '95000809'
nrhp_refs_all:
- '95000809'
name: Colville Flour Mill
state: washington
county: Stevens
county_slug: stevens
city: Colville
address: 466 W. First St.
gers_id: 2355946b-8a21-4163-93b1-ea665b64c15a
status: finished
publishable: true
held_reason: null
lon: -117.9118842
lat: 48.5439873
eave_height_m: 13.6
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000809.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000809.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000809
quality:
  verdict: finished
  score: 3.9
  mean: 3.9
  footprint_fit: 4.39
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.5
    materials: 3.7
    footprint: 4.39
    mean: 3.9
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/stevens/index.yaml
---

# 95000809 — Colville Flour Mill

466 W. First St., Colville, Stevens County, Washington.

Status **finished**. GERS `2355946b-8a21-4163-93b1-ea665b64c15a` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.9118842, 48.5439873. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) USD I/NFS NRHP Registration Form Property Name Colvilie Flour Hill County and State Stevens County. WA________________ Page _3_ X A Property is associated with events that have made a significant contribution to the broad patterns of our history. _ B Property is associated with the lives of persons significant in our past. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. _ D Property has yielded, or is likely to yield, information important in prehistory or history. Criteria Considerations (Mark "x" in all the boxes that apply.) __ A owned by a religious institution or used
- Specified form: 4 stories, gable_x roof, clapboard walls, eave 13.6 m, peak 17.8 m, features ['special'].
- Footprint local 55.8x28.3 m, area 1340 m2, bbox fill 0.85.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 4 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: clapboard texture, foundation. Judge (same-agent) scores mean 3.78, footprint 4.39.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.9.

Verdict: PASS (mean 3.9, footprint fit 4.39); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
