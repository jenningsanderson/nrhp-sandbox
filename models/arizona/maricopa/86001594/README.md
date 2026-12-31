---
nrhp_ref: '86001594'
name: Wickenburg High School Gymnasium
state: arizona
county: maricopa
city: Wickenburg
address: 252 S. Tegner
gers_id: 3a7e954c-ba5c-4107-aaf6-bf016adae967
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.72748202
lat: 33.967372499999996
eave_height_m: 7.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001594
sculpt: sculpt.py
anchor:
  lon: -112.72748202
  lat: 33.967372499999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000b2518ce28b2e5cc09972cf04d4fb4040998d846c8f2e5cc09d1d5f31d9fb404038763f5d932e5cc08350dec7d1fb40407be706f98f2e5cc04a4ad5d1ccfb4040fa2b64ae8c2e5cc0d634947fd2fb4040b2518ce28b2e5cc09972cf04d4fb4040
  bbox:
  - -112.7277444
  - 33.9671881
  - -112.7272879
  - 33.9675657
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

# 86001594 — Wickenburg High School Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Text not digitized; Photos form read: Wickenburg HS Gymnasium 1934-35 Moderne, 2-story 110x60ft cast concrete painted, bow-truss roof built-up sheathing, parapet with piers extending above eave, steel 6-lite windows, central and side entries, 2 large round recessed medallions on west facade, stage along north, shed addition east.

## Match decision

Chosen GERS `3a7e954c-ba5c-4107-aaf6-bf016adae967` v2, score 32.7, dist 7.3 m,
area 872.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Shared point with HS+Annex; tall 872m2 candidate (h7.8m) assigned to gym by height/size vs documented 33.5x18.3m, annex/school candidate separate. identity_held (shared point).
Anchor = footprint ring vertex-mean (-112.72748202, 33.967372499999996), never the NRHP point [-112.72731987199995, 33.96751879000004].
Identity: identity_held shared point with 86001595, assigned by height.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at 48.4°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): painted-concrete (stucco) wall colour encoded; east shed addition as distinct lower annex range inside footprint. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.84, 0.78, 0.68, 1] (stucco), ROOF [0.78, 0.74, 0.66, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 7.6 m / total 9.4 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001594 Wickenburg High School Gymnasium

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3.5/3.5/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: shared NRHP point with High School and Annex; tall 872 m2 candidate assigned to the gym by height/size, identity_held
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Evidence (Text not digitized; Photos form): 1934-35 Moderne gym, 2-story 110x60 ft cast concrete painted, bow-truss roof, parapet piers above eave, steel 6-lite windows, central/side entries, two large round medallions on west facade, stage north, shed addition east. Model shows bowed roof segments, parapet piers, tall regular windows, entries and two west medallion discs in sculpt.py; east shed addition/stage are not legible. Painted concrete reads pale correctly though glTF 'wall' has no baseColorFactor.

## Regression / detail check
Tall windows keep a regular bay rhythm; medallions are flat discs (not signage/spire), piers match the Moderne silhouette, no chimney/dormer invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: shared NRHP point with High School and Annex; tall 872 m2 candidate assigned to gym by height/size, identity_held unchanged
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
East shed addition now a distinct lower annex range inside footprint; wall [0.84,0.78,0.68] encoded, painted concrete renders pale warm as documented. Bow-truss roof, parapet piers, tall steel windows and west medallion discs retained; stage still not legible.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
