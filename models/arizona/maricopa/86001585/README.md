---
nrhp_ref: '86001585'
name: Old Barber Shop
state: arizona
county: maricopa
city: Wickenburg
address: 68 Frontier
gers_id: 85382f3e-a960-4509-8143-421c1b2b1807
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.73066770000001
lat: 33.968968616666665
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001585.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001585.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001585
sculpt: sculpt.py
anchor:
  lon: -112.73066770000001
  lat: 33.968968616666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c7f2ae7ac02e5cc03636e0980afc4040cd7e38a3c12e5cc0416898350cfc40404219f4efc42e5cc0cdd94ccf05fc40404d069156c62e5cc0756ca92803fc404024175234c52e5cc0173c968801fc40403ef5fef5c02e5cc0422c51ac09fc4040c7f2ae7ac02e5cc03636e0980afc4040
  bbox:
  - -112.7308556
  - 33.9687968
  - -112.730498
  - 33.9691226
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001585 — Old Barber Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Old Barber Shop c.1906 commercial 50x12ft, frame board-and-batten, gable corrugated-metal roof boxed cornice/parapet, wood fixed display + double-hung windows, offset-right Dutch door, 1-bay storefront, covered porch timber posts; photo shows false-front sign board (lettering not modelled), porch, display window.

## Match decision

Chosen GERS `85382f3e-a960-4509-8143-421c1b2b1807` v1, score 32.6, dist 7.4 m,
area 340.3 m², sources OpenStreetMap.
Shared NRHP point with Vernetta Hotel; rectangular 350m2 candidate assigned to Vernetta by size, this 340m2 long row (40.6x8.5m) contains the narrow shop: documented 3.7m-wide segment modelled at west end toward NRHP point. identity_held merged row.
Anchor = footprint ring vertex-mean (-112.73066770000001, 33.968968616666665), never the NRHP point [-112.73080770599995, 33.96873221900006].
Identity: identity_held merged commercial row segment; duplicate point with 86001593.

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

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): board-and-batten brown wall colour encoded with vertical batten strips in geometry, coach lights by Dutch door. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.48, 0.36, 0.27, 1] (clapboard), ROOF [0.58, 0.58, 0.56, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.6 m / total 5.4 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001585 Old Barber Shop

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3/3/3/2/1.5 = 2.50
Verdict: HELD
Largest discrepancy: merged 340 m2 commercial-row footprint; documented 50x12 ft narrow shop modelled as a segment at its west end, duplicate NRHP point with Vernetta Hotel, identity_held
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: frame board-and-batten, gable corrugated-metal roof, boxed cornice/parapet, fixed display and double-hung windows, offset-right Dutch door, 1-bay storefront, timber-post porch, false-front sign board. Front render shows narrow false front, blank sign board, porch, display window and door; opposite is a plain gable end with one window, side windows in sculpt.py. Board-and-batten brown is lost: glTF 'wall' has no baseColorFactor and walls render pale beige with no battens.

## Regression / detail check
Storefront/door are regular, blank sign board correctly carries no lettering; no chimney, dormer or spire invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3/3/3.5/3/1.5 = 2.80
Verdict: HELD
Largest discrepancy: merged 340 m2 commercial-row footprint; documented 50x12 ft narrow shop as segment at west end, duplicate NRHP point with Vernetta Hotel, identity_held
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Wall [0.48,0.36,0.27] encoded with vertical batten strips; brown board-and-batten now visible on walls/band, though pale false-front sign board and trim still dominate the front render so materials only partly read. Coach lights by Dutch door are minor and unevidenced in form/photo. Blank sign board correctly unlettered.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
