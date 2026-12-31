---
nrhp_ref: '87000775'
name: Tweed, Judge Charles Austin, House
state: arizona
county: maricopa
city: Phoenix
address: 1611 W. Fillmore Ave.
gers_id: 5300fd2b-8a68-4af7-9d35-820b23dabf90
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.09460605
lat: 33.45473645
eave_height_m: 3.7
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000775
sculpt: sculpt.py
anchor:
  lon: -112.09460605
  lat: 33.45473645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000168156050f065cc09341a49531ba4040d01fe4060d065cc028017b9631ba404064dfba070d065cc001cb000638ba4040ab402d060f065cc06c0b2a0538ba4040168156050f065cc09341a49531ba4040
  bbox:
  - -112.094667
  - 33.4546382
  - -112.0945451
  - 33.4548347
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000775 — Tweed, Judge Charles Austin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Tweed House c.1880 Second Empire 2-story frame, steep cant Mansard cedar shingles to molded curb + shallow hip, weatherboard walls, raised foundation, paired windows north facade central paired entry (now single), single side windows, 1/1 sash, gable dormers front/rear 2/1 with sawn gablefield, added side dormers double casements, box cornice paired brackets, west 1-story hip addition, rear enclosed veranda, corner brick fireplaces front rooms; photos show 2 dormers each front/rear/side, tall chimney.

## Match decision

Chosen GERS `5300fd2b-8a68-4af7-9d35-820b23dabf90` v1, score 30.6, dist 9.4 m,
area 245.4 m², sources OpenStreetMap, USGS Lidar.
Score30.6 dist9.4m 245m2 (21.7x11.3m) incl west addition/rear veranda; main mansard block + west wing + rear veranda modelled inside (u=south, v=east, front=-u). identity_held (nearest, dims inferred).
Anchor = footprint ring vertex-mean (-112.09460605, 33.45473645), never the NRHP point [-112.09444449799997, 33.45475163300006].
Identity: identity_held nearest footprint, no documented dims.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at -90.0°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): weatherboard (clapboard) wall colour encoded; sawn gablefield discs in dormer gables, south brackets. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.92, 0.9, 0.84, 1] (clapboard), ROOF [0.34, 0.3, 0.28, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.7 m / total 8.3 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 87000775 Tweed, Judge Charles Austin, House

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 4/3.5/3.5/3/2 = 3.20
Verdict: HELD
Largest discrepancy: identity_held nearest footprint, 245 m2 including west addition/rear veranda, no documented dimensions to verify main-block size
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Section 7/photos: c.1880 Second Empire frame house, steep cant Mansard cedar shingles to molded curb and shallow hip, weatherboard, raised foundation, paired north windows and central entry, single side windows, 1/1 sash, gable dormers front/rear and added side dormers, paired brackets, west hip addition, rear enclosed veranda, corner chimneys. Model shows mansard frustum with hip cap, dormers on all slopes, west/rear wings, brackets, foundation band and two tall chimneys, matching the photo silhouette well. White weatherboard reads correctly though glTF 'wall' has no baseColorFactor; sawn dormer gablefield detail is absent.

## Regression / detail check
Dormers and windows are regular and symmetric where documented; dormers are gabled boxes (not spires/statues), chimneys match photos, no signage invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 4/3.5/3.5/3.5/2 = 3.30
Verdict: HELD
Largest discrepancy: identity_held nearest footprint, 245 m2 including west addition/rear veranda, no documented dimensions to verify main-block size
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Sawn gablefield discs in dormer gables and south brackets added; wall [0.92,0.90,0.84] encoded, renders white weatherboard. Mansard frustum/hip cap, dormers all slopes, west/rear wings, brackets, foundation and corner chimneys match photo silhouette.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
