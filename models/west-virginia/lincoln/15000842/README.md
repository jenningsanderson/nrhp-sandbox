---
nrhp_ref: '15000842'
name: Lincoln National Bank
state: west-virginia
county: lincoln
city: Hamlin
address: 219 Main St.
gers_id: 611f26c8-c3ad-4ed4-b062-89b43f4972e1
overture_version: 2
status: finished
held_reason: null
lon: -82.10626886
lat: 38.27641664
eave_height_m: 8.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000842.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000842.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000842
anchor:
  lon: -82.10626886
  lat: 38.27641664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ea526d81ce8654c0cd7ffe31632343401f662fdbce8654c0d51a947a60234340f1f09e03cb8654c0f9f6ae415f234340bcdddca9ca8654c0861bf0f961234340ea526d81ce8654c0cd7ffe3163234340
  bbox:
  - -82.1063755
  - 38.2763445
  - -82.1061196
  - 38.2764647
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000842 — Lincoln National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

c.1907 free-standing temple-front Classical Revival bank, rusticated cut sandstone blocks, front-gabled (east) moderately pitched terra-cotta roof with raking cornice, slightly overhanging eaves and wide cornice band, two zoned stories, symmetrical 3-bay east facade with central double entry + transom, tall first-floor windows with heavy stone jack arches/keystones, upper windows with heavy stone lintels/sills, full-height corner pilasters + bay pilasters with two molded capitals each, wide smooth string course between stories (former bank name remnants, lettering not modelled), 1/1 double-hung wood sash; south elevation 6 bays/7 pilasters, no first-floor openings, off-centre upper door to fire escape, basement window; north 6 bays, six first-floor windows + western side door with stoop/shed roof, six second-floor windows; rear west 2 windows+transom first floor, 2 smaller second, basement door/window; interior stone chimney in western roof slope + second chimney on rear ridgeline. Nomination Text read (Section 7); Photos PDF 1 page, exterior photos in Text PDF viewed (east front, west rear).

## Match decision

Top candidate score 90.0, point-in-footprint, 196.6 m2, margin ~70 over next (LC Public Library 20.1, correctly not chosen); 219 Main St., narrow tall temple-front plan E-W. Accepted, high confidence.
Anchor = footprint ring vertex-mean (-82.10626886, 38.27641664),
never the NRHP point [-82.10628151199995, 38.27638389600003]. Footprint 196.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / secondary evidence and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 11.4 m. Eave 8.6 m / total 11.4 m (front gable ridge) from two tall zoned stories + photo proportion; Overture height 6.13 m not used as eave (below two-story stone facade in photos).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# JUDGE — 15000842 Lincoln National Bank

Independent judge (did not sculpt). Evidence: nomination Text Section 7 in cache-wv1 (c.1907 temple-front Classical Revival, rusticated sandstone, front-gabled terra-cotta roof with raking cornice, two zoned stories, symmetrical 3-bay east facade, jack arches/keystones, lintels, full-height pilasters with two capitals, string course, south 6 bays/no first-floor openings, north 6 bays, rear openings, two chimneys); exterior photos in Text; render.png and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | Tall narrow temple-front block, front gable and two zoned stories read correctly; pediment/gable triangle plain, raking cornice not modelled. |
| Openings/bays | 3.5 | East 3-bay, north 6+6, blank south first floor and rear openings follow evidence; north side door overlaps first north window, jack arches/keystones/lintels/sills absent. |
| Features | 3.5 | Pilasters (capitals on east), string course, cornice band, chimneys, steps, stoop and fire-escape platform present; side pilasters lack capitals. |
| Materials/color | 3.5 | Sandstone ashlar + terra-cotta roof correct family; rustication barely reads and stone tone is light/uniform. |
| Footprint fit | 4.0 | Score-90 point-in-footprint, 196.6 m2, E-W rectangle matches temple-front plan; volumes trace footprint extents closely. |

Final scores: 4.0/3.5/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: East/north opening trim is missing the documented heavy jack arches, keystones and lintels, and the north side door collides with the first north bay window.

Specific fix instructions:
- Add jack-arch/keystone lintels over tall first-floor windows and heavy lintels/sills above; add raking cornice on east pediment.
- Shift north side door clear of the six-bay window rhythm or drop the overlapped window; add capitals to side pilasters.
- Regression/detail pass: bay rhythm regular and evidence-based, blank south elevation preserved, no regression; silhouette chimneys/gable correct. No prior judged round.

footprintProblem: none
