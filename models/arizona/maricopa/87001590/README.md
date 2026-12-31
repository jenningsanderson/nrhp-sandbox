---
nrhp_ref: '87001590'
name: Wisdom House
state: arizona
county: maricopa
city: Wickenburg
address: 48 Kerkes
gers_id: 359228fb-575f-4491-9518-132227a2ba69
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.726498075
lat: 33.969398749999996
eave_height_m: 3.2
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001590
sculpt: sculpt.py
anchor:
  lon: -112.726498075
  lat: 33.969398749999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009ccafd697e2e5cc0a1a75c3c17fc4040b998558e7f2e5cc0956f6c2c17fc404030e35c797f2e5cc0e460db4713fc4040dd7470557e2e5cc0f098cb5713fc40409ccafd697e2e5cc0a1a75c3c17fc4040
  bbox:
  - -112.7265354
  - 33.9693384
  - -112.7264608
  - 33.9694591
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001590 — Wisdom House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Wisdom House c.1895 Sonoran Transitional adobe stucco, 1-story linear row, gable corrugated/sheet-metal roof boxed eaves ventilated gable ends, ridge parallel street, south facade front doors (double transom 3-panel), 1/1 double-hung flush windows, recessed doorways, each unit-cube door to street, fireplace middle transverse crosswall, shed addition rear, some windows infilled; form dims 20x20ft (row form in text).

## Match decision

Chosen GERS `359228fb-575f-4491-9518-132227a2ba69` v2, score 22.8, dist 17.2 m,
area 84.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Score22.8 dist17.2m nearest 84m2 (13.2x6.4m); modelled long adobe range + rear shed inside footprint, doors on long +v face (orientation inferred). identity_held.
Anchor = footprint ring vertex-mean (-112.726498075, 33.969398749999996), never the NRHP point [-112.72627435299995, 33.96933697600008].
Identity: identity_held nearest footprint, orientation inferred.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at -88.0°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): adobe-stucco tan wall colour encoded; recessed doorways with trim cheeks and transom strips. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.84, 0.74, 0.6, 1] (stucco), ROOF [0.66, 0.66, 0.64, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.2 m / total 5.5 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 87001590 Wisdom House

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3/3/2.5/2.5/2 = 2.60
Verdict: HELD
Largest discrepancy: identity_held nearest footprint at 17.2 m, score 22.8, orientation inferred; form dims 20x20 ft conflict with the linear-row model, wrong-building risk not resolved
footprintProblem: wrong-building

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: Sonoran Transitional adobe stucco linear row, gable corrugated-metal roof, boxed eaves, ventilated gable ends, ridge parallel to street, south front doors with transoms, 1/1 flush double-hung, recessed doorways, rear shed addition, some infilled windows. Model shows long gable range, three front doors, infill panel, gable ventilator discs, rear shed and chimney in sculpt.py; recessed doorways/transoms are not legible and orientation is inferred. Adobe stucco tan is lost: glTF 'wall' has no baseColorFactor and walls render pale beige/white; grey metal roof is correct.

## Regression / detail check
Doors/windows are regular with no overlap; ventilator discs and chimney are plausible silhouette details, no dormer/signage/spire invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: identity_held nearest footprint at 17.2 m, score 22.8, orientation inferred; form dims 20x20 ft conflict with linear-row model
footprintProblem: wrong-building

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Recessed doorways with trim cheeks and transom strips now legible; wall baseColorFactor [0.80,0.68,0.52] encoded and renders adobe-stucco tan (README palette lists [0.84,0.74,0.60], slightly paler — minor mismatch, tan reading correct) under grey corrugated gable. Ventilator discs, infill and rear shed retained.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
