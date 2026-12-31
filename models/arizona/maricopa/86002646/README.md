---
nrhp_ref: '86002646'
name: Gates, Neil H., House
state: arizona
county: maricopa
city: Phoenix
address: 4602 N. Elsie Ave.
gers_id: 15e1dd67-ef23-460c-b5ab-a8c9dc310cba
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9537347
lat: 33.5044737
eave_height_m: 6.3
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002646.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002646.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002646
sculpt: sculpt.py
anchor:
  lon: -111.9537347
  lat: 33.5044737
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d69a9c900cfd5bc08f25620097c04040ca4ba36e0cfd5bc0c3cd4eab8dc04040bfd76bd509fd5bc0e06af8718fc0404002b9c49107fd5bc0800063c790c04040eaa16c8008fd5bc0490f43ab93c04040e43dbd0809fd5bc08f25620097c04040d69a9c900cfd5bc08f25620097c04040
  bbox:
  - -111.9538919
  - 33.5043234
  - -111.953587
  - 33.5046082
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002646 — Gates, Neil H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Gates House 1929 Spanish Colonial Revival 2-story adobe stucco, irregular L/U plan, shed+flat roofs mission tile, flat parapeted roof gardens SE/NE wings, exposed viga rafters, prolific French doors/casements, south solarium 4 pairs French doors, 2nd-floor loggia with spindle balustrade/turned columns, west bedroom wing corredor 3 square openings, living wing massive tapered chimney, east entry gable-wall chimney, north 1-story additions curved wall flat roof end chimney, west entries/chimneys, fireplaces each room.

## Match decision

Chosen GERS `15e1dd67-ef23-460c-b5ab-a8c9dc310cba` v2, score 90.0, dist 0.0 m,
area 627.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Score90 point-in-footprint 627m2 irregular polygon; central block, bedroom/living/north wings modelled as ranges inside polygon (u=south, v=east).
Anchor = footprint ring vertex-mean (-111.9537347, 33.5044737), never the NRHP point [-111.95381991199997, 33.504346793000025].
Identity: confident point-in-footprint; irregular plan approximated by ranges.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at -88.6°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): stucco wall colour encoded; curved north-addition wall (arc segments), angled living-wing bay, solarium four French-door pairs, terracotta muted and confined to smaller shed roof (flat roof-garden/loggia/corredor roofs pale). Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.92, 0.88, 0.8, 1] (stucco), ROOF [0.62, 0.32, 0.2, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 6.3 m / total 7.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86002646 Gates, Neil H., House

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 2.5/3/3/2.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: irregular L/U plan approximated by rectangular ranges inside the 627 m2 point-in-footprint polygon; curved north wall and roof-garden/parapet detail not captured
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Section 7/photos: 1929 Spanish Colonial Revival adobe stucco, irregular plan, shed/flat mission-tile roofs, roof gardens, viga rafters, prolific French doors/casements, south solarium with four pairs of French doors, second-floor loggia with spindle balustrade/turned columns, bedroom-wing corredor with three square openings, massive tapered and gable-wall chimneys, curved-wall north addition. Model shows central 2-story block, wings, loggia balcony/columns/balustrade, corredor porch, vigas and chimneys, but ranges are boxy, solarium French-door count/rhythm is simplified, curved wall is absent and flat wing roofs read as saturated red tile planes. White stucco reads correctly though glTF 'wall' has no baseColorFactor.

## Regression / detail check
French doors/windows are regular with no overlap; loggia balustrade, corredor posts and chimneys match photo silhouette, no dormer/signage/spire invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: irregular L/U plan approximated by rectangular ranges inside 627 m2 point-in-footprint polygon; roof-garden/parapet detail simplified
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Curved north-addition wall (arc segments), angled living-wing bay and solarium four French-door pairs added; wall [0.92,0.88,0.80] encoded white stucco, terracotta muted to roof [0.58,0.36,0.26] and confined to smaller shed roof with flat roof-garden/loggia/corredor roofs pale — a clear improvement over stage-3 saturated tile plane (README palette roof line still lists old [0.62,0.32,0.20]). Loggia/balustrade, corredor, vigas and chimneys retained; ranges still boxy.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
