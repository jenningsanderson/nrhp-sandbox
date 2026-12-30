---
nrhp_ref: '79002559'
nrhp_refs_all:
- '79002559'
name: Keller House
state: washington
county: Stevens
county_slug: stevens
city: Colville
address: 700 N. Wynne St.
gers_id: 669fed1d-e975-40ac-810e-80bca9f6f09e
status: finished
publishable: true
held_reason: null
lon: -117.9078193
lat: 48.550669
eave_height_m: 8.1
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002559.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002559.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002559
quality:
  verdict: finished
  score: 3.75
  mean: 3.75
  footprint_fit: 3.02
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 3.02
    mean: 3.75
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/stevens/index.yaml
---

# 79002559 — Keller House

700 N. Wynne St., Colville, Stevens County, Washington.

Status **finished**. GERS `669fed1d-e975-40ac-810e-80bca9f6f09e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.9078193, 48.5506690. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Rand, a leading architect of Spokane, it was constructed by a Colville contractor, D.H. The rest of the estate, not to be nominated, will be maintained in its natural state except for the proposed historical park in the southwest corner of the property, and the Stevens County Historical Museum which occupies a portion of the southeast corner of the property. The building has a,square floor plan and measures roughly forty by forty feet in its overall mass. The nailed balloon frame of native pine is covered on the exterior walls by clapboard with cedar shingles under the gables. The bungalow style is displayed in many elements throughout the house such as the medium-low pitched roof line, the large front porch and the string course between the stories.
- Specified form: 2.5 stories, gable_x roof, clapboard walls, eave 8.1 m, peak 11.3 m, features ['porch', 'dormers', 'chimney', 'columns', 'bay_window'].
- Footprint local 53.5x27.1 m, area 731 m2, bbox fill 0.50.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.63, footprint 3.02.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.75.

Verdict: PASS (mean 3.75, footprint fit 3.02); ships with quality noted.

## Gaps
- Footprint fill 0.50 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
