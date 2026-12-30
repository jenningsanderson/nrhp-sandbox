---
nrhp_ref: '10001104'
nrhp_refs_all:
- '10001104'
name: Rogers, John R., High School
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1622 E Wellesley Ave
gers_id: 084752aa-e57f-45ae-af52-c1d52823d014
status: held
publishable: false
held_reason: Nomination photos not digitized; not photo-reviewed; Large/merged footprint
  16178 m2; matched building modelled, complex simplification flagged; Unseen elevations
  inferred plain; ornament simplified
lon: -117.3859802
lat: 47.699578
eave_height_m: 8.7
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001104
quality:
  verdict: held
  score: 3.28
  mean: 3.28
  footprint_fit: 2.43
  scores:
    massing: 3.55
    openings: 3.55
    features: 3.69
    materials: 3.2
    footprint: 2.43
    mean: 3.28
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 10001104 — Rogers, John R., High School

1622 E Wellesley Ave, Spokane, Spokane County, Washington.

Status **held** — held: Nomination photos not digitized; not photo-reviewed; Large/merged footprint 16178 m2; matched building modelled, complex simplification flagged; Unseen elevations inferred plain; ornament simplified. GERS `084752aa-e57f-45ae-af52-c1d52823d014` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3859802, 47.6995780. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET NPS Form 10-900a OMB No. 1024-0018 (Rev. 8-«6) United States Department of the Interior National Park Service National Register of Historic Places Continuation Sheet - John R. Landscaped grounds are limited to the front (north) and east sides of the original building, characterized by ievel lawns, wide concrete sidewalks, recent deciduous tree plantings, and modern light poles. The historic portion of Rogers High School is a brick and cast stone structure built onto a reinforced concrete superstructure. The architectural massing of the buiiding is largeiy institutionai, a solemn, geometrically-balanced edifice with symmetrical rows of large, multiple-pane windows. The foot-print of the historic Rogers building is a slightly irregular E-shaped structure.
- Specified form: 3 stories, flat roof, brick walls, eave 8.7 m, peak 9.2 m, features ['tower', 'chimney', 'balcony'].
- Footprint local 134.6x158.5 m, area 16178 m2, bbox fill 0.76.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.09, footprint 2.43.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.21.
6. Secondary elevations + frieze; re-judge mean 3.28, ships held with quality noted.
Verdict: HELD (mean 3.28, footprint fit 2.43); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Large/merged footprint 16178 m2; matched building modelled, complex simplification flagged
- Unseen elevations inferred plain; ornament simplified
