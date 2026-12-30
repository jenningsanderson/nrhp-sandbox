---
nrhp_ref: '100004787'
nrhp_refs_all:
- '100004787'
name: Bleeker, Harry and Catherine, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1707 North West Point Rd.
gers_id: b6a08cba-ef62-4e26-b52b-b20b166795b9
status: finished
publishable: true
held_reason: null
lon: -117.4464808
lat: 47.6730891
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004787.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004787.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004787
quality:
  verdict: finished
  score: 3.61
  mean: 3.61
  footprint_fit: 4.55
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.41
    materials: 3.2
    footprint: 4.55
    mean: 3.61
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100004787 — Bleeker, Harry and Catherine, House

1707 North West Point Rd., Spokane, Spokane County, Washington.

Status **finished**. GERS `b6a08cba-ef62-4e26-b52b-b20b166795b9` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4464808, 47.6730891. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features. NARRATIVE DESCRIPTION Summary Statement Built in 1909, the Bleecker House is a fine example of the Dutch Colonial Revival type with Craftsman influence. The home is a large two-story dwelling with a medium pitched side gable roof, which is prominently flared with widely overhanging eaves, tongue-in-groove wood soffits, and wood modillions. The house has a symmetrical façade with symmetrical fenestration patterns, operational louvered wood window shutters, a combination of original multi-paned casement and double-hung wood-sash windows, and a covered partial- width center front porch.
- Specified form: 2 stories, gable_x roof, stone walls, eave 6.6 m, peak 10.0 m, features ['porch', 'chimney'].
- Footprint local 23.6x10.9 m, area 227 m2, bbox fill 0.89.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stone texture, foundation, chimney. Judge (same-agent) scores mean 3.49, footprint 4.55.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.61.

Verdict: PASS (mean 3.61, footprint fit 4.55); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
