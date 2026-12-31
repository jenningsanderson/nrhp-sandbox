---
nrhp_ref: '07000414'
name: Dodge--Bailey House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 3775 Old Santa Fe Trail
gers_id: 5e4b1a6c-68ce-44c0-9cc8-55498c5a0f3a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.92004918
lat: 35.65940689
eave_height_m: 3.9
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000414
sculpt: sculpt.py
anchor:
  lon: -105.92004918
  lat: 35.65940689
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003242d36de47a5ac0d0e2d6ee68d441402125d126e27a5ac0798fd89365d4414015bc32b9e27a5ac07f52488d64d44140573ecbf3e07a5ac0b69f8cf161d44140179a907bdf7a5ac0264ffe9364d4414021e0b5f0e17a5ac09540ef3268d441405d71cc0de17a5ac08e35c8c969d441406fab0fdae17a5ac046dfeef66ad44140fd7964bde27a5ac0b82a3f5f69d44140af946588e37a5ac04755b88a6ad441403242d36de47a5ac0d0e2d6ee68d44140
  bbox:
  - -105.9201922
  - 35.659239
  - -105.9198903
  - 35.6595143
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f3348c60-2df9-427b-8268-8b02445d482f
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000414 — Dodge--Bailey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1940 John Gaw Meem Pueblo/Territorial Revival house (1957 north addition), one-story multi-massed earth-colored stucco, flat roofs/parapets, front elevation over 95 ft, set back ~150 ft east of Old Santa Fe Trail on lower Sun Mountain. West-to-east progression garage -> inset portal/service -> living/dining -> bedrooms; nearly square 38x42 ft east block; hierarchy of heights (living/dining highest, bedrooms lower, garage lowest); battered garage corners with wood multi-panel doors and white-painted grille windows; portal over 25 ft with post/corbel structure, viga ends through parapet, carved balusters; oversized 8-ft wood double-hung front window with pediment/dentils; other wood double-hung 8/8, 12/8, 6/8 with pedimented territorial trim, white-painted; north elevation large 12-light dining window flanked by 4-light doors; canales; corner fireplaces. Original 2,229 sq ft excl. garage plus 375 sq ft addition. Photos 1,3,5,7,9 viewed (site/Sun Mountain, portal, oversized window, north French doors, entry).

Nomination availability: Nomination Text digitized and read (Section 7); Photos digitized and viewed. Mapillary not used.

## Match decision

REASSIGNED. Matches file gives this ref the identical NRHP point and sole candidate as Jones (03001411) because both nominations print UTM 13 418580 3953490; that point is the Jones house NE of Santa Fe, not 3775 Old Santa Fe Trail. Address geocode (35.65934,-105.91954) and published coordinates (35.6593609,-105.9202517) place Dodge-Bailey on lower Sun Mountain; in the Overture dump the isolated footprint 5e4b1a6c-68ce-44c0-9cc8-55498c5a0f3a v1 (OpenStreetMap, 325.7 m2, 32.3x17.7 m envelope) sits 19 m from the published coordinates with the next building 118 m away. Area fits 2,229+375 sq ft (242 m2) plus two-car garage; long front (~29 m envelope vs 'over 95 ft') and square east block fit Section 7. The Jones candidate e03bafab was rejected for this ref. Identity assumptive in form (no score from matcher) but convergent by address, isolation, size and plan.
Anchor = footprint ring vertex-mean (-105.92004918, 35.65940689), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted masses in footprint frame (u at -61.4°, envelope 30.0×16.0 m, centre offset (3.15,0.0)).
2. Openings/features: doors/windows per Section 7/photos as specified in sculpt.py.
3. Refinement: portals/bands/chimneys/towers/steps as documented; lettering not modelled.

Heights eave 3.9 m / total 4.3 m: One story with documented height hierarchy: east living block 3.9 m, bedrooms 3.4 m, portal/service 3.3 m, garage 2.9 m. No Overture height.
Gaps/inference: OSM outline is a simplified 11-point ring; battered corners, portal inset depth and 1957 addition junction approximated. Unseen elevations follow documented double-hung rhythm.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Battered garage corner piers, dentil row, canales, baluster rail and thicker portal posts/beam, viga ends at scale on front parapets; pale flat roofs. Identity/anchor unchanged (address reassignment, unverified).
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: 1957 north addition demoted with junction pier, enlarged portal corbels, garage-door panel stiles, living-block junction, denser double-hung rhythm; address-reassignment identity/anchor still unverified.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 07000414 Dodge--Bailey House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`07000414-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Identity rests on address reassignment (copied Jones UTM); portal/viga detail is token
footprintProblem: offset

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Multi-massed progression, height hierarchy, portal and oversized front window are legible and white territorial trim is the right accent. But battered garage corners, carved balusters, dentils and canales are absent, and the footprint was reassigned from the copied Jones point to Sun Mountain by address, so anchor remains unverified.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photos. Battered garage piers, dentils, canales, baluster rail, portal posts/beam and viga ends added (az215/305). Identity still address reassignment from copied Jones point, anchor unverified.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Identity rests on address reassignment; anchor unverified
footprintProblem: offset

## Re-judge (stage 6)
Candidate == stage-6; render vs contact photos. Demoted 1957 addition/junction piers, enlarged portal corbels, garage stiles and denser double-hung rhythm present, but detached canales float (az35/125) and identity is address reassignment with anchor unverified.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Identity rests on address reassignment; anchor unverified
footprintProblem: offset
