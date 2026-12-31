---
nrhp_ref: '85002721'
name: Clifton Plantation House
state: mississippi
county: holmes
city: Howard
address: Off MS 12
gers_id: 50d385a1-4bc4-4094-9f08-c085675a6f5e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.18412672
lat: 33.13222927
eave_height_m: 4.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002721.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002721.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002721
sculpt: sculpt.py
anchor:
  lon: -90.18412672
  lat: 33.13222927
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000005f86ef3c68b56c08c208436ef9040403f77ddb6ca8b56c084e11236f2904040afcdc64acc8b56c07ba75da7ec904040db300a82c78b56c0534ec5d7e89040409ab745f4c68b56c06a1492ccea9040406a7528f9c78b56c099ac9b9ceb90404005f86ef3c68b56c08c208436ef904040
  bbox:
  - -90.184344
  - 33.1321058
  - -90.184018
  - 33.1323917
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002721 — Clifton Plantation House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

C.1850 1.5-story frame Greek Revival plantation house on brick piers, low pyramidal roof, three-sided undercut gallery, gabled dormers on all elevations, five-bay facade with paired 6/6 windows either side of central double-leaf entry with transom/sidelights, eight boxed battered gallery pillars front and four each side, rear kitchen/bath additions.

## Match decision

Chosen GERS `50d385a1-4bc4-4094-9f08-c085675a6f5e` v4, score None, dist None m,
area 541.5 m², sources Microsoft ML Buildings. Nearest footprint 50.7m E, 541.5m2, 30.2x20.9m, omitted from top-score candidates; large outline consistent with house plus three-sided gallery and rear additions. 384.1m2 footprint 67.9m SE rejected as farther. Assumptive identity and merged gallery/additions flagged.
Anchor = footprint ring vertex-mean (-90.18412672, 33.13222927), never the NRHP point
(-90.18488997499998, 33.13219517700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.2×20.9 m frame (u at -22°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.9 m / total 8.6 m from nomination/photo
proportion. Held/identity flags: assumptive identity (nearest 50.7m); gallery/additions merged in footprint. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Undercut gallery given pitched shed roofs and an entablature on all three sides tying the pillars to the pyramid roof; pillars rebuilt as battered boxed pillars (eight front, four each side); dormers enlarged, correctly oriented and added on all elevations; front windows paired with shutters. Regression/detail: five-bay rhythm retained, floating-column read removed. Merged/assumptive footprint still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Clifton Plantation House (85002721)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 2

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
footprintProblem: merged

Largest discrepancy: Three-sided undercut gallery has columns but no gallery roof/entablature, so pillars float to the pyramid roof; dormers are tiny and sit awkwardly on the slope.

## Evidence comparison

C.1850 1.5-story frame Greek Revival, low pyramidal roof, dormers all elevations, five-bay facade, eight front battered pillars, rear additions; model has pyramid, dormers, pillar counts and palette, footprint oversize/merged with gallery/additions.

## Specific fix instructions

1. Add undercut gallery roof/entablature tying pillars to main roof at documented height.
2. Enlarge dormers on all elevations, batter the pillars, paired 6/6 with shutters if documented.

## Regression / detail pass

Window rhythm regular; floating columns are a construction-read error.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Undercut gallery now has pitched shed roofs and entablature on three sides tying battered boxed pillars (eight front, four each side) to the pyramid roof; dormers enlarged on all elevations, paired front windows with shutters, five-bay rhythm retained. Roof/gallery mass still sprawls beyond a defensible footprint.

Scores (footprint/massing/openings/materials/detail): 2/3/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Oversize merged footprint (541.5 m2, gallery/additions) and assumptive identity (50.7 m).
footprintProblem: merged
