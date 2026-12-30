---
nrhp_ref: '86001521'
nrhp_refs_all:
- '86001521'
name: Benewah Milk Bottle
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: S. 321 Cedar
gers_id: 2646b8f5-5ead-4ed3-9358-3fda74915eac
status: held
publishable: false
held_reason: Footprint fill 0.45 in local bbox; roof over bbox, recesses/courts simplified;
  Unseen elevations inferred plain; ornament simplified
lon: -117.4321289
lat: 47.6527529
eave_height_m: 10.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001521
quality:
  verdict: held
  score: 3.64
  mean: 3.64
  footprint_fit: 2.79
  scores:
    massing: 3.8
    openings: 4.0
    features: 3.91
    materials: 3.7
    footprint: 2.79
    mean: 3.64
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 86001521 — Benewah Milk Bottle

S. 321 Cedar, Spokane, Spokane County, Washington.

Status **held** — held: Footprint fill 0.45 in local bbox; roof over bbox, recesses/courts simplified; Unseen elevations inferred plain; ornament simplified. GERS `2646b8f5-5ead-4ed3-9358-3fda74915eac` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4321289, 47.6527529. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Thirty-eight feet tall and fifteen feet in diameter at its base, with a rear appendage for a refrigeration unit and storage, the bottle was used as a retail outlet by the Benewah Dairy firm. Completed in 1935, this contoured wood frame structure is built in the shape of a milk bottle. The neck and cap are covered with sheet metal over a wood frame. The three pane leaded windows are placed symmet- rically on either side of a wooden framed door. The interior is specially designed with counter and case fixtures, indirect lighting, curving leaded windows and terrazzo floor all incorporated into the finished building.
- Specified form: 3 stories, cone roof, stucco walls, eave 10.2 m, peak 14.4 m, features ['dome', 'storefront', 'special'].
- Footprint local 30.6x17.4 m, area 238 m2, bbox fill 0.45.

## Stages / judge summary
1. Footprint lock + massing (cone roof, 3 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: stucco texture, foundation. Judge (same-agent) scores mean 3.45, footprint 2.79.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.57.
6. Secondary elevations + frieze; re-judge mean 3.64, ships held with quality noted.
Verdict: HELD (mean 3.64, footprint fit 2.79); ships with quality noted.

## Gaps
- Footprint fill 0.45 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
