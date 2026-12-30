---
nrhp_ref: '13001031'
nrhp_refs_all:
- '13001031'
name: Bauer, Harvey and Mary, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 420 W. 22nd St.
gers_id: caed40bb-9006-4377-a8d2-bec044c35b0e
status: finished
publishable: true
held_reason: null
lon: -117.4245056
lat: 47.657651
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001031
quality:
  verdict: finished
  score: 3.72
  mean: 3.72
  footprint_fit: 4.96
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.54
    materials: 3.2
    footprint: 4.96
    mean: 3.72
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 13001031 — Bauer, Harvey and Mary, House

420 W. 22nd St., Spokane, Spokane County, Washington.

Status **finished**. GERS `caed40bb-9006-4377-a8d2-bec044c35b0e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4245056, 47.6576510. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features. Summary Statement Constructed in 1914 and located in an architecturally prominent residential neighborhood in the southwest quadrant of Spokane, Washington, the Harvey & Mary Bauer House is a quintessential example of the Craftsman style bungalow. Details include the home's low-slung ground-hugging appearance and horizontal orientation, a low pitched roof, widely overhanging eaves, exposed rafters/structural members, mortise-and- tenon joinery, original windows , and a low-pitched partial-width covered front porch. The Craftsman tradition's "back-to-nature" organic expression is particularly achieved in the home's stained wood shingles, painted wood trim, and
- Specified form: 2.0 stories, gable_x roof, clapboard walls, eave 6.6 m, peak 10.0 m, features ['porch', 'chimney', 'columns'].
- Footprint local 25.4x15.5 m, area 389 m2, bbox fill 0.99.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2.0 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, chimney. Judge (same-agent) scores mean 3.6, footprint 4.96.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.72.

Verdict: PASS (mean 3.72, footprint fit 4.96); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
