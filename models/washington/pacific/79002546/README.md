---
nrhp_ref: '79002546'
nrhp_refs_all:
- '79002546'
name: Klipsan Beach Life Saving Station
state: washington
county: Pacific
county_slug: pacific
city: Klipsan Beach
address: WA 103
gers_id: 2465d816-6662-4a25-b2e7-faedf6355168
status: finished
publishable: true
held_reason: null
lon: -124.0532305
lat: 46.4647067
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002546.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002546.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002546
quality:
  verdict: finished
  score: 4.15
  mean: 4.15
  footprint_fit: 4.87
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 4.87
    mean: 4.15
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pacific/index.yaml
---

# 79002546 — Klipsan Beach Life Saving Station

WA 103, Klipsan Beach, Pacific County, Washington.

Status **finished**. GERS `2465d816-6662-4a25-b2e7-faedf6355168` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -124.0532305, 46.4647067. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Historically the eastern boundary was the Ilwaco Railroad and Navigation Company right-of-way (1889-1930), and the western boundary was the primary beach dune. The beach dune was breached for boathouse access to the Pacific Ocean when the compound was first built. Seven of the structures are historically linked to the operation of the station between 1891 and 1947. Two were built by the Life Saving Service in 1891 and five were built by its successors the Coast Guard and Navy between 1921 and 1931. The two remaining buildings were built by private owners in the early 1970's.
- Specified form: 2 stories, hip roof, brick walls, eave 6.0 m, peak 9.2 m, features ['porch', 'tower', 'cupola', 'dormers', 'chimney', 'balcony'].
- Footprint local 12.6x17.0 m, area 207 m2, bbox fill 0.97.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch, tower/steeple.
3. Materials + refinement: brick texture, foundation, dormers, chimney. Judge (same-agent) scores mean 4.03, footprint 4.87.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.15.

Verdict: PASS (mean 4.15, footprint fit 4.87); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
