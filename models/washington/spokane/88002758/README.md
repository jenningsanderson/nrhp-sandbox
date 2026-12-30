---
nrhp_ref: '88002758'
nrhp_refs_all:
- '88002758'
name: Clemmer Theater
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 901 Sprague Ave.
gers_id: bf01409b-63f9-4b35-a0b8-9e3e5c63f6b2
status: finished
publishable: true
held_reason: null
lon: -117.42539
lat: 47.6569805
eave_height_m: 13.6
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002758.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002758.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002758
quality:
  verdict: finished
  score: 4.12
  mean: 4.12
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 5.0
    mean: 4.12
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 88002758 — Clemmer Theater

W. 901 Sprague Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `bf01409b-63f9-4b35-a0b8-9e3e5c63f6b2` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4253900, 47.6569805. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Houghton, the building was constructed in 1914-15 and contains one of the earliest deluxe theaters in the West designed expressly for the showing of motion pictures. Situated on a corner lot, the three-story Commercial Style building has two major street elevations that are characterized by glazed cream brick facing and the judicious use of classical decorative elements of glazed terra cotta. The upper stories, including wood frame windows, retain their historical appearance. At street level, some original storefronts remain, although all those on the east side were removed in a 1975 remodelling. Original ornamental plasterwork and landscapes painted on canvas wall surfaces have been restored.
- Specified form: 4 stories, flat roof, brick walls, eave 13.6 m, peak 14.1 m, features ['balcony', 'marquee', 'storefront', 'columns', 'special'].
- Footprint local 30.7x25.1 m, area 770 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 4 stories).
2. Identity: regular front/side openings, door/steps, marquee, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 4.0, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.12.

Verdict: PASS (mean 4.12, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
