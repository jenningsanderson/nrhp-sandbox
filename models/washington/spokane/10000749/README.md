---
nrhp_ref: '10000749'
nrhp_refs_all:
- '10000749'
name: Spokane & Inland Empire Railroad Car Facility
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 800 E Spokane Falls Blvd.
gers_id: 365f087f-9a3d-4d9b-8800-9294a75eccce
status: held
publishable: false
held_reason: Nomination photos not digitized; not photo-reviewed; Large/merged footprint
  4403 m2; matched building modelled, complex simplification flagged; Unseen elevations
  inferred plain; ornament simplified
lon: -117.3972739
lat: 47.6605587
eave_height_m: 3.0
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000749
quality:
  verdict: held
  score: 3.49
  mean: 3.49
  footprint_fit: 3.22
  scores:
    massing: 3.55
    openings: 3.55
    features: 3.95
    materials: 3.2
    footprint: 3.22
    mean: 3.49
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 10000749 — Spokane & Inland Empire Railroad Car Facility

800 E Spokane Falls Blvd., Spokane, Spokane County, Washington.

Status **held** — held: Nomination photos not digitized; not photo-reviewed; Large/merged footprint 4403 m2; matched building modelled, complex simplification flagged; Unseen elevations inferred plain; ornament simplified. GERS `365f087f-9a3d-4d9b-8800-9294a75eccce` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3972739, 47.6605587. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) Summary The Spokane & Inland Empire Railroad Company (“SIERR”) played a pivotal role in advancing the western U.S. development of electric interurban and city railroads in the first decade of the twentieth century. The SIERR Repair Facility is apparently the “Inland Empire’s” largest and most substantial surviving historic resource from the electric railroad era. This facility is an architecturally significant building assemblage constructed on a prominent peninsula on the banks of the Spokane River, approximately one mile east of the downtown office and retail core of Spokane, Washington. The complex appears as one contiguous building but is essentially co
- Specified form: 1 stories, hip roof, brick walls, eave 3.0 m, peak 7.05 m, features ['porch', 'chimney', 'storefront', 'arch', 'columns'].
- Footprint local 90.3x62.5 m, area 4403 m2, bbox fill 0.78.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch, storefront.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.3, footprint 3.22.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.42.
6. Secondary elevations + frieze; re-judge mean 3.49, ships held with quality noted.
Verdict: HELD (mean 3.49, footprint fit 3.22); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Large/merged footprint 4403 m2; matched building modelled, complex simplification flagged
- Unseen elevations inferred plain; ornament simplified
