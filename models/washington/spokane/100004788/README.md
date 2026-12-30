---
nrhp_ref: '100004788'
nrhp_refs_all:
- '100004788'
name: Warner, William and Ella, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 2627 South Manito Blvd.
gers_id: 67ec6c76-c5fd-4054-8dab-c45e603de2b6
status: finished
publishable: true
held_reason: null
lon: -117.4069396
lat: 47.6301572
eave_height_m: 5.1
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004788.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004788.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004788
quality:
  verdict: finished
  score: 3.73
  mean: 3.73
  footprint_fit: 4.87
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.67
    materials: 3.2
    footprint: 4.87
    mean: 3.73
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100004788 — Warner, William and Ella, House

2627 South Manito Blvd., Spokane, Spokane County, Washington.

Status **finished**. GERS `67ec6c76-c5fd-4054-8dab-c45e603de2b6` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4069396, 47.6301572. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property such as its location, setting, size, and significant features. Summary Statement Completed in 1916, the Warner House was built in the Craftsman style. The Warner House is well-maintained with original designs and architectural elements that define the Craftsman style, including a one-and-one-half-story house form; a low-pitched side gable roof; widely overhanging roof eaves, massive stepped-beam eave brackets; exposed rafter tails; wide bargeboards; narrow-width horizontal wood siding; a combination of multi-paned tripartite, casement and double hung windows; and a basalt rock foundation. The home is distinguished with a covered front porch that spans the full width of the house at more than 29 feet and serves as an out-o
- Specified form: 1.5 stories, gable_x roof, clapboard walls, eave 5.1 m, peak 8.5 m, features ['porch', 'dormers', 'chimney', 'balcony'].
- Footprint local 17.6x11.3 m, area 194 m2, bbox fill 0.97.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.61, footprint 4.87.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.73.

Verdict: PASS (mean 3.73, footprint fit 4.87); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
