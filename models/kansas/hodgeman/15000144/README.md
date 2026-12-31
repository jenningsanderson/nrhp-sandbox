---
nrhp_ref: '15000144'
name: St. Mary's Catholic Church
state: kansas
county: hodgeman
city: Kinsley
address: 14920 SE. 232 Rd.
gers_id: 8871dcb9-9bb5-43c5-bef6-de1488ffc9e4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; assumptive dist27.9 score12.1
lon: -99.6422041
lat: 37.984936675
eave_height_m: 5.9
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000144
sculpt: sculpt.py
anchor:
  lon: -99.6422041
  lat: 37.984936675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c47d3f9017e958c0e474482014fe424039b69e211ce958c0cc608c4814fe4240f2ef332e1ce958c06fac7aaf10fe42407db7d49c17e958c0f200608610fe4240c47d3f9017e958c0e474482014fe4240
  bbox:
  - -99.642345
  - 37.9848793
  - -99.6420632
  - 37.984994
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; assumptive dist27.9 score12.1
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000144 — St. Mary's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1904, rebuilt 1928 after fire; smooth-cut limestone Gothic Revival, west front, red clay tile gable-front roof, central projecting tower with double door+Gothic transom, round stained-glass window above, square stone belfry with Gothic louvered vents + metal steeple/crucifix (photo: copper-orange spire), quoin-like rough stones, one Gothic window each side of tower under angled parapet, five Gothic stained-glass windows each north/south, east rear two doors + round window, cellar door south rear. Text-embedded Photos 1-7 viewed; Photos PDF is placeholder.

## Match decision

Chosen 8871dcb9 298.6m2 24.5x12.1m E-W nave, dist27.9 score12.1; only church-scale footprint, second candidate 131.4m2 south is school/hall per nomination setting. Point offset north of building. identity_held: assumptive (dist>25m, score<34) but isolated rural site + size/orientation convergence.
Chosen GERS `8871dcb9-9bb5-43c5-bef6-de1488ffc9e4` v4, score 12.1, dist 27.9 m,
area 298.6 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-99.6422041, 37.984936675), never the NRHP point [-99.64226799999994, 37.98524400000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted block U -12.24..12.24 × V -6.08..6.09 m (u at -1.3°), roof/tower per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands, chimneys, porch/tower/steps/signage bands as documented; lettering not modelled.

Heights eave 5.9 m / total 16.4 m from nomination/photo proportion.
Palette wall [0.76, 0.68, 0.53, 1], roof [0.55, 0.22, 0.16, 1], accent [0.25, 0.3, 0.45, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (photo PDF placeholder noted where applicable).

## Judge reviews

# Judge — 15000144 St. Mary's Catholic Church (independent judge, stage-3 candidate)

Scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: The chimney at the east end floats detached above the north roof slope (base 7.8 m where the roof surface is ~6.5 m) and is in the wrong place — the photo chimney is small and near the west/tower end; remove it or seat it on the slope there.
footprintProblem: none

Evidence checked: Section 7 (smooth-cut limestone Gothic Revival, west front, red clay tile gable-front roof, central projecting tower with double door/Gothic transom, round stained-glass window, square stone belfry with Gothic louvered vents, metal steeple/crucifix, quoin-like stones, one Gothic window each side of tower under angled parapet, five Gothic windows each north/south, east rear two doors + round window) and text-embedded Photos 1-7 (west front, copper-orange spire over a narrower stepped belfry, dark nave roof); render of candidate.gltf.

Critique: Nave massing, five-window north/south rhythm, Gothic openings, round windows, rear doors and crucifix are correctly coded and regular. But the tower is a single full-width shaft to the spire: the photo belfry steps in narrower above the tower base, and the angled west parapet walls flanking the tower (a signature silhouette element) are missing — the west wall is flat to the eave under a plain gable overhang. The tower also projects 1.3 m west of a full-length rectangular nave, so total length exceeds the footprint rectangle that presumably already includes the tower. Materials conflate the two roofs: nave roof and spire share one red-brown, whereas photos show a dark nave roof and a distinct copper-orange spire; limestone tone is plausible. Identity/footprint remain assumptive (27.9 m, score 12.1) though size/orientation convergence on an isolated site is reasonable, hence footprint fit 3 not higher.

Regression/detail check: Openings are regular Gothic rhythm with no irregular overlap; silhouette check — crucifix (not finial/statue) present, spire is a pyramid rather than the photo's narrower metal steeple, no dormers/signage invented. The floating chimney is complexity without correct evidence and must be fixed first.

## Re-judge (independent, did not sculpt/fix) — stage-5 absent, candidate = stage-3

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Floating detached chimney at the east end above the north roof slope (photo chimney is small, near the west/tower end); tower also lacks the stepped-in belfry and angled west parapet walls, and projects beyond the footprint rectangle.
footprintProblem: none

NOTE: no rounds/stage-5.gltf existed and candidate.gltf was byte-identical to rounds/stage-3.gltf at re-judge time (2026-12-31 ~21:18 UTC, checked repeatedly from 21:04 UTC); no stage-5 fix had landed, so this Final verdict re-judges the unchanged stage-3 candidate as-is. If a fix lands later it needs a fresh re-judge superseding this section.

Render + Section 7/text-embedded photos cache-ks2-0. Nave massing, five Gothic windows per side, round windows, rear doors, crucifix regular and correct; single full-width tower shaft with broad pyramid spire vs narrower stepped belfry/metal steeple; nave roof and spire share red-brown vs dark nave roof + copper-orange spire in photos; assumptive identity (27.9 m, score 12.1) caps footprint at 3. Regression/detail: openings regular, crucifix not finial/statue, no dormers/signage invented; floating chimney is unevidenced complexity.
