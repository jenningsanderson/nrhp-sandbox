---
nrhp_ref: '80003290'
name: Plaza Court
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1100 Classen Dr.
gers_id: 144c592e-2726-4b77-9b1a-0540a35b1e8f
overture_version: 1
status: finished
held_reason: null
lon: -97.52148004
lat: 35.47972282
eave_height_m: 8
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003290
sculpt: sculpt.py
anchor:
  lon: -97.52148004
  lat: 35.47972282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000590520a45d6158c0ec3191d26cbd41408b42812d656158c0ec3191d26cbd414091306711656158c0994ddb1a6cbd4140ce6e2d93616158c0ba36af4566bd41407bb5edc5616158c0f66805e165bd4140abb2ef8a606158c02092c60d64bd41401e914a0c5d6158c00b20216f5ebd41404225ae635c6158c0585b0c795fbd41409b3f016f5c6158c0e7a8a3e36abd4140590520a45d6158c0ec3191d26cbd4140
  bbox:
  - -97.5218004
  - 35.4794444
  - -97.521264
  - 35.4798835
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003290 — Plaza Court

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick/stucco wedge shopping court c.300 ft along Classen, 60 ft ends/160 ft mid with triangular rear projection and later roof parking; clay-tile roof painted gold, flame-top finials/knob peaks, curved entry canopies, classical urn relief, arched openings, large ground glass; PLAZA COURT roof sign in photo.

## Match decision

Chosen GERS `144c592e-2726-4b77-9b1a-0540a35b1e8f` v1, score 90.0, dist 0.0 m,
area 1290.8 m², candidate name None, sources ['OpenStreetMap'].
Wedge footprint only partly captures 300 ft court/parking addition; flagged complex.
Anchor = footprint ring vertex-mean (-97.52148004, 35.47972282), never the NRHP point
(-97.52134121599994, 35.479558363000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted 63.1×42.6 m block (u at -205°, front at +v), roof form per nomination/photo.
2. Openings/features: 12 front bays, 5 side bays, 2 floor(s), arch openings, centred entry.
3. Refinement: documented features (sign,finials,canopy); sign lettering not modelled.

Heights eave 8 m / total 10.5 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003290 Plaza Court
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story brick/stucco wedge shopping court c.300 ft along Classen, 60 ft ends/160 ft mid with triangular rear projection and later roof parking; clay-tile roof painted gold, flame-top finials/knob peaks, curved entry canopies, classical urn relief, arched openings, large ground glass; PLAZA COURT roof sign in photo. Model: 1. Massing: footprint-rooted 63.1×42.6 m block (u at -205°, front at +v), roof form per nomination/photo. 2. Openings/features: 12 front bays, 5 side bays, 2 floor(s), arch openings, centred entry. 3. Refinement: documented features (sign,finials,canopy); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 1290.8 m², candidate name None, sources ['OpenStreetMap']. Wedge footprint only partly captures 300 ft court/parking addition; flagged complex. Anchor = footprint ring vertex-mean (-97.52148004, 35.47972282), never the NRHP point (-97.52134121599994, 35.479558363000024). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: residual: footprint complex per README match record; modelled portion/identity needs footprint verification (mitigated by stage-5 features credit; secondary detail remains simplified, footprint fit 3)
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Two-story brick/stucco wedge shopping court c.300 ft along Classen, 60 ft ends/160 ft mid with triangular rear projection and later roof parking; clay-tile roof painted gold, flame-top finials/knob peaks, curved entry canopies, classical urn relief, arched openings, large ground glass; PLAZA COURT roof sign in Stage-5 fix components: arch, sign, reveals (evidence-supported: arch, sign, reveals; unsupported/generic: none); triangles 2170->2216, bbox [76.3, 10.5, 66.6]->[76.3, 10.5, 66.6] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
