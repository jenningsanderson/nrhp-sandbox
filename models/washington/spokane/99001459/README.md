---
nrhp_ref: '99001459'
nrhp_refs_all:
- '99001459'
name: Knight House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1715 N. West Point Rd.
gers_id: 919e926e-11ec-4947-b79d-03de83ccfe20
status: finished
publishable: true
held_reason: null
lon: -117.4463191
lat: 47.6733
eave_height_m: 8.1
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001459.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001459.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001459
quality:
  verdict: finished
  score: 4.12
  mean: 4.12
  footprint_fit: 4.87
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.87
    mean: 4.12
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 99001459 — Knight House

1715 N. West Point Rd., Spokane, Spokane County, Washington.

Status **finished**. GERS `919e926e-11ec-4947-b79d-03de83ccfe20` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4463191, 47.6733000. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Constructed in 1910, th( Knight House is located on two lots in a neighborhood characterized by a steeply wooded, rocky bluff that overlooks th< Spokane River and a dense evergreen forest. The neighborhood is marked by tree-lined streets and large lots with ai eclectic mix of residential homes built from the late 1880s to the 1970s. The Knight House reveals forms and detail: borrowed from the Prairie School, Colonial Revival style and Craftsman style, and is distinguished by a unusual hippec roof line that sweeps up over the curve of a centrally placed, second-floor window. The irregular roof line mimics th< undulating curvature of the ground, and is reminiscent of English thatch-roofed cottages or country summer estate: popular during the 19th-century English Arts and Crafts period. Immaculately maintained, the well-preserved Knigh House retains excellent exterior and interior integrity
- Specified form: 2.5 stories, hip roof, clapboard walls, eave 8.1 m, peak 11.3 m, features ['porch', 'dormers', 'chimney', 'arch', 'columns'].
- Footprint local 18.7x12.1 m, area 219 m2, bbox fill 0.97.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, dormers, chimney. Judge (same-agent) scores mean 4.0, footprint 4.87.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.12.

Verdict: PASS (mean 4.12, footprint fit 4.87); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
