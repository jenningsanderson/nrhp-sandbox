---
nrhp_ref: '86001593'
name: Vernetta Hotel
state: arizona
county: maricopa
city: Wickenburg
address: 1 Apache St.
gers_id: f5ed1ac6-c550-42ae-8829-d51c4b16f39f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.730597675
lat: 33.96878405
eave_height_m: 7.3
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001593.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001593.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001593
sculpt: sculpt.py
anchor:
  lon: -112.730597675
  lat: 33.96878405
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ccac4ac7c12e5cc0b0ac342905fc404072135a7bc42e5cc02a7fad0100fc404067576b72c22e5cc03df60e12fdfb4040f790f0bdbf2e5cc0c323963902fc4040ccac4ac7c12e5cc0b0ac342905fc4040
  bbox:
  - -112.7307423
  - 33.9686606
  - -112.730453
  - 33.9689075
publishable: false
footprint_problem: complex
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

# 86001593 — Vernetta Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Vernetta Hotel 1905 Neo-Colonial 2-story 85x35ft brick, hip roof bellcast eaves asphalt over wood, boxed cornice, 1/1 and 2/2 wood double-hung, central entries front and side, two covered porches with balustrades on roof; photo shows 2-story brick block, front/side balconies, dense windows.

## Match decision

Chosen GERS `f5ed1ac6-c550-42ae-8829-d51c4b16f39f` v1, score 33.6, dist 6.4 m,
area 350.4 m², sources OpenStreetMap.
Shared NRHP point with Old Barber Shop; this rectangular 350m2 candidate (23.2x15.2m) assigned to Vernetta by 2-story brick size vs documented 25.9x10.7m; modelled 22x10.6m inside. identity_held (duplicate point).
Anchor = footprint ring vertex-mean (-112.730597675, 33.96878405), never the NRHP point [-112.73080770599995, 33.96873221900006].
Identity: identity_held duplicate point with 86001585, assigned by size.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at 48.8°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): brick wall colour/texture encoded; side-porch balustrade, boxed cornice below bellcast eave. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.56, 0.34, 0.27, 1] (brick), ROOF [0.42, 0.38, 0.34, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 7.3 m / total 9.9 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001593 Vernetta Hotel

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3.5/3.5/3.5/2/2 = 2.90
Verdict: HELD
Largest discrepancy: duplicate NRHP point with Old Barber Shop; 350 m2 rectangular candidate assigned by size vs documented 85x35 ft, identity_held; brick colour also lost
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: 2-story brick Neo-Colonial hotel, hip roof with bellcast eaves, boxed cornice, 1/1 and 2/2 double-hung, central front/side entries, two covered porches with balustrades on their roofs. Model shows 2-story hip block, dense regular windows both floors, front and side porches and balustrade rails in sculpt.py. Brick fails materially: README WALL is brick red-brown but glTF 'wall' has no baseColorFactor, so the hotel renders pale beige, not brick.

## Regression / detail check
Window grid is regular with no overlap; balustrades/porch roofs match photo silhouette, no signage lettering, chimney, dormer or spire invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: duplicate NRHP point with Old Barber Shop; 350 m2 candidate assigned by size vs documented 85x35 ft, identity_held unchanged
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Brick fix verified: wall [0.56,0.34,0.27] renders red-brown 2-story hotel (stage-3 pale beige). Side-porch balustrade and boxed cornice below bellcast eave added; dense regular windows, front/side porches retained.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
