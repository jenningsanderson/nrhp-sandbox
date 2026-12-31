---
nrhp_ref: '86001584'
name: Municipal Light Plant
state: arizona
county: maricopa
city: Wickenburg
address: 245 N. Washington
gers_id: 8e8ab902-abfd-4afd-9b94-cea926fecf07
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.73356207500001
lat: 33.9699121
eave_height_m: 3.8
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001584
sculpt: sculpt.py
anchor:
  lon: -112.73356207500001
  lat: 33.9699121
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000198ae024f22e5cc03bf9991f24fc404073bed87bf12e5cc0cf28024125fc4040cb000638f32e5cc06985330928fc4040a76ca2e0f32e5cc0d455cbe726fc4040198ae024f22e5cc03bf9991f24fc4040
  bbox:
  - -112.7336351
  - 33.9698524
  - -112.733489
  - 33.9699718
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

# 86001584 — Municipal Light Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Municipal Light Plant 1917 utilitarian 40x30ft, CMU walls, gable corrugated-metal roof, box cornice, multiple entries, concrete lintels/sills, windows partially infilled; photo shows gable-end front with large infilled opening and side window rhythm.

## Match decision

Chosen GERS `8e8ab902-abfd-4afd-9b94-cea926fecf07` v1, score 30.6, dist 9.4 m,
area 72.1 m², sources OpenStreetMap.
Score30.6 dist9.4m 72m2 (13.6x5.3m) vs documented 12.2x9.1m; nearest, modelled 12.2m long within footprint depth. identity_held (depth).
Anchor = footprint ring vertex-mean (-112.73356207500001, 33.9699121), never the NRHP point [-112.73343004699996, 33.969957747000024].
Identity: identity_held footprint depth half documented.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at -43.8°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): CMU (ashlar) wall colour encoded; range expanded to full footprint 13.3x5.2 m, corrugated roof ribs/ridge cap, concrete lintels. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.7, 0.64, 0.55, 1] (ashlar), ROOF [0.62, 0.63, 0.62, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.8 m / total 5.9 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001584 Municipal Light Plant

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3/3/2.5/2.5/2 = 2.60
Verdict: HELD
Largest discrepancy: footprint depth about half documented: 72 m2, 13.6x5.3 m vs documented 40x30 ft, identity_held
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: 1917 utilitarian CMU, gable corrugated-metal roof, box cornice, multiple entries, concrete lintels/sills, partly infilled windows, gable-end front with large infilled opening. Renders show a narrow steep gable block, infilled gable opening with window, side rhythm in sculpt.py and cornice bands; the half-depth makes it read as a narrow shed rather than the documented plant. CMU colour/texture is lost (glTF 'wall' has no baseColorFactor, smooth pale beige); grey corrugated roof colour is right but unribbed.

## Regression / detail check
Openings are regular and the infill panel is clearly blank; no chimney, dormer, signage or spire detail invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: footprint depth about half documented: 72 m2, 13.6x5.3 m vs documented 40x30 ft, identity_held unchanged
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Range expanded to full 13.3x5.2 m footprint with corrugated roof ribs/ridge cap and concrete lintels; wall [0.70,0.64,0.55] encoded, renders CMU tan-grey under grey metal gable. Still reads narrow vs documented plant depth.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
