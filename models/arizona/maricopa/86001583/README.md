---
nrhp_ref: '86001583'
name: Masonic Hall
state: arizona
county: maricopa
city: Wickenburg
address: 108 Tegner
gers_id: 40904188-368b-4feb-97d7-8ddca6d650b2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.72996047142858
lat: 33.9693021
eave_height_m: 7.0
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001583.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001583.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001583
sculpt: sculpt.py
anchor:
  lon: -112.72996047142858
  lat: 33.9693021
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000007fad0100b62e5cc0afc3e28112fc404055fa0967b72e5cc0e92b483316fc4040dcd440f3b92e5cc0fcfecd8b13fc404019c51792b82e5cc0aa82ac0210fc4040c6f76aecb72e5cc016f1e72510fc40408450943ab72e5cc021e120c610fc4040eabc7ca1b62e5cc07acac57311fc40407fad0100b62e5cc0afc3e28112fc4040
  bbox:
  - -112.7300995
  - 33.9692386
  - -112.7298584
  - 33.9694275
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001583 — Masonic Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Masonic Hall c.1922, 2-story Commercial/Mission Revival 50x45ft, concrete-frame brick stuccoed, flat roof parapet with coping and Mission-style curved parapet, 1/1 wood double-hung, central recessed entry, 3-bay fixed storefront, late shake awning; photo shows curved central parapet, upper window row, awning.

## Match decision

Chosen GERS `40904188-368b-4feb-97d7-8ddca6d650b2` v2, score 30.7, dist 9.3 m,
area 262.0 m², sources OpenStreetMap.
Score30.7 dist9.3m, 262m2 candidate named Circle K vs documented 15.2x13.7m; nearest defensible, modelled documented dims inside footprint. identity_held (current-use name).
Anchor = footprint ring vertex-mean (-112.72996047142858, 33.9693021), never the NRHP point [-112.73016947999997, 33.96928225000005].
Identity: identity_held candidate named Circle K.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at 32.0°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): stucco wall colour encoded; smooth 16-segment Mission curved parapet replacing stepped boxes, fewer invented rear windows. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.86, 0.78, 0.64, 1] (stucco), ROOF [0.8, 0.76, 0.68, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 7.0 m / total 8.1 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001583 Masonic Hall

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3.5/3.5/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: identity_held 262 m2 candidate named Circle K vs documented 50x45 ft hall modelled at documented dims inside it
footprintProblem: too-big

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: 2-story Mission Revival commercial, stuccoed brick, flat roof, parapet with coping and curved Mission parapet, 1/1 double-hung, central recessed entry, 3-bay storefront, shake awning. Front render shows 3 storefront bays, awning porch, upper 6-window row and stepped curved parapet; opposite is a plainer regular 2-story elevation with invented dense side/rear windows. Stucco reads pale correctly in render but glTF 'wall' has no baseColorFactor. Curved parapet is stepped boxes rather than a smooth curve.

## Regression / detail check
Storefront and upper windows are regular with clear bay rhythm; parapet disc/stepping is not a spire/statue, no lettering/signage invented, no chimney/dormer added. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity_held 262 m2 candidate named Circle K vs documented 50x45 ft hall modelled at documented dims inside it
footprintProblem: too-big

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Smooth 16-segment Mission curved parapet replaces stepped boxes (curve visible in render) and invented rear windows reduced; wall [0.86,0.78,0.64] encoded, warm stucco, 3-bay storefront/awning and upper window row retained. Blank signage, no lettering invented.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
