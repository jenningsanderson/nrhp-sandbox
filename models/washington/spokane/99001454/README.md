---
nrhp_ref: '99001454'
nrhp_refs_all:
- '99001454'
name: Corbet--Aspray House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 820 W. 7th Ave.
gers_id: 54871985-e5cf-42c6-9619-e810b6717b01
status: finished
publishable: true
held_reason: null
lon: -117.424122
lat: 47.6496723
eave_height_m: 8.1
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001454.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001454.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001454
quality:
  verdict: finished
  score: 4.07
  mean: 4.07
  footprint_fit: 4.75
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.75
    mean: 4.07
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 99001454 — Corbet--Aspray House

820 W. 7th Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `54871985-e5cf-42c6-9619-e810b6717b01` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4241220, 47.6496723. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Summary Statement Built in 1908, the well-preserved Corbet-Aspray House retains excellent integrity and is one of Spokane's finest examples of eclectic style architecture especially prevalent in America during the later part of the 19th century. A lighter brick belt course separating the first and second floors as well as deep shadows cast by widely overhanging eaves emphasize the home's strong horizontal lines indicative of Prairie style influence. Additional architectural prototypes are depicted or the exterior of the house including the use of decorative cornice brackets and front entry hood ornamentation characteristic of the Italian Renaissance style, and the use of rough-textured clinker brick veneer that is characteristic of the Craftsmar style. Constructed of the same basalt used in the street divider, th< perimeter of the Corbet-Aspray property is marked by a five to six foot-hi
- Specified form: 2.5 stories, hip roof, clapboard walls, eave 8.1 m, peak 11.3 m, features ['porch', 'dormers', 'chimney', 'balcony'].
- Footprint local 17.9x16.8 m, area 283 m2, bbox fill 0.94.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.95, footprint 4.75.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.07.

Verdict: PASS (mean 4.07, footprint fit 4.75); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
