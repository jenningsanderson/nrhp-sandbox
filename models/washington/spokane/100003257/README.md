---
nrhp_ref: '100003257'
nrhp_refs_all:
- '100003257'
name: McKinley School
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 117 N Napa St.
gers_id: f7ad5a40-cb77-4a24-b974-87061bd28fc0
status: finished
publishable: true
held_reason: null
lon: -117.3819311
lat: 47.6587597
eave_height_m: 14.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003257.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003257.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003257
quality:
  verdict: finished
  score: 3.68
  mean: 3.68
  footprint_fit: 4.65
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.67
    materials: 3.2
    footprint: 4.65
    mean: 3.68
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100003257 — McKinley School

117 N Napa St., Spokane, Spokane County, Washington.

Status **finished**. GERS `f7ad5a40-cb77-4a24-b974-87061bd28fc0` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3819311, 47.6587597. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) NARRATIVE DESCRIPTION SUMMARY PARAGRAPH McKinley School was completed in 1904. The massive 2.5-story building features a symmetrical design with a low-pitched hip roof, crème-colored face bricks, decorative cast-concrete ornamentation, and a formal center front entrance articulated with details modestly influenced by the Classical Revival style. Multiple rows of tall, narrow windows surround the building and illuminate school classrooms. Located in a mixed-use commercial, industrial, and residential area in Spokane, Washington’s East Central neighborhood, McKinley School is remarkably well- preserved and retains a high degree of integrity in original locati
- Specified form: 5 stories, flat roof, brick walls, eave 14.5 m, peak 15.0 m, features ['porch', 'tower', 'dormers', 'arch'].
- Footprint local 57.1x24.8 m, area 1291 m2, bbox fill 0.91.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 5 stories).
2. Identity: regular front/side openings, door/steps, porch, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.56, footprint 4.65.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.68.

Verdict: PASS (mean 3.68, footprint fit 4.65); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
