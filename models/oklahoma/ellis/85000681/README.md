---
nrhp_ref: '85000681'
name: Ellis County Courthouse
state: oklahoma
county: ellis
city: Arnett
address: Town Sq.
gers_id: 9200e93b-5354-4982-988a-c621fb51e9dd
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.77061983333334
lat: 36.13433058333333
eave_height_m: 11.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000681.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000681.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000681
sculpt: sculpt.py
anchor:
  lon: -99.77061983333334
  lat: 36.13433058333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001eea2dd450f158c011df89592f1142404869dbd550f158c005e9184630114240b93bc67050f158c02f68c647301142407e96427b50f158c0bbf660ad35114240c336983c54f158c05cc0159a35114240d55c6e3054f158c071e7c2482f1142401eea2dd450f158c011df89592f114240
  bbox:
  - -99.7707664
  - 36.1342555
  - -99.7705347
  - 36.1344506
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000681 — Ellis County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix candidate awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed)

Approx. square brick courthouse, running bond, 3ft concrete water table, original hip removed early-1930s when 3rd-floor jail added, plain stone cornice at old+new rooflines, identical Ionic porticos E+W with single unfluted columns on concrete porches/7 steps, triple elliptical-arch window above each entry (4/4 centre,2/2 sides,diamond toplight), hood-molds, keystone relieving arches, pilasters. Photo viewed: pedimented portico, ELLIS CO COURT HOUSE inscription (lettering not modelled).

## Match decision

Chosen GERS `9200e93b-5354-4982-988a-c621fb51e9dd` v4, score 36.2, dist 3.8 m,
area 432.6 m², sources Microsoft ML Buildings. Chosen 2nd candidate 9200e93b score36.2 dist3.8 area432.6 approx-square 20.8x21.0m matching nomination square plan; REJECTED nearer/larger 56ef6bc9 score37.8 area1236.2 61x27.7m south complex/annex - size/shape convergence wins over 1.6 score margin. Identity held pending judge.
Anchor = footprint ring vertex-mean (-99.77061983333334, 36.13433058333333), never the NRHP point (-99.77069602899996, 36.13422172000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.8×21.0 m block on footprint axes (u at 0°), roof/portico/wing massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, awnings/signage forms as documented; lettering/emblems not modelled.

Heights eave 11.0 m / total 11.6 m from nomination form and photo proportion.
Palette WALL [0.38, 0.2, 0.16, 1], ROOF [0.3, 0.29, 0.28, 1], ACCENT [0.18, 0.2, 0.23, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient for form; identity caveats above remain.

Stage 5 fix (judge HELD 3.1): E/W Ionic porticos rebuilt - concrete porch, stout columns (r0.42) with bases/capitals, architrave, inscription frieze zone (lettering not modelled), cornice, true outward pediment; documented 7 steps; triple elliptical-arch window as 4/4 centre + 2/2 side arches + diamond toplight disc; pilasters and hood-molds added E/W. Awaiting independent re-judge.
Regression check vs stage-3: no added complexity without nomination/photo evidence; massing, footprint, anchor, heights unchanged.

## Judge reviews

# Judge — 85000681 Ellis County Courthouse (independent, separate from sculptor)
Evidence: nomination Section 7 + photo in cache-ok1-3; candidate render viewed.
Scores: 3.5/3/3/3/3 = 3.1
Verdict: HELD
Largest discrepancy: E/W Ionic porticos are malformed — pediment/entablature geometry reads as a skewed triangular slab on thin columns, without the documented entablature/inscription zone, and the triple elliptical-arch window is a single simplified arch.
footprintProblem: none
Critique: Approx-square brick block, flat roof after hip removal/3rd-floor jail, water-table and old/new cornice bands, twin porticos with steps, and regular 3-storey fenestration match evidence in outline. Hood-molds, keystone relieving arches, pilasters, diamond toplight and 4/4+2/2 triple-window subdivision are missing; paired flanking windows in photo are simplified. Chosen square 20.8x21.0m footprint over larger south complex is defensible by shape, identity still flagged. Regression/detail: openings regular, no invented dormers/chimneys/signage lettering; portico silhouette is the defect to fix first.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: E/W portico pediment still reads as triangular slab on paired columns; triple elliptical-arch window/hood-molds weak and dark roof slab dominates
footprintProblem: none
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-3). Stouter columns with bases/capitals, architrave/frieze zone, steps and pilasters improved. Regression vs stage-3: openings regular, no invented dormers/chimneys/lettering.
