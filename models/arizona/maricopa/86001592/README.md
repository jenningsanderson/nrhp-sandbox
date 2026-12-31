---
nrhp_ref: '86001592'
name: Upton, George B., House
state: arizona
county: maricopa
city: Wickenburg
address: 171 Washington
gers_id: 3d88d027-dc67-4cd6-9c48-54e82659db36
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.73184359999999
lat: 33.96906775
eave_height_m: 3.5
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001592
sculpt: sculpt.py
anchor:
  lon: -112.73184359999999
  lat: 33.96906775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002cadd051d82e5cc0a2348a9b09fc40407a956bc0d62e5cc0a354675a07fc40408d3743bbd42e5cc018a76b370bfc40403f4fa84cd62e5cc017878e780dfc40402cadd051d82e5cc0a2348a9b09fc4040
  bbox:
  - -112.7319531
  - 33.9689744
  - -112.7317341
  - 33.9691611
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

# 86001592 — Upton, George B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

George B. Upton House c.1905 Neo-Colonial 50x25ft, rusticated CMU, intersecting gabled-hip asphalt roof boxed cornice, shingled gable ends, wood double-hung, offset-right 6-lite entry with sidelights, entry porch hip roof bellcast eaves stylized capitals entablature; photo shows cross-gable front and porch.

## Match decision

Chosen GERS `3d88d027-dc67-4cd6-9c48-54e82659db36` v1, score 30.9, dist 9.1 m,
area 201.7 m², sources OpenStreetMap.
Nearest 172m2 narrow strip rejected on size; second candidate 202m2 17.4x11.7m dist9.1m converges with documented 15.2x7.6m. identity_held.
Anchor = footprint ring vertex-mean (-112.73184359999999, 33.96906775), never the NRHP point [-112.73189333199997, 33.96889728900004].
Identity: identity_held nearest rejected for size convergence.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at 48.9°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): rusticated-CMU (ashlar) wall colour encoded; porch capitals, bellcast eave flare, boxed cornice. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.64, 0.57, 0.49, 1] (ashlar), ROOF [0.42, 0.38, 0.34, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.5 m / total 6.0 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001592 Upton, George B., House

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3.5/3.5/3/2.5/2 = 2.90
Verdict: HELD
Largest discrepancy: nearest footprint rejected; second 202 m2 candidate vs documented 50x25 ft (about 116 m2), identity_held size-convergence assignment
footprintProblem: too-big

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: Neo-Colonial rusticated CMU, intersecting gabled-hip roof, boxed cornice, shingled gable ends, double-hung windows, offset-right entry with sidelights, hip-roof entry porch with bellcast eaves, stylized capitals and entablature. Renders/sculpt show hip main roof, cross-gable, sidelit door, porch and entablature band; capitals/bellcast detail are token. Rusticated CMU colour/texture is lost: glTF 'wall' has no baseColorFactor and walls render smooth pale beige, gable-end shingling not distinguished.

## Regression / detail check
Windows are regular and sidelights flank the door symmetrically; no dormer/signage/spire invented, porch silhouette matches photo. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: nearest footprint rejected; second 202 m2 candidate vs documented 50x25 ft (about 116 m2), identity_held size-convergence assignment
footprintProblem: too-big

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Porch capitals, bellcast eave flare and boxed cornice added; wall [0.64,0.57,0.49] encoded, renders tan-grey rusticated CMU tone (rustication shallow, gable-end shingling still undistinguished). Hip/cross-gable, sidelit entry and porch retained.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
