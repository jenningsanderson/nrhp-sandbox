---
nrhp_ref: '97000493'
nrhp_refs_all:
- '97000493'
name: Everett High School
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 2400 Colby Ave.
gers_id: f7fac353-e8d0-48c9-a795-68081c6051b6
status: held
publishable: false
held_reason: 'Footprint fit 2.5: complex school footprint fill 0.66 with additions; ships held, quality noted.'
lon: -122.2093468
lat: 47.9852488
eave_height_m: 11.5
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000493
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: complex school footprint fill 0.66 with additions; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Complex/additions simplified to footprint polygon + hip over main rect; S7 sentence extract
    sparse on facade detail; photo-led; Interior/auditorium not modelled
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: central pavilion rhythm unreadable; added bay pilasters, classroom grid unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/97000493/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 97000493 — Everett High School

2400 Colby Ave., Everett, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `f7fac353-e8d0-48c9-a795-68081c6051b6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2093468, 47.9852488); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Large school complex (photo + S7 additions): multi-story masonry main block with hipped roof, central pavilion, regular classroom windows, later one-story west addition; footprint is complex A-building outline fill 0.66.

Photo status: Photos p.1 viewed: 3-4 story classical school left, hip roof/pavilion, flat addition right, street front.

Footprint: Overture 2026-12-16.0, 50.4 x 71.4 m UV plan, fill 0.66, area 2376 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: central pavilion rhythm unreadable; added bay pilasters, classroom grid unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.10.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: complex school footprint fill 0.66 with additions; ships held, quality noted.

## Gaps / inferred / unseen

- Complex/additions simplified to footprint polygon + hip over main rect
- S7 sentence extract sparse on facade detail; photo-led
- Interior/auditorium not modelled
