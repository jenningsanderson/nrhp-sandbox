---
nrhp_ref: '14001144'
nrhp_refs_all:
- '14001144'
name: Kiesow-Gentsch House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 618 W. 23rd Ave.
gers_id: 62470593-ea4a-44e5-8b85-75fe4e9c11a1
status: finished
publishable: true
held_reason: null
lon: -117.4215297
lat: 47.6338725
eave_height_m: 8.1
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001144
quality:
  verdict: finished
  score: 3.72
  mean: 3.72
  footprint_fit: 4.98
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.54
    materials: 3.2
    footprint: 4.98
    mean: 3.72
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 14001144 — Kiesow-Gentsch House

618 W. 23rd Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `62470593-ea4a-44e5-8b85-75fe4e9c11a1` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4215297, 47.6338725. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) NARRATIVE DESCRIPTION Summary Paragraph Built in 1912, the Kiesow-Gentsch House was erected in the Cannon Hill Park neighborhood on Spokane, Washington‟s South Hill. Stylistic articulation is well-illustrated by the home‟s low-pitched wood shingle roof, original exterior vertical wood siding and wood clapboard siding, basalt rock chimney and foundation, multi-paned casement windows, and covered front and back porches. Regarded as an outstanding feature of the property, the home‟s interior woodwork includes exquisitely finished honey-colored, hand-rubbed door and window surrounds, cove and floor molding, box ceiling beams, wainscoting and plate rail, interio
- Specified form: 2.5 stories, gable_x roof, shingle walls, eave 8.1 m, peak 11.5 m, features ['porch', 'dormers', 'chimney'].
- Footprint local 18.4x13.8 m, area 253 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: shingle texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.6, footprint 4.98.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.72.

Verdict: PASS (mean 3.72, footprint fit 4.98); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
