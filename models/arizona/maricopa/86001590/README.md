---
nrhp_ref: '86001590'
name: Storms House
state: arizona
county: maricopa
city: Wickenburg
address: 130 Center
gers_id: 4eddbaa0-3e8b-4b43-93ad-ec79d7c5e48a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.7315431125
lat: 33.9669188
eave_height_m: 3.3
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001590
sculpt: sculpt.py
anchor:
  lon: -112.7315431125
  lat: 33.9669188
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000053115d06d22e5cc0eebbd86ac5fb40402add02aed02e5cc09c0b6d4ac3fb404095319985d12e5cc026c79dd2c1fb4040d1aba690d02e5cc021c8e64fc0fb4040f5cf78c7ce2e5cc0defafa6bc3fb4040ee033521d22e5cc0645694b7c8fb4040700a2b15d42e5cc07d48ae51c5fb40402ff02609d32e5cc04e9c37a9c3fb404053115d06d22e5cc0eebbd86ac5fb4040
  bbox:
  - -112.7316945
  - 33.9668064
  - -112.7313708
  - 33.9670629
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001590 — Storms House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Storms House Bungalow 35x25ft, frame clapboard, gable asphalt shingles boxed cornice, 6/1 wood double-hung, central Craftsman 6-light panel entry, entry porch; photo shows side-gable house with inset entry porch.

## Match decision

Chosen GERS `4eddbaa0-3e8b-4b43-93ad-ec79d7c5e48a` v2, score 33.0, dist 7.0 m,
area 317.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Score33.0 dist7.0m 317m2 merged L; documented 10.7x7.6m house modelled in west leg of footprint. identity_held merged.
Anchor = footprint ring vertex-mean (-112.7315431125, 33.9669188), never the NRHP point [-112.73164038599998, 33.967097343000034].
Identity: identity_held merged footprint segment.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at -43.4°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): clapboard wall colour encoded; inset-porch cheeks, tapered Craftsman posts, foundation band. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.84, 0.78, 0.66, 1] (clapboard), ROOF [0.4, 0.36, 0.32, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.3 m / total 5.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001590 Storms House

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3/3.5/3/3/2 = 2.90
Verdict: HELD
Largest discrepancy: merged 317 m2 L footprint; documented 35x25 ft house modelled in its west leg, identity_held
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: frame clapboard Bungalow, gable asphalt roof, boxed cornice, 6/1 double-hung, central Craftsman entry, entry porch, side-gable house with inset porch. Model shows side-gable massing, gabled entry porch, steps and regular windows in sculpt.py on all elevations; cornice band present. Pale clapboard reads acceptably although glTF 'wall' has no baseColorFactor, so README wall colour is unencoded.

## Regression / detail check
Openings are regular with clear bay rhythm; porch gable matches photo, no chimney/dormer/signage/spire invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: merged 317 m2 L footprint; documented 35x25 ft house modelled in west leg, identity_held unchanged
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Inset-porch cheeks, tapered Craftsman posts and foundation band added; wall [0.84,0.78,0.66] encoded, renders warm clapboard tone. Side-gable massing, gabled entry porch and regular windows retained.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
