---
nrhp_ref: 82004846
name: Bradshaw, George, House and Joshua Salisbury/George Bradshaw Barn
state: utah
county: cache
city: Wellsville
address: 73 S. Ceneter St.
gers_id: f015f95e-f9f2-4af4-9b76-9e138f308e4f
overture_version: 2
status: finished
held_reason: null
lon: -111.9353766
lat: 41.63767422
eave_height_m: 3.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004846.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004846.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004846
anchor:
  lon: -111.9353766
  lat: 41.63767422
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000060f93dfbdbfb5bc07862d68ba1d14440234be658defb5bc0a71485a7a1d144406a3f6370defb5bc04a1ef4119dd14440a7edba12dcfb5bc0b02b1cf79cd1444060f93dfbdbfb5bc07862d68ba1d14440
  bbox:
  - -111.9354516
  - 41.6376027
  - -111.9353016
  - 41.6377458
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004846 — Bradshaw, George, House and Joshua Salisbury/George Bradshaw Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1903 two-story brick Second Empire house, side-hall plan, dark red brick 1st story on ashlar foundation, yellow-brick water table/segmental arches/diamond window, bellcast shingled mansard encasing 2nd floor, dormers all sides with ogee pediments + patterned shingling, white plain cornice, Tuscan-column hipped front porch, double-paneled door, hipped 1-story shiplap rear addition; stone barn/carriage house to rear is second contributing building, not modelled. Photo p.1 viewed (mansard, dormers, porch). Front taken west to Center St (inference).

## Match decision

Point-in-footprint, score 90.0, margin 80.6; accepted (house only; barn flagged, not modelled).
Anchor = footprint ring vertex-mean (-111.9353766, 41.63767422),
never the NRHP point [-111.93536326599997, 41.63771684000005]. Footprint 185.9 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 8.4 m. Mansard second story scaled from photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# JUDGE — 82004846 Bradshaw, George, House and Joshua Salisbury/George Bradshaw Barn (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Point-in-footprint score 90; house only, barn flagged not modelled.

Final scores: 4/3/3/4/4 = 3.60
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3)
Verdict: PASS
Largest discrepancy: Mansard dormers only on front; ogee pediments/patterned shingling and yellow-brick diamond window missing; rear addition blobby.
footprintProblem: none
Fix instructions: Dormers all sides with ogee pediments, diamond window, water table/arches.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.
