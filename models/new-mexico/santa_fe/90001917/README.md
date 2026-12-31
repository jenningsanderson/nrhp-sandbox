---
nrhp_ref: '90001917'
name: Wheelwright Museum of the American Indian
state: new-mexico
county: santa_fe
city: Santa Fe
address: 704 Camino Lejo
gers_id: 64b566d8-b5dc-43b2-8c56-ae9ecf647480
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.92767647
lat: 35.66240316
eave_height_m: 4.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001917
sculpt: sculpt.py
anchor:
  lon: -105.92767647
  lat: 35.66240316
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000c063d3a55a7b5ac0c5313784cfd44140b8f64f815d7b5ac03d7c3e6fcfd44140d0381e7d5d7b5ac0c6095dd3cdd4414017105a0f5f7b5ac0a38f9ec7cdd4414070f9febc5f7b5ac01a9826b6ccd441404befd1d1607b5ac06e9681b9ccd44140756e7fd3607b5ac0d90af54fcbd441401b930f8b627b5ac0eb47d455cbd44140d9d1938d627b5ac0e0b9f770c9d44140a4ef7f91617b5ac0dc3642f5c5d4414081a66fe3607b5ac0fb3b80eac4d44140638dc415617b5ac018271994c4d4414070f9febc5f7b5ac0d2ae9d83c2d4414070896d9c5e7b5ac001b73874c4d4414094a46b265f7b5ac0834d9d47c5d441401d2fee505e7b5ac0bed5dfb7c6d4414023ec25d75e7b5ac02f2f6585c7d44140a0f600825e7b5ac0769373bdc8d44140761893fe5e7b5ac016e75e16c9d44140c916ee015f7b5ac0755f2926cad44140134b25975a7b5ac0218fe046cad44140c063d3a55a7b5ac0c5313784cfd44140
  bbox:
  - -105.9278902
  - 35.6621861
  - -105.9274042
  - 35.6625829
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001917 — Wheelwright Museum of the American Indian

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937 Wheelwright Museum, Navajo hooghan form: elongated octagon (N/S sides 30ft, other sides 16.5ft) with truncated pyramidal roof, flat-roofed rectangular east entrance (10.5x12ft, recessed double doors, stacked vigas above) and west extension, adobe-colored monolithic walls/roof, no visible doors/windows from public approach, lower story south, skylight in east roof hip. Photos: octagonal mass, entrance block, pyramidal roof.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `64b566d8-b5dc-43b2-8c56-ae9ecf647480` v3, score 34.4, dist 5.6 m,
area 907.7 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 34.4 dist 5.6m 908m2 unnamed civic; outline merges large modern east/north museum additions with historic octagon at SW portion. Historic hooghan modelled within footprint, additions not modelled as historic fabric.
Anchor = footprint ring vertex-mean (-105.92767647, 35.66240316), never the NRHP point
(-105.92784137499996, 35.66251094200004).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at 1.0°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 4.8 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Rectangular main block replaced by elongated octagonal prism; pointed pyramid replaced by three stepped octagon rings forming the truncated pyramidal hooghan roof; parapet ring, enlarged east door with stacked vigas, modern additions parapet-demoted.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Stepped rings superseded by single smooth truncated-pyramid frustum roof panelized per face, east entrance/stacked vigas at scale, west addition demoted, wall baseColorFactor. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 90001917 Wheelwright Museum of the American Indian (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`90001917-render.png`, 4 azimuths; combined sheet `90001917-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2/1.5/2/3/2 = 2.10
Verdict: HELD
Largest discrepancy: elongated octagonal hooghan form is not readable; historic octagon is swamped by merged modern-addition massing
footprintProblem: merged-modern-additions

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Truncated pyramidal roof is flattened into layered caps, east entrance/stacked vigas are weak, and the blank-wall hooghan identity is lost in a rectangular block.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: merged-modern-additions) -->
footprintProblem: merged

## Re-judge (stage 5)
Elongated octagonal hooghan prism with stepped truncated-pyramid rings and east entrance/stacked vigas now clearly read, fixing identity; rings are wedding-cake-like vs smooth truncated roof and merged modern additions still flank it at scale.
Re-judge scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: octagon fixed but stepped rings over-modelled and merged additions remain large
footprintProblem: merged

## Re-judge (stage 6)
Smooth truncated-pyramid frustum over elongated octagon with east entrance/stacked vigas now reads cleanly; merged side additions remain at scale and entrance detail small. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: merged modern additions still flank the historic octagon
footprintProblem: merged
