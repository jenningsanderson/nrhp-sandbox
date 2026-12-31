---
nrhp_ref: '85002107'
name: Rosedale
state: delaware
county: new_castle
city: Middletown
address: Rt. 437
gers_id: 39f6bae1-8033-4fca-aad6-86b760db9fdb
overture_version: 2
status: finished
lon: -75.7453009642857
lat: 39.4597936
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002107
anchor:
  lon: -75.7453009642857
  lat: 39.4597936
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000007a97416bb4ef52c0852348a5d8ba434056e938c8b5ef52c0852348a5d8ba4340fce5eeceb5ef52c0aa752c00d7ba4340d355702eb4ef52c080249122d7ba434086730d33b4ef52c045b0bb8ad6ba43400b8f47bab0ef52c07a67599cd6ba4340b274f4aeb0ef52c02ae67ba1dbba434058cdcefdb0ef52c02ae67ba1dbba4340ffb27bf2b0ef52c0b8dcaa35deba4340daa84e07b2ef52c09a67db1fdeba43408dc6eb0bb2ef52c0b986be60dcba4340045372f3b2ef52c09b11ef4adcba43405d56bcecb2ef52c07dde9e31ddba4340d3b19476b4ef52c07dde9e31ddba43407a97416bb4ef52c0852348a5d8ba4340
  bbox:
  - -75.7454717
  - 39.4596723
  - -75.7451589
  - 39.4599063
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002107 — Rosedale

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

"main house, rectangular in plan, measures approximately 45 feet by 25 feet, with five bays forming a symmetrical facade"; "brick laid in common bond. All the brick has been painted white"; "gable roof, covered with slate"; "two dormers on the facade"; central door with "recessed semi-circular fanlight"; NE ell with "two evenly spaced doors ... each with a small veranda type porch" (Sec.7). Photos pp.1,3,9,11 viewed.

Identity confidence: confident — exact name + published coordinates/address match named footprint; NRHP point offset 251 m. Chosen GERS 39f6bae1-8033-4fca-aad6-86b760db9fdb v2,
score 25.0, dist 251.3 m, area 474.0 m2,
Overture height 4.710806846618652, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Rosedale',
evidence ["name-sim 1.00 'Rosedale'"]. Top candidate was 1c9d6765-0dca-467f-a8c0-9c7b8316e148 score 90.0,
dist 0.0 m, area 323.4 m2, name None.
NRHP point [-75.74493201299998, 39.46217158500008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7453009642857, 39.4597936), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: White-brick main block + east ell + low south/west rear-wing bar filling merged footprint; dormers, belt course/water table, verandas.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.0 m, total 9.0 m. Two-story main block 45x25 ft in text; eave 6.0/ridge 9.0 m from Photos pp.1,3,11; Overture height 4.71 m below ridge.
Uncertainties: Footprint merges main/ell/later wings (474 m2 vs 45x25 ft main); main/ell split and south-bar form inferred from footprint + Photo p.3; red shutters not modelled; anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Stage 5 fix (HELD, judge 3.3, merged footprint): the single 26.5 m one-story
south/west hip-roofed bar (eave 3.1/ridge 4.5) is replaced by low segmented
rear additions per Photo p.3 — west wing eave 2.55/ridge 3.55, recessed link
2.3/2.85, screened porch with wide glazing 2.45/3.05 and low ell link — so
the two-story house + ell dominate; courtyard face of the porch glazed (no
longer blank) and dark shutters added to the north facade (Photos pp.1,3).
Candidate = rounds/stage-5.gltf (cmp verified), render checked.

## Judge reviews

Final scores: 3.0/3.5/3.5/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: The merged footprint's 26.5 m one-story south/west bar and empty courtyard gap dominate the model, dwarfing the compact white-brick house and ell in the photos.
footprintProblem: merged

Separate critical judge NJ27; did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py to judge-scratch-NJ27 and compared with cache-NC27 Photos pp.1,3,9,11 and Section 7.
Justification: Massing/roof 3.0 — five-bay main block (near the documented 45x25 ft) and east ell are recognisable, but the long low hip-roofed south bar is an invented consolidation of later wings/screened porch. Openings/bays 3.5 — symmetrical five-bay north facade, central door with arched fanlight, basement windows and two ell doors are regular; south-bar windows are a generic five-bay rhythm and its north face is blank. Features 3.5 — two facade dormers, belt course, water table, chimneys, steps and ell verandas present; prominent shutters omitted. Materials/color 3.5 — palette WALL white-painted brick [0.92,0.90,0.85], slate-grey roof and red accent match text/photos. Footprint fit 3.0 — model fills the 474 m2 merged main+ell+rear-wings footprint, so proportions are footprint-driven rather than photo-driven.
Identity: confident — exact Overture name 'Rosedale' and published coordinates/address match despite the NRHP point lying 251 m north; identity is not the problem, merged-footprint massing is. No window-regularity regression on the main facade.

## Re-judge NR22 (stage 5)
Re-judge scores: 3.5/4.0/3.5/4.0/3.0 = 3.6
Verdict: PASS
Largest discrepancy: The merged 474 m2 footprint still forces a long, sprawling low rear complex and courtyard gap around the compact 45x25 ft house, with the main/ell/rear-wing split inferred rather than footprint-stepped.
footprintProblem: merged

Independent re-judge NR22; did not sculpt or fix. Verified candidate.gltf byte-identical to rounds/stage-5.gltf (cmp), rendered candidate and stage-3 with pipeline/render_gltf_png.py, compared cache-NC27 Photos pp.1,3,9,11, Section 7, and prior JUDGE.md. Justification: Massing/roof 3.5 — stage-5 segmentation replaces the dominant 26.5 m hip-roofed bar with low west wing, recessed link, screened porch and ell link (eaves 2.3-2.55 m), so the two-story five-bay main block and east ell now carry the silhouette as in Photo p.3; the ell remains long and the rear extent footprint-driven. Openings/bays 4.0 — regular symmetrical five-bay north facade, central door with semi-circular fanlight, basement windows, two ell doors, and now wide screened-porch glazing on both south and courtyard faces; no regularity regression vs stage 3. Features 3.5 — two facade dormers, belt course, water table, chimneys, steps, ell verandas and added dark shutters present; zig-zag bargeboard and semi-elliptical dormer sash not modelled. Materials/color 4.0 — scored from sculpt.py palette/texture, not the beige flat render: WALL white-painted brick [0.92,0.90,0.85] texture brick, slate-grey ROOF [0.30,0.32,0.36], dark-red ACCENT [0.35,0.12,0.10] now used for the red shutters in text/photos. Footprint fit 3.0 — fills the merged main+ell+rear-wings footprint, but proportions remain footprint- rather than photo-driven. Identity: confident — exact Overture name 'Rosedale' matching published coordinates/address despite the 251 m NRHP-point offset; merged footprint, not identity, is the residual defect. Prior largest discrepancy materially addressed, no regression.
