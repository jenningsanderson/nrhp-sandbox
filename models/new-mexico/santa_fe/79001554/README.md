---
nrhp_ref: '79001554'
name: Vierra, Carlos, House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 1002 Old Pecos Trail
gers_id: 6a278a37-d161-4f94-83a4-49f9fba67bde
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93724297
lat: 35.67439938
eave_height_m: 6.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001554.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001554.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001554
sculpt: sculpt.py
anchor:
  lon: -105.93724297
  lat: 35.67439938
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000008cfdfdffb7b5ac0b740272955d64140b4ca4c69fd7b5ac0d43f2dab55d6414025f6bf12fe7b5ac0bf85d09c50d64140df80e03bfb7b5ac001d7ba794fd64140e585cf31fb7b5ac0427e912b50d64140c741ae79fa7b5ac08a16eafa4fd6414074a213f8f97b5ac0056eddcd53d64140f6bf12fefb7b5ac03addc36f54d6414008cfdfdffb7b5ac0b740272955d64140
  bbox:
  - -105.9373824
  - 35.6743004
  - -105.9371319
  - 35.6744894
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001554 — Vierra, Carlos, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1918-20 Carlos Vierra House, two-story adobe Spanish-Pueblo Revival prototype, rectangular plan, portales on both levels (west ground enclosed as office, north open; upper sealed, walled balconies remain), waist-high adobe front wall with archways, eleven ground rooms, two-story eastern art studio with large upper windows, vigas/corner fireplaces. Photos: stepped adobe masses behind wall, east elevation, tall studio mass.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `6a278a37-d161-4f94-83a4-49f9fba67bde` v2, score 31.6, dist 8.4 m,
area 324.1 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
ASSUMPTIVE nearest score 31.6 dist 8.4m 324m2 unnamed; accepted as nearest house-scale footprint at 1002 Old Pecos Trail, stepped outline fits two-story adobe + studio. Northern 343m2 neighbour rejected as farther. Provisional.
Anchor = footprint ring vertex-mean (-105.93724297, 35.67439938), never the NRHP point
(-105.93715153599999, 35.674520302000076).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at 77.9°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 6.4 m / total 6.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Eastern studio raised to 7.7m with three large upper windows; stepped parapet bands; east portal posts/corbels with walled upper balcony, north portal + walled balcony, waist-high arched front wall, upper window rhythm.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Front wall connected by returns with archways, balcony slabs replaced by parapet walls, stepped parapets and regular openings on all elevations, studio glass enlarged, flat caps panelized. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 79001554 Vierra, Carlos, House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`79001554-render.png`, 4 azimuths; combined sheet `79001554-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2/1.5/2/3/2.5 = 2.20
Verdict: HELD
Largest discrepancy: two-story stepped adobe with portales on both levels and tall eastern studio collapses to a low broad block with one canopy
footprintProblem: assumptive

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Waist-high arched front wall, walled balconies, enclosed/open portales and large studio windows are missing; elevations are mostly blank.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: assumptive) -->
footprintProblem: wrong-identity

## Re-judge (stage 5)
Eastern studio raised with large upper windows, portales/walled balconies and front wall added (az90/180), but front wall is a detached slab, huge pyramidal roof cap remains and most elevations blank.
Re-judge scores: 2.5/2/2.5/3/2.5 = 2.50
Verdict: HELD
Largest discrepancy: stepped two-story adobe still collapses under broad pyramidal cap with detached front wall
footprintProblem: merged

## Re-judge (stage 6)
Stepped parapets, connected front wall with archways, parapet balconies and enlarged studio glass read (az90/180); studio glazing is huge/X-sharded, floating dark fragments remain, mass boxy. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: assumptive merged footprint and overscaled studio glazing
footprintProblem: merged
