---
nrhp_ref: '86001581'
name: Jacobs House
state: arizona
county: maricopa
city: Wickenburg
address: 355 N. Jefferson
gers_id: 7d73f969-5c27-4505-a3ae-a2318317b01e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.73485095
lat: 33.9693912
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001581
sculpt: sculpt.py
anchor:
  lon: -112.73485095
  lat: 33.9693912
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c6866ef6072f5cc03e36131d13fc40407aef5ea4062f5cc0dd83c60215fc4040d85020a2072f5cc07dd179e816fc404025e82ff4082f5cc0dd83c60215fc4040c6866ef6072f5cc03e36131d13fc4040
  bbox:
  - -112.7349215
  - 33.9693333
  - -112.7347804
  - 33.9694491
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 86001581 — Jacobs House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Jacobs House c.1908 Neo-Colonial 40x25ft, frame clapboard, hip roof with flared eaves asphalt shingles, exposed rafters, 6/6 wood double-hung, corner entry, recessed screened veranda at corner, cobblestone foundation, rear porch enclosed; photo shows wraparound veranda and chimney.

## Match decision

Chosen GERS `7d73f969-5c27-4505-a3ae-a2318317b01e` v2, score 34.1, dist 5.9 m,
area 83.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Score34.1 dist5.9m 83m2 (9.9x8.5m) vs documented 12.2x7.6m; nearest, modelled 9.8x7.6m inside footprint. identity_held (dims, close second candidate).
Anchor = footprint ring vertex-mean (-112.73485095, 33.9693912), never the NRHP point [-112.73471744299997, 33.969398546000036].
Identity: identity_held dimension mismatch, close candidates.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at 40.7°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): clapboard wall colour encoded; screened-veranda panels, cobblestone foundation course, rafter tails. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.88, 0.82, 0.7, 1] (clapboard), ROOF [0.4, 0.36, 0.32, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.4 m / total 5.9 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001581 Jacobs House

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3.5/3/3/3/2 = 2.90
Verdict: HELD
Largest discrepancy: footprint 83 m2 (9.9x8.5 m) vs documented 40x25 ft, modelled shorter inside it, identity_held with a close second candidate
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: Neo-Colonial clapboard, hip roof with flared eaves, exposed rafters, 6/6 double-hung, corner entry, recessed screened veranda, cobblestone foundation, chimney. Front render shows hip massing with flared-eave band and regular windows; opposite shows corner veranda porches and door. Veranda roofs are chunky and screening/cobblestone foundation are only token bands. Pale clapboard reads acceptably although glTF 'wall' has no baseColorFactor, so README colour is unencoded.

## Regression / detail check
Openings are regular, no window overlap; chimney is present as photographed, no dormer, signage or spire/finial invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint 83 m2 (9.9x8.5 m) vs documented 40x25 ft, modelled shorter inside it, identity_held with close second candidate
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Screened-veranda panels, cobblestone foundation course and rafter tails added (foundation band visible in render); wall [0.88,0.82,0.70] encoded, pale clapboard under hip/flared-eave roof. Veranda roofs still chunky.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
