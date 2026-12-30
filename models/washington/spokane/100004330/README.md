---
nrhp_ref: '100004330'
nrhp_refs_all:
- '100004330'
name: McMillen-Dyar House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 526 E 12th Ave.
gers_id: 6b34a8c2-b952-47a8-9f6f-e522cfb01fc6
status: finished
publishable: true
held_reason: null
lon: -117.402994
lat: 47.6439682
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004330
quality:
  verdict: finished
  score: 3.67
  mean: 3.67
  footprint_fit: 4.6
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.67
    materials: 3.2
    footprint: 4.6
    mean: 3.67
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100004330 — McMillen-Dyar House

526 E 12th Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `6b34a8c2-b952-47a8-9f6f-e522cfb01fc6` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4029940, 47.6439682. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) Site: The McMillen-Dyar House is located on the northern edge of Spokane's Rockwood Historic District. Constructed in 1912, the home is situated on the city's lower south hill between Sherman and Sheridan Streets on the edge of the previously listed Rockwood Historic District. Original to the site, a rock retaining wall constructed of native basalt, elevates the property above street level approximately five feet. The neighborhood contains numerous distinctive homes built shortly after the turn of the century.
- Specified form: 2 stories, hip roof, shingle walls, eave 6.6 m, peak 9.8 m, features ['porch', 'chimney', 'columns', 'bay_window'].
- Footprint local 14.0x12.8 m, area 162 m2, bbox fill 0.90.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: shingle texture, foundation, chimney. Judge (same-agent) scores mean 3.55, footprint 4.6.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.67.

Verdict: PASS (mean 3.67, footprint fit 4.6); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
