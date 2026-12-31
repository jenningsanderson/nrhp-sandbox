---
nrhp_ref: 76000132
name: George Rogers House
state: new-hampshire
county: rockingham
city: Portsmouth
address: 76 Northwest St.
gers_id: 2ee87c59-6021-4a22-8dbf-b5616ad35280
overture_version: 1
status: held
lon: -70.766195325
lat: 43.081672637
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000132
sculpt: sculpt.py
anchor:
  lon: -70.766195325
  lat: 43.081672637
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000061037d7d08b151c05e58480a768a4540fb37d49409b151c09f895528778a454089038d3e0bb151c054122395738a4540e3c4573b0ab151c09c960e8c728a45408404d6bb09b151c07259e086738a45408b99339108b151c0d724896f728a4540a30cb0ea07b151c036f977c7738a4540c0c3fefc08b151c01d273bec748a454061037d7d08b151c05e58480a768a4540
  bbox:
  - -70.7663113
  - 43.0816173
  - -70.7661082
  - 43.0817614
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-5): assumptive nearest 131.7m2 footprint
  18.5m, no name/address convergence, T-stem larger than documented porch left unmodelled
  (JUDGE, mean 3.20 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-5): assumptive nearest 131.7m2
    footprint 18.5m, no name/address convergence, T-stem larger than documented porch
    left unmodelled (JUDGE, mean 3.20 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000132 — George Rogers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Mid-19th-c. 2.5-story house, five bays long by two bays wide, hillside (back NW level with Northwest St, SE facade/SW banked with visible brick foundation/cellar windows), grey clapboards, high asphalt gable roof boxed cornice/returns, two brick chimneys offset on NW roof plane, central entrance sidelights/transom Tuscan pilasters/entablature, regular 2/2 sash, irregular back fenestration, 1-story open white porch offset left SW elevation flat roof four posts. Photo: light clapboard SE facade + NE gable end, tall gable.

## Match decision

assumptive identity_held: nearest 2ee87c59 131.7m2 dist18.5 score21.5, no name/address in footprint; size/orientation (14.7m 5-bay bar, SE facade) and sole candidate within 240m converge, but T stem SE is larger than documented SW porch - modelled as lower ell/porch projection and flagged. Next candidates >240m rejected.
Chosen GERS `2ee87c59-6021-4a22-8dbf-b5616ad35280` v1, score 21.5, dist 18.5 m, area 131.7 m².
Identity: assumptive identity_held (nearest <=25m).
Anchor = footprint ring vertex-mean (-70.766195325, 43.081672637), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at 55°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, dormers, portico/steps,
   balustrade/lantern as documented; lettering not modelled.
5. Fix round: solid ell replaced by documented open flat-roof porch on four posts, offset left, with rails; pilaster/entablature door surround with sidelights; accent set to brick so chimneys and foundation read brick (windows dark); irregular back fenestration. Footprint T-stem larger than the porch is left unmodelled and the assumptive match remains held/unverified. Awaiting re-judge.

Heights eave 6.8 m / total 10.2 m from nomination form/storeys and
photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged above.

## Judge reviews

# Judge review — 76000132 George Rogers House
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Documented open flat-roof porch is modelled as a solid walled ell and match is assumptive; verify identity, then rebuild porch as open posts/flat roof offset left
footprintProblem: unsure-match
Main block is plausible: 2.5-story grey clapboard, high gable, 5-bay front, two chimneys offset on NW roof plane, hillside foundation band.
Identity scrutiny: nearest unnamed footprint, score 21.5, T-stem larger than documented porch — unsure-match, footprint fit below bar.
Solid ell with windows/columns inside contradicts the 1-story open white porch (four posts, flat roof, offset left); pilaster/entablature door surround missing.
Foundation band is near-black rather than visible brick; back fenestration only partly irregular as documented.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Assumptive identity unverified and footprint T-stem, larger than the documented porch, is left unmodelled
footprintProblem: unsure-match
Solid ell is correctly replaced by the open flat-roof porch on four posts offset left, with pilaster/entablature surround, sidelights, brick chimneys/foundation and irregular back fenestration.
No regression vs stage 3; the house itself now reads as documented, improvement 2.60→3.20.
Held solely on identity/footprint: nearest unnamed footprint at score 21.5 cannot pass footprint fit.
