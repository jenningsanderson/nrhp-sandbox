---
nrhp_ref: 78002715
name: Scowcroft Warehouse
state: utah
county: weber
city: Ogden
address: 23rd St.
gers_id: 405a2d76-0981-4189-882d-e40446c3830d
overture_version: 3
status: finished
held_reason: null
identity_held: false
lon: -111.97823222
lat: 41.22442875
eave_height_m: 16.5
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002715.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002715.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002715
anchor:
  lon: -111.97823222
  lat: 41.22442875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000642717be99fe5bc0233f2ce5c69c4440fbfe72d2a0fe5bc011305f03c79c444084cb74f9a0fe5bc0408864c8b19c44403fbb8d179cfe5bc04c9242b4b19c4440ecbc32149cfe5bc0279c82a1b39c4440c38b74f599fe5bc057201f99b39c444034d18cea99fe5bc0a7069acfb99c44405ffa4d1798fe5bc06b4a0dc8b99c4440acdcb01298fe5bc09a0af148bc9c4440c35d62d199fe5bc04007a74fbc9c4440642717be99fe5bc0233f2ce5c69c4440
  bbox:
  - -111.9785751
  - 41.2241731
  - -111.9780318
  - 41.2248234
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002715 — Scowcroft Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Text + Photos PDFs fetched to cache-ut12, Section 7 read, photo p.1 viewed.

## Evidence

Scowcroft Warehouse: four-story 120x206 ft brick box, stone foundation, regular rows of tall segmentally-arched 2/2 windows, horizontal brick banding first story, slight corner/north-entry tower extensions with corbeled dentil cornice, stepped north cornice, 4-ft parapet. Photo p.1 viewed (north front, dense regular bays).

## Match decision

Point-in, score 90.0, 2585 m2; trace 45x72 m oversize vs documented 37x63 m - model inset to documented size, accepted.
Anchor = footprint ring vertex-mean (-111.97823222, 41.22442875),
never the NRHP point [-111.97836963799995, 41.22473635000006]. Footprint 2585.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Candidates considered: [(90.0, 0.0, 2585.0, None), (0.0, 54.6, 799.9, None), (0.0, 103.0, 957.2, None), (0.0, 133.4, 1519.5, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 16.5 m, total 17.8 m. Eave 16.5 m, total 17.8 m from Section 7/photos scale vs footprint; Overture height 12.36362361907959 floors 4.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Judge reviews

# Judge review - 78002715 — Scowcroft Warehouse

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Window density is higher/smaller than photo's sparse tall segmental-arch windows and north-entry/corner tower extensions with dentil cornice are weak; one facade partly blank in az180.
footprintProblem: none
Fix instructions: Match documented bay count/window size, strengthen corner towers, stepped north cornice and 4-ft parapet.
Regression check: No regression: regular arched bays improved stage2->3 (tri count 3540->10576 panelization); candidate==stage-3.
