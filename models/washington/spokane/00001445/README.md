---
nrhp_ref: '00001445'
nrhp_refs_all:
- '00001445'
name: Salvation Army Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 245 W. Main Ave.
gers_id: 855c9ba4-e9e2-4fc1-b961-09478948c299
status: finished
publishable: true
held_reason: null
lon: -117.4151967
lat: 47.6587275
eave_height_m: 9.0
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001445
quality:
  verdict: finished
  score: 4.09
  mean: 4.09
  footprint_fit: 4.55
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 4.55
    mean: 4.09
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 00001445 — Salvation Army Building

245 W. Main Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `855c9ba4-e9e2-4fc1-b961-09478948c299` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4151967, 47.6587275. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Summary Statement Located at the eastern edge of Spokane's central business district, the Salvation Army Building is the oldest existing structure built specifically as the headquarters for the Spokane Salvation Army. Erected in 1921, it is a three-story red brick building constructed of unreinforced masonry and is a fine example of the commercial/industrial idiom in downtown Spokane. The most significant character-defining features of the building include an original marquee suspended over the front entrance and a contiguous row of arched tripartite windows that dominate the north facade and west elevation as the windows wrap around the northwest comer of the building. The arched windows are unusual because they are located at street-level rather than on the top floor like other similar commercial blocks in Spokane. Wood carvings in the shape of a shield-a symbol of the Salvation Army-e
- Specified form: 3 stories, flat roof, brick walls, eave 9.0 m, peak 9.5 m, features ['tower', 'chimney', 'marquee', 'storefront', 'arch', 'columns'].
- Footprint local 43.5x15.6 m, area 601 m2, bbox fill 0.89.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple, marquee, storefront.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.97, footprint 4.55.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.09.

Verdict: PASS (mean 4.09, footprint fit 4.55); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
