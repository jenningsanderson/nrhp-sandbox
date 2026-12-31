---
nrhp_ref: '86001589'
name: Shride House
state: arizona
county: maricopa
city: Wickenburg
address: 57 Tegner
gers_id: c4f63650-1b81-4e2b-aaa3-caa41a27b190
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.7291589
lat: 33.968431975
eave_height_m: 3.3
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001589.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001589.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001589
sculpt: sculpt.py
anchor:
  lon: -112.7291589
  lat: 33.968431975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c7873485a92e5cc0bdfb8804f8fb404090c4268dac2e5cc083797e07f5fb4040d81a0060ab2e5cc0a7cb6262f3fb40402daf01b6a82e5cc041cc6fe2f5fb4040c7873485a92e5cc0bdfb8804f8fb4040
  bbox:
  - -112.7292817
  - 33.968365
  - -112.7290473
  - 33.9685064
publishable: false
footprint_problem: too-small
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

# 86001589 — Shride House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Shride House Bungalow 48x45ft, adobe stuccoed, gable asphalt shingle exposed rafters, 1/1 wood double-hung, offset-right entry, wraparound screened veranda, pergola on side elevation, wood-piling foundation; photo shows wide front gable and screened veranda.

## Match decision

Chosen GERS `c4f63650-1b81-4e2b-aaa3-caa41a27b190` v2, score 37.9, dist 2.1 m,
area 154.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Score37.9 dist2.1m 154m2 trapezoid 20.1x8.5m vs documented 14.6x13.7m; modelled 14x6m main + veranda inside footprint. identity_held (dims).
Anchor = footprint ring vertex-mean (-112.7291589, 33.968431975), never the NRHP point [-112.72928564499995, 33.96839292400006].
Identity: identity_held dimension mismatch.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at 30.6°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): stucco wall colour encoded; main range deepened/widened to 16.5x7.25 m within trapezoid footprint, wraparound screened veranda, exposed rafter tails. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.9, 0.84, 0.72, 1] (stucco), ROOF [0.42, 0.36, 0.3, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.3 m / total 5.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001589 Shride House

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 2.5/3/3/3/2 = 2.70
Verdict: HELD
Largest discrepancy: footprint 154 m2 trapezoid 20.1x8.5 m vs documented 48x45 ft; modelled 14x6 m main range is far shallower than documented, identity_held
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: adobe stucco Bungalow, gable asphalt roof, exposed rafters, 1/1 double-hung, offset-right entry, wraparound screened veranda, side pergola. Front render shows wide gable, screened veranda panels and pergola beams; opposite is a plain 5-window elevation. Massing is too shallow/long for the near-square documented plan and exposed rafters are absent. Stucco reads pale correctly though glTF 'wall' has no baseColorFactor.

## Regression / detail check
Veranda screen panels and windows are regular; pergola beams are a documented silhouette detail, no chimney/dormer/signage/spire invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: footprint 154 m2 trapezoid 20.1x8.5 m vs documented 48x45 ft; modelled 16.5x7.25 m still far shallower, identity_held
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Main range deepened/widened within trapezoid, wraparound screened veranda and rafter tails added; wall [0.90,0.84,0.72] encoded adobe stucco. Screen panels render as a dark glass-like band, heavier than photo screening, so features not raised further.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
