---
nrhp_ref: '13000999'
nrhp_refs_all:
- '13000999'
name: Garland Theater
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 924 W. Garland Ave.
gers_id: ebd761f6-8ad5-4a77-a6fa-e03379437526
status: held
publishable: false
held_reason: Nomination photos not digitized; not photo-reviewed; Footprint fill 0.42
  in local bbox; roof over bbox, recesses/courts simplified; Unseen elevations inferred
  plain; ornament simplified
lon: -117.4254333
lat: 47.6937812
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000999.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000999.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000999
quality:
  verdict: held
  score: 3.38
  mean: 3.38
  footprint_fit: 2.66
  scores:
    massing: 3.55
    openings: 3.55
    features: 3.95
    materials: 3.2
    footprint: 2.66
    mean: 3.38
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 13000999 — Garland Theater

924 W. Garland Ave., Spokane, Spokane County, Washington.

Status **held** — held: Nomination photos not digitized; not photo-reviewed; Footprint fill 0.42 in local bbox; roof over bbox, recesses/courts simplified; Unseen elevations inferred plain; ornament simplified. GERS `ebd761f6-8ad5-4a77-a6fa-e03379437526` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4254333, 47.6937812. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET I GARLAND THEATER I SPOKANE COUNTY ' WA I Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ENTERTAINMENT /RECREATION X A Property is associated with events that have ARCHITECTURE made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical References Bibliography (Cite the books, articles, and other sources used in preparing this form.) SEE CONTINUATION SHEET Previous documentation on file (NPS): Primary location of additional data: . _ _ preliminary determination of individual listing Stat
- Specified form: 2 stories, flat roof, brick walls, eave 6.0 m, peak 6.5 m, features ['tower', 'chimney', 'balcony', 'marquee', 'storefront', 'special'].
- Footprint local 59.0x52.0 m, area 1276 m2, bbox fill 0.42.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple, marquee, storefront.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.19, footprint 2.66.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.31.
6. Secondary elevations + frieze; re-judge mean 3.38, ships held with quality noted.
Verdict: HELD (mean 3.38, footprint fit 2.66); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Footprint fill 0.42 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
