---
nrhp_ref: '86001595'
name: Wickenburg High School and Annex
state: arizona
county: maricopa
city: Wickenburg
address: 250 S. Tegner
gers_id: 09179b15-cfed-4e28-bb86-96ef90d432b8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.72706235714286
lat: 33.96744657142857
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001595.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001595.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001595
sculpt: sculpt.py
anchor:
  lon: -112.72706235714286
  lat: 33.96744657142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000005028fa32872e5cc047f9eefbdcfb4040b2518ce28b2e5cc09972cf04d4fb4040fa2b64ae8c2e5cc0d634947fd2fb40401497e315882e5cc02dc198e3cbfb40405d9a6c4d842e5cc0e124cd1fd3fb4040f669cb6f872e5cc04a253ca1d7fb40400363d8bc852e5cc0078662e1dafb40405028fa32872e5cc047f9eefbdcfb4040
  bbox:
  - -112.7273365
  - 33.9671597
  - -112.7268251
  - 33.9676814
publishable: false
footprint_problem: complex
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

# 86001595 — Wickenburg High School and Annex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Text not digitized; Photos form+annex photo read: HS and Annex 1925/1935 Period Revival Colonial, 1-story 60x105ft brick, hip roof with ells and gablet ventilator, asbestos shingles, boxed cornice, 6/6 wood double-hung, doorway surround; 1935 annex immediately behind, brick hip roof tall windows (photo).

## Match decision

Chosen GERS `09179b15-cfed-4e28-bb86-96ef90d432b8` v2, score 29.7, dist 10.3 m,
area 1265.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Shared point with Gymnasium; 1265m2 L candidate assigned to school+annex, tall gym candidate separate. Main 32m range + annex range modelled inside L footprint. identity_held.
Anchor = footprint ring vertex-mean (-112.72706235714286, 33.96744657142857), never the NRHP point [-112.72731987199995, 33.96751879000004].
Identity: identity_held shared point with 86001594.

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

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): brick wall colour/texture encoded; doorway surround with columns/entablature, annex cornice. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.56, 0.34, 0.27, 1] (brick), ROOF [0.46, 0.43, 0.4, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 4.2 m / total 7.0 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001595 Wickenburg High School and Annex

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3/3.5/3/2/2 = 2.70
Verdict: HELD
Largest discrepancy: shared NRHP point with Gymnasium; 1,265 m2 L candidate assigned to school+annex with main and annex ranges modelled inside it, identity_held; brick colour also lost
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Evidence (Text not digitized; Photos form+annex photo): 1925/1935 Period Revival Colonial, 1-story 60x105 ft brick, hip roof with ells and gablet ventilator, boxed cornice, 6/6 double-hung, doorway surround; 1935 annex behind with brick hip roof and tall windows. Model shows main hip range with ells, separate annex range, gablet dormer and regular tall windows. Brick fails: README WALL is brick red-brown but glTF 'wall' has no baseColorFactor, so school and annex render pale beige.

## Regression / detail check
Windows are regular across main and annex; gablet ventilator is a small dormer as documented (not a spire), no signage/chimney invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: shared NRHP point with Gymnasium; 1,265 m2 L candidate assigned to school+annex, ranges modelled inside it, identity_held unchanged
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Brick fix verified: wall [0.56,0.34,0.27] renders red-brown main school and annex (stage-3 pale beige). Doorway surround with columns/entablature and annex cornice added; hip roof/ells, gablet ventilator and regular tall windows retained.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
