---
nrhp_ref: '75001168'
name: Fort Marcy Officer's Residence
state: new-mexico
county: santa_fe
city: Santa Fe
address: 116 Lincoln Ave.
gers_id: 661f8ff2-d943-4f0a-8acf-536de37253a2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93887594
lat: 35.68850626
eave_height_m: 6.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001168
sculpt: sculpt.py
anchor:
  lon: -105.93887594
  lat: 35.68850626
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ac4fde6c187c5ac05fe921bf23d84140c3a51941197c5ac05bdc35d71fd84140d736209d157c5ac0bb6070cd1dd84140c6580119157c5ac01faadf3b20d84140ea3180a6147c5ac0f0c91efc1fd84140e4b96356147c5ac0fbcdc47421d84140ac4fde6c187c5ac05fe921bf23d84140
  bbox:
  - -105.9390414
  - 35.6884095
  - -105.9387413
  - 35.6885909
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001168 — Fort Marcy Officer's Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Early-1870s Fort Marcy officer's residence (Edgar Lee Hewett House), 116 Lincoln Ave, Plan C twin of Bergere House; originally L-shaped cross-gabled tin roof, 3 brick chimneys, full front porch, 19 double-hung shuttered windows. 1916 Springer Spanish-Pueblo conversion: front porch removed, enclosed portal with rounded posts/corbels/protruding vigas, cross-gable retained behind raised firewall parapets, plastered chimneys, canales. Photos: sculptural two-story adobe masses, rounded parapets, small windows, enclosed portal.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `661f8ff2-d943-4f0a-8acf-536de37253a2` v4, score 47.7, dist 17.3 m,
area 316.6 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name "Fort Marcy Officer's Residence".
exact-name candidate score 47.7 dist 17.3m 317m2 chosen; nearer unnamed 709m2 (0.5m) and Lincoln Place 1446m2 rejected as adjacent merged/commercial footprints. Near-rectangular outline fill 0.95.
Anchor = footprint ring vertex-mean (-105.93887594, 35.68850626), never the NRHP point
(-105.93864312199997, 35.68866382400006).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -18.9°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 6.6 m / total 7.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Open canopy replaced by enclosed portal volume with arched windows, door and corbel/viga row; stepped firewall parapet bands with retained cross-gable roof visible behind; canales; regular small-window rhythm both floors.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Rounded corner masses and stepped parapet tiers, enclosed portal widened full front with rounded posts/arches, regular openings on west/rear/east elevations, flat caps panelized, wall baseColorFactor. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 75001168 Fort Marcy Officer's Residence (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`75001168-render.png`, 4 azimuths; combined sheet `75001168-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2/3/3 = 2.50
Verdict: HELD
Largest discrepancy: sculptural rounded-parapet adobe masses and enclosed portal are replaced by a plain rectangular block with pyramidal cap and open canopy
footprintProblem: reassigned-exact-name

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Cross-gable behind firewall parapets, corbelled enclosed portal, canales and small-window rhythm are not readable; most elevations are blank.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: reassigned-exact-name) -->
footprintProblem: merged

## Re-judge (stage 5)
Enclosed portal volume, canales and small-window rhythm added (az90), yet sculptural rounded-parapet masses are still a plain block under a huge pyramidal cap; az270 elevation nearly blank, canales protrude as dark sticks.
Re-judge scores: 2.5/2.5/2.5/3/3 = 2.70
Verdict: HELD
Largest discrepancy: rounded-parapet adobe massing replaced by plain block with pyramidal cap
footprintProblem: merged

## Re-judge (stage 6)
Rounded corner posts, stepped parapets and full enclosed arched portal read (az90/180), flat cap fixed; mass is still a plain oversize block, openings X-sharded with floating shards at az270. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/3/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: sculptural rounded-parapet massing still simplified to a plain block
footprintProblem: none
