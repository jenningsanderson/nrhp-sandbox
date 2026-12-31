---
nrhp_ref: 89001995
name: US Post Office--Helper Main
state: utah
county: carbon
city: Helper
address: 45 S. Main
gers_id: ab3a228e-416b-43df-84b2-7e2fbcd6a89e
overture_version: 2
status: held
lon: -110.854240275
lat: 39.6865589375
eave_height_m: 5.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001995.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001995.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001995
anchor:
  lon: -110.854240275
  lat: 39.6865589375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c6dd205aabb65bc09dcab3dce3d74340ee7e7099aeb65bc0dfb941fee3d743403673edb0aeb65bc0f9275d9fded743400dd29d71abb65bc0b838cf7dded743403d563a69abb65bc03a3fc571e0d74340eaa2320faab65bc058868263e0d74340d9655309aab65bc08ddbc3b9e1d743402b195b63abb65bc0dad42fc7e1d74340c6dd205aabb65bc09dcab3dce3d74340
  bbox:
  - -110.8544123
  - 39.6864774
  - -110.8541282
  - 39.6866453
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 89001995 — US Post Office--Helper Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

One-story red-brick Helper Main Post Office on raised basement, flat symmetrical west facade, 5 flat-arched bays (2 window bays flanking centered entry), cast-concrete coping/sills/lintels, fluted pilasters + entablature framing double doors with 7-light transom, bronze lanterns, 9 concrete steps, flat tar roof. Photos pp.1-4 viewed.

## Match decision

Top candidate point-in score 90, 339.7 m2. Confident.
Anchor = footprint ring vertex-mean (-110.854240275, 39.6865589375), never the NRHP
point [-110.85424554899998, 39.68661168300008]. Footprint 339.7 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 5.4 m, total 5.8 m. Parapet 5.4/total 5.8 m (raised basement + 1 story) from photos; Overture height 4.38 m approx.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: symmetrical 5-bay west facade enlarged (2+entry+2 flat-arched), red brick, cast-concrete coping/sills/lintels, fluted pilasters/entablature enlarged, double doors+transom, lanterns, 9 steps. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 89001995 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Symmetrical 5-bay west facade, red brick and pilaster/entablature entry are not readable in the beige flat box.
footprintProblem: none

Fix instructions: Build 5 flat-arched bays (2+entry+2), red brick with cast-concrete coping/sills/lintels, fluted pilasters/entablature, double doors+7-light transom, lanterns and 9 steps.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Symmetrical 5-bay west facade and pilaster/entablature entry still do not read; flat slab box in beige, not red brick with cast-concrete trim.
footprintProblem: none
Regression check: Slightly improved vs stage-3 (darker window glass); no regression, facade fix did not land at readable scale.
