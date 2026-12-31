---
nrhp_ref: '88001561'
name: Connor Hall
state: new-mexico
county: santa_fe
city: Santa Fe
address: 1060 Cerrillos Rd., NMSD
gers_id: 2b1d23ee-4b7d-42f9-9037-cbb909982a3b
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.9576054
lat: 35.67606666
eave_height_m: 10.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001561.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001561.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001561
sculpt: sculpt.py
anchor:
  lon: -105.9576054
  lat: 35.67606666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000edaf6884487d5ac08173ebda83d64140b8a2de9d467d5ac02079e75086d64140eea1331f467d5ac04583143c85d6414072ce3e45447d5ac0f064dc7987d641407d03931b457d5ac0c63b1b4d89d641401ee1b4e0457d5ac09bb635d88ad64140291609b7467d5ac0ae8383bd89d64140b89f4264477d5ac09b406c448bd64140ed3fd763477d5ac024f664598bd64140f419506f467d5ac03bd6d6998cd641408183ac5d497d5ac091651c7e92d641406eb3c23e4b7d5ac0c8e0720690d64140928c41cc4a7d5ac0e613c31f8fd64140e50e9bc84c7d5ac0222c746f8fd641404a78e7f54c7d5ac0296be56f8cd64140dfc4909c4c7d5ac0b2f2cb608cd641401a9826b64c7d5ac0062571fb8ad64140a9dfe0664c7d5ac0062571fb8ad6414038b1d1834c7d5ac06dae9ae788d64140399d64ab4b7d5ac084f068e388d6414092cec0c84b7d5ac0f17e81c586d641408c9e5be84a7d5ac0b5c2f4bd86d64140c25895334a7d5ac0270e452685d6414027f0f3844a7d5ac0bc43e5ba84d641408712d2bf497d5ac07b88a13083d6414081cb63cd487d5ac069e9656f84d64140edaf6884487d5ac08173ebda83d64140
  bbox:
  - -105.9578223
  - 35.6758786
  - -105.9572919
  - 35.6763456
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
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

# 88001561 — Connor Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1927-28 Connor Hall, NMSD dormitory, three-story masonry/stucco Spanish Pueblo Revival, irregular stepped massing, recessed fenestration, flat roof rounded parapets, double-hung windows with wood lintels, entry recessed under buttressed mission-like arch, third-floor SE arcade, 1956-57 rear addition, original L-shaped. Photo: east facade, tall glazed entry, stepped parapets, small windows.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `2b1d23ee-4b7d-42f9-9037-cbb909982a3b` v3, score 115.0, dist 0.0 m,
area 1334.3 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Connor Hall'.
exact-name score 115 point-in 1334m2; stepped L outline modelled as three stepped blocks.
Anchor = footprint ring vertex-mean (-105.95760540, 35.67606666), never the NRHP point
(-105.95750243099997, 35.676163306000035).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -50.9°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 10.2 m / total 10.7 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Dangling vigas/arcade posts replaced: buttressed mission-arch entry bay with tall glazed arch and stepped parapet, SE third-floor arcade with columns/rail/roof, stepped parapet bands, regular three-floor window rhythm, viga row seated on wall.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Three-floor regular window rhythm on all elevations, stepped parapets at three heights, SE arcade columns/arches and mission entry at scale, rear addition demoted, flat caps panelized. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 88001561 Connor Hall (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`88001561-render.png`, 4 azimuths; combined sheet `88001561-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2/1.5/1.5/3/3 = 2.20
Verdict: HELD
Largest discrepancy: three-story stepped dormitory with buttressed mission-arch entry and SE arcade reads as low blank blocks with dangling vigas
footprintProblem: rear-addition-merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Tall glazed entry, recessed fenestration and arcade are missing; vigas hang detached and most elevations have no regular window rhythm.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: rear-addition-merged) -->
footprintProblem: merged

## Re-judge (stage 5)
Buttressed mission-arch entry with tall glazed arch and three-floor window rhythm now read (az270); but other azimuths are blank low slabs, SE arcade not legible and three-story stepped massing does not read.
Re-judge scores: 2.5/2.5/2.5/3/2.5 = 2.60
Verdict: HELD
Largest discrepancy: entry improved but three-story stepped dormitory reads as low blank blocks
footprintProblem: merged

## Re-judge (stage 6)
Three-floor window rhythm now on all elevations and mission-arch entry reads (az270); stepped parapets weak, SE arcade illegible beyond arch, mass remains huge low slabs with dense X-sharded windows. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: three-story stepped dormitory still reads as merged low slabs
footprintProblem: merged
