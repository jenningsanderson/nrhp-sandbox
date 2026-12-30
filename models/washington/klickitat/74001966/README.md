---
nrhp_ref: '74001966'
nrhp_refs_all:
- '74001966'
name: Maryhill
state: washington
county: Klickitat
county_slug: klickitat
city: Goldendale
address: SW of Goldendale on U.S. 197
gers_id: f88b49c6-6daf-4190-8e49-44cc0c5a15ed
status: finished
publishable: true
held_reason: null
lon: -120.8647438
lat: 45.6774931
eave_height_m: 10.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001966.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001966.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001966
quality:
  verdict: finished
  score: 3.98
  mean: 3.98
  footprint_fit: 4.3
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.3
    mean: 3.98
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/klickitat/index.yaml
---

# 74001966 — Maryhill

SW of Goldendale on U.S. 197, Goldendale, Klickitat County, Washington.

Status **finished**. GERS `f88b49c6-6daf-4190-8e49-44cc0c5a15ed` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.8647438, 45.6774931. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The museum is a moderately sized two and a half story building in a Renaissance Revival style with long approach ramps on the east and west leading to entrances on the second floor. The regularly placed second floor windows are tall and rectangular with entablatures; those above and below are fitted with iron grilles. A balustrade rests upon a pre- dominant cornice and two chimneys extend from a low roofed structure on the flat roof of the main building. The firm also designed the Tuckerman House, the Phillips Gallery, the Iraqi Embassy, the Museum of Natural History, Marine Barracks and Commandant's House (additions) and the Lothrop Mansion, all in the city of Washington. Rising about five feet above the surface of each terrace is a circular skylight about 25 feet in diameter; slit windows in the side provided light for interior spaces below although the windows have now been blocked.
- Specified form: 3 stories, flat roof, stucco walls, eave 10.2 m, peak 10.7 m, features ['tower', 'chimney', 'storefront', 'columns', 'special'].
- Footprint local 70.4x20.7 m, area 1200 m2, bbox fill 0.82.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple, storefront.
3. Materials + refinement: stucco texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.86, footprint 4.3.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.98.

Verdict: PASS (mean 3.98, footprint fit 4.3); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
