---
nrhp_ref: '100004960'
nrhp_refs_all:
- '100004960'
name: Columbia Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 107 South Howard St.
gers_id: 193091b5-e69a-4a53-ada4-24f89e3a97ed
status: held
publishable: false
held_reason: "Nomination text not digitized; form inferred from footprint/Overture/name\
  \ \u2014 text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen\
  \ elevations inferred plain; ornament simplified"
lon: -117.4206832
lat: 47.6563968
eave_height_m: 20.4
total_height_m: 20.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004960.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004960.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004960
quality:
  verdict: held
  score: 3.35
  mean: 3.35
  footprint_fit: 5.0
  scores:
    massing: 3.0
    openings: 3.1
    features: 2.95
    materials: 2.7
    footprint: 5.0
    mean: 3.35
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100004960 — Columbia Building

107 South Howard St., Spokane, Spokane County, Washington.

Status **held** — held: Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen elevations inferred plain; ornament simplified. GERS `193091b5-e69a-4a53-ada4-24f89e3a97ed` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4206832, 47.6563968. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Nomination Text PDF not digitized (NPS placeholder); labelled, form from footprint/Overture/name.
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: 
- Specified form: 6.0 stories, flat roof, brick walls, eave 20.4 m, peak 20.9 m, features [].
- Footprint local 30.6x24.5 m, area 749 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 6.0 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.16, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.28.
6. Secondary elevations + frieze; re-judge mean 3.35, ships held with quality noted.
Verdict: HELD (mean 3.35, footprint fit 5.0); ships with quality noted.

## Gaps
- Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
