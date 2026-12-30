---
nrhp_ref: '10001019'
nrhp_refs_all:
- '10001019'
name: Piollet, Victor & Jean, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 606 W 16th Ave
gers_id: bc622836-38d4-4ab4-b5dc-ea14891d7158
status: finished
publishable: true
held_reason: null
lon: -117.4214254
lat: 47.6430362
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001019
quality:
  verdict: finished
  score: 3.5
  mean: 3.5
  footprint_fit: 3.85
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.54
    materials: 3.2
    footprint: 3.85
    mean: 3.5
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 10001019 — Piollet, Victor & Jean, House

606 W 16th Ave, Spokane, Spokane County, Washington.

Status **finished**. GERS `bc622836-38d4-4ab4-b5dc-ea14891d7158` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4214254, 47.6430362. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET NPS Form 10-900a 0MB No. 1024-0018 (Rev. 8-86) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet - PIOLLET, VICTOR & JEAN, HOUSE Spokane County, Washington Section number Page 1 of 7 NARRA TIVE DESCRIPTION Built in 1923 and located in the South Side Cable Addition, a prominent historic South Hill neighborhood in Spokane, Washington, the Victor & Jean Piollet House and Garage are an eclectic expression of the Colonial Revival style. Colonial Revival-style elements are expressed in the home’s two-story rectangular form with an attached single-story side wing, low-pitched hip roof, symmetrical fa9ade design and fenestration patterns, formal center front entrance with arched pediment, wood pediment brackets, and multi-paned casement window
- Specified form: 2 stories, hip roof, clapboard walls, eave 6.6 m, peak 9.8 m, features ['porch', 'chimney', 'bay_window'].
- Footprint local 24.9x23.5 m, area 419 m2, bbox fill 0.71.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, chimney. Judge (same-agent) scores mean 3.38, footprint 3.85.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.5.

Verdict: PASS (mean 3.5, footprint fit 3.85); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Footprint fill 0.71 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
