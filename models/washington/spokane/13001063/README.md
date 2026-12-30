---
nrhp_ref: '13001063'
nrhp_refs_all:
- '13001063'
name: Hill--Hilscher House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1638 S. Cedar St.
gers_id: fe7eea61-6e7e-4ff3-ad99-dd09ffa59e6e
status: finished
publishable: true
held_reason: null
lon: -117.4327213
lat: 47.6410034
eave_height_m: 8.1
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001063
quality:
  verdict: finished
  score: 3.68
  mean: 3.68
  footprint_fit: 4.63
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.67
    materials: 3.2
    footprint: 4.63
    mean: 3.68
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 13001063 — Hill--Hilscher House

1638 S. Cedar St., Spokane, Spokane County, Washington.

Status **finished**. GERS `fe7eea61-6e7e-4ff3-ad99-dd09ffa59e6e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4327213, 47.6410034. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features. NARRATIVE DESCRIPTION Summary Paragraph Built in 1909, the Hill-Hilscher House is a prominent example of the American Foursquare type embellished in the Colonial Revival style. The home's American Foursquare features include a box-like footprint and form, formal massing, low pitched hip roof, and widely overhanging boxed eaves. Colonial Revival style-elements are manifested as embellishments reflected in a formal appearance, symmetrically balanced fenestration patterns, a wide covered front porch, an accentuated center front entrance with a large front door and flanking sidelights, narrow-width horizontal wood clapboard siding, cornice/frieze/water table cour
- Specified form: 2.5 stories, hip roof, clapboard walls, eave 8.1 m, peak 11.3 m, features ['porch', 'dormers', 'chimney', 'bay_window'].
- Footprint local 17.3x11.1 m, area 175 m2, bbox fill 0.91.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.56, footprint 4.63.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.68.

Verdict: PASS (mean 3.68, footprint fit 4.63); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
