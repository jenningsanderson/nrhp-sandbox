---
nrhp_ref: '75001873'
nrhp_refs_all:
- '75001873'
name: Clark Mansion
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 2208 2nd Ave.
gers_id: 682349de-2e52-426a-bf25-6b1394375ecd
status: finished
publishable: true
held_reason: null
lon: -117.4451213
lat: 47.6547888
eave_height_m: 9.6
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001873.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001873.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001873
quality:
  verdict: finished
  score: 3.96
  mean: 3.96
  footprint_fit: 3.94
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 3.94
    mean: 3.96
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 75001873 — Clark Mansion

W. 2208 2nd Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `682349de-2e52-426a-bf25-6b1394375ecd` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4451213, 47.6547888. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (IF KNOWN) PHYSICAL APPEARANCE The Clark Mansion is an elaborate two-and-a-half story brick residence on a corner lot facing Coeur d'Alene Park in Brown's Addition -- one of two select residential districts developed in Spokane in the late 19th and early 20th centuries. Many of the neighboring houses for a distance of several blocks are exceptionally grand, built by a class of very wealthy businessmen who made their fortunes in mining or railroad related industries. The structural brickwork is finished with a light ochre brick veneer in stretcher bond. This face brick is longer and narrower than standard, and the thickness of the tinted mortar joints does not exceed 3/16 of an inch. The second floor balconies are framed in wood, as is the roof structure.
- Specified form: 3 stories, hip roof, clapboard walls, eave 9.6 m, peak 12.8 m, features ['porch', 'tower', 'dormers', 'balcony', 'columns', 'bay_window'].
- Footprint local 26.0x25.6 m, area 488 m2, bbox fill 0.73.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 3 stories).
2. Identity: regular front/side openings, door/steps, porch, tower/steeple.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.84, footprint 3.94.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.96.

Verdict: PASS (mean 3.96, footprint fit 3.94); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
