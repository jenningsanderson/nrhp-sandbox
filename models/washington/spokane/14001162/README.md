---
nrhp_ref: '14001162'
nrhp_refs_all:
- '14001162'
name: Levesque-Majer House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1708 S. Maple Blvd.
gers_id: 9b29f2bc-3716-4294-93b9-9b9d1f22aaa3
status: finished
publishable: true
held_reason: null
lon: -117.4344511
lat: 47.6387457
eave_height_m: 5.1
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001162
quality:
  verdict: finished
  score: 3.64
  mean: 3.64
  footprint_fit: 4.68
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.41
    materials: 3.2
    footprint: 4.68
    mean: 3.64
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 14001162 — Levesque-Majer House

1708 S. Maple Blvd., Spokane, Spokane County, Washington.

Status **finished**. GERS `9b29f2bc-3716-4294-93b9-9b9d1f22aaa3` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4344511, 47.6387457. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features.) NARRATIVE DESCRIPTION Summary Paragraph Built in 1913, the Levesque-Majer House is a intact example of a Craftsman bungalow as interpreted and popularized by architects and builders in Pasadena, California in the early 1900s. With a wide panoramic view, the property was constructed on the ridge crest of a high bluff on Spokane, Washington’s South Hill in the Cannon Hill Addition, one of the city’s architecturally prominent residential neighborhoods. Displaying distinctive features rarely found on Craftsman-style homes in Spokane, the house has a ground-hugging “airplane” bungalow form, exposed structural members, Japanese-inspired joinery, a broad low-pitch
- Specified form: 1.5 stories, hip roof, clapboard walls, eave 5.1 m, peak 8.3 m, features ['porch', 'chimney'].
- Footprint local 18.2x13.3 m, area 223 m2, bbox fill 0.92.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.52, footprint 4.68.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.64.

Verdict: PASS (mean 3.64, footprint fit 4.68); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
