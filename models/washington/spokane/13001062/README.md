---
nrhp_ref: '13001062'
nrhp_refs_all:
- '13001062'
name: Germond Block
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 830 W. Sprague Ave.
gers_id: 2178ad19-02ef-4150-827e-d27bdc8eafd7
status: finished
publishable: true
held_reason: null
lon: -117.4255916
lat: 47.659486
eave_height_m: 13.91
total_height_m: 14.41
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001062
quality:
  verdict: finished
  score: 3.62
  mean: 3.62
  footprint_fit: 4.46
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.54
    materials: 3.2
    footprint: 4.46
    mean: 3.62
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 13001062 — Germond Block

830 W. Sprague Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `2178ad19-02ef-4150-827e-d27bdc8eafd7` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4255916, 47.6594860. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features. NARRATIVE DESCRIPTION Summary Statement Built in 1890, the Germond Block is a four story brick masonry construction commercial block located in the center of downtown Spokane, Washington. Sited on the corner of a busy intersection in the city's Arts & Entertainment District, the Germond Block is visually prominent due to its multi-story height, central downtown core location, and busy downtown corner intersection site. The building is a fine example of the Romanesque Revival style, and is distinguished by decorative brick masonry embellishment emphasized by a series of brick arches, a brick arcade, and continuous brick archivolt and impost designs on the buil
- Specified form: 4 stories, flat roof, brick walls, eave 13.91 m, peak 14.41 m, features ['storefront', 'arch', 'columns'].
- Footprint local 55.0x58.4 m, area 2778 m2, bbox fill 0.86.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 4 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.5, footprint 4.46.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.62.

Verdict: PASS (mean 3.62, footprint fit 4.46); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
