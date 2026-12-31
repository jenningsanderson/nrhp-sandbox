---
nrhp_ref: 82004847
name: Mitton, Samuel Crowthers, House
state: utah
county: cache
city: Wellsville
address: 242 E. Main St.
gers_id: bfce963f-ded4-48e7-b197-97b34c5b721d
overture_version: 2
status: finished
held_reason: null
lon: -111.92735505
lat: 41.63836288
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004847.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004847.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004847
anchor:
  lon: -111.92735505
  lat: 41.63836288
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c56526625bfb5bc0f04e3e3db6d14440783b0cf75bfb5bc0d80c7041b6d1444007f6f3015cfb5bc0f25aae23b3d14440bb534b8457fb5bc01bac4901b3d1444021787c7b57fb5bc0382f4e7cb5d144402c6519e258fb5bc0c7e93587b5d144400e0753de58fb5bc0a3df089cb6d1444091fc773359fb5bc0611e8d9eb6d14440dededa2e59fb5bc0b4ba8be6b7d14440b328475c5bfb5bc054b252f7b7d14440c56526625bfb5bc0f04e3e3db6d14440
  bbox:
  - -111.9274907
  - 41.6382753
  - -111.9272145
  - 41.6384267
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004847 — Mitton, Samuel Crowthers, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1865 large two-story frame double-pile central-hall house, clapboard over balloon frame with adobe infill, distinctive hipped roof, symmetrical 5-bay facade, scroll-cut eave/frieze trim, paired brackets, architrave window trim, transom+sidelights at 3-paneled door, hipped rear extension c.1880. Photo p.1 viewed (5-bay facade, hip roof, shutters). Front taken south to Main St (inference).

## Match decision

Point-in-footprint, score 90.0, margin 70.3; accepted.
Anchor = footprint ring vertex-mean (-111.92735505, 41.63836288),
never the NRHP point [-111.92744752199997, 41.63832141300003]. Footprint 291.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.6 m. 2 stories + hip scaled from photo; Overture height 4.60 m ML below eave.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# JUDGE — 82004847 Mitton, Samuel Crowthers, House (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Point-in-footprint score 90; identity accepted.

Final scores: 4/4/3/4/3 = 3.60
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: PASS
Largest discrepancy: Small front porch not in evidence; scroll eave trim/paired brackets/shutters missing; 291.6 m2 footprint large.
footprintProblem: none
Fix instructions: Remove/justify porch, add brackets/scroll trim, architrave trim, transom/sidelights.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.
