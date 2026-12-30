---
nrhp_ref: '10001045'
nrhp_refs_all:
- '10001045'
name: Muzzy--Shine House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1506 W Mission Ave
gers_id: 5c285d8b-fbb1-4f46-8a5d-59ddd0b1cad0
status: finished
publishable: true
held_reason: null
lon: -117.4344037
lat: 47.6719791
eave_height_m: 8.1
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001045.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001045.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001045
quality:
  verdict: finished
  score: 3.51
  mean: 3.51
  footprint_fit: 3.66
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.8
    materials: 3.2
    footprint: 3.66
    mean: 3.51
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 10001045 — Muzzy--Shine House

1506 W Mission Ave, Spokane, Spokane County, Washington.

Status **finished**. GERS `5c285d8b-fbb1-4f46-8a5d-59ddd0b1cad0` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4344037, 47.6719791. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET NPS Form 10-900a 0MB No. 1024-0018 (Rev. 8-86) United States Department of the interior National Park Service National Register of Historic Places Continuation Sheet - muzzy-shine house Spokane County, Washington Section number Page 1 of 7 NARRATIVE DESCRIPTION The Muzzy-Shine House built in 1889, is a high-style example of the Queen Anne tradition. With an imposing edifice of red brick and granite, the 2.5- story house is dominated by a steeply pitched cross-hip roof with front and side facing gables, multiple full- height bay windows, decorative bargeboards, brackets, overhangs, spindlework, and a covered wrap-around front porch. As a particularly prominent focal point of the house, a canted square bay dominates the southwest comer fa?ade and soars to a height of 35 feet, terminating at a steeply pitc
- Specified form: 2.5 stories, hip roof, brick walls, eave 8.1 m, peak 11.3 m, features ['porch', 'dormers', 'chimney', 'arch', 'bay_window'].
- Footprint local 14.2x17.2 m, area 163 m2, bbox fill 0.66.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: brick texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.39, footprint 3.66.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.51.

Verdict: PASS (mean 3.51, footprint fit 3.66); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Footprint fill 0.66 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
