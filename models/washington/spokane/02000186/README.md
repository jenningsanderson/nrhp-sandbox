---
nrhp_ref: 02000186
nrhp_refs_all:
- 02000186
name: Weaver, Lawrence and Lydia, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 520 W. 16th Ave.
gers_id: 139982a7-170f-415a-b844-329e6dc62a1a
status: finished
publishable: true
held_reason: null
lon: -117.4205082
lat: 47.6411022
eave_height_m: 5.1
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000186
quality:
  verdict: finished
  score: 4.05
  mean: 4.05
  footprint_fit: 4.48
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.48
    mean: 4.05
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 02000186 — Weaver, Lawrence and Lydia, House

520 W. 16th Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `139982a7-170f-415a-b844-329e6dc62a1a` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4205082, 47.6411022. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Built in 1910, the Lawrence Weaver House is an excellent example of a Craftsman-style bungalow. The house follows a modified rectangular plan and has a side-gabled roof with a gabled dormer centered on the main facade. A deep, mil- width front porch is formed under an extension of the principal roof and is supported by square clinker brick pillars. The house is clad in wood shingles, and the foundation is built of a combination of clinker brick and basalt rocL Noted for its unique Japanese-inspired design, the front door of the Weaver House, made of oak veneer, is distinguished by an ocular window surrounded by applied polished brass sheeting cut to resemble flames of fire. Another distinctive feature of the Weaver House is found in the windows: except for the original basement windows, every original window in the house reveals a diamond-paned design of multiple leaded-glass lights in t
- Specified form: 1.5 stories, gable_x roof, stucco walls, eave 5.1 m, peak 8.5 m, features ['porch', 'dormers', 'chimney', 'balcony', 'bay_window'].
- Footprint local 18.5x15.2 m, area 244 m2, bbox fill 0.87.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.93, footprint 4.48.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.05.

Verdict: PASS (mean 4.05, footprint fit 4.48); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
