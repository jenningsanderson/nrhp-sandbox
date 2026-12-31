---
nrhp_ref: '15000977'
name: Grantham-Edwards-McComb House
state: delaware
county: new_castle
city: New Castle
address: 217 Park Ave.
gers_id: 23b0e7fb-f51e-4fed-8ca9-3826ae820c36
overture_version: 1
status: finished
lon: -75.61434517142857
lat: 39.64825201428572
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000977.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000977.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000977
anchor:
  lon: -75.61434517142857
  lat: 39.64825201428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ef963f3a50e752c004dc9843f7d24340c6be092a4fe752c0f136250ffad243405e5a1eb553e752c0aeabb827fed24340f3d13d4654e752c0252a0aaafcd243402a3927f650e752c0eba7ffacf9d24340f439d27451e752c087ce215ff8d24340ef963f3a50e752c004dc9843f7d24340
  bbox:
  - -75.6145187
  - 39.6481709
  - -75.6142068
  - 39.6483812
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000977 — Grantham-Edwards-McComb House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + exterior photos pp.35-38 viewed (embedded; Photos PDF placeholder). 'two-and-a-half story, Federal Style brick dwelling ... entire exterior covered with white stucco'; 'main block five bays', 'ell eight bays on both longitudinal sides', 'side gable roof of main block flanked by single interior chimney on both ends', 'four pedimented gabled dormers line the roof of the ell' (SW), six-over-six sash with shutters, SE facade central pedimented door, grey asphalt shingles.

Match decision: Top candidate chosen: exact Overture name, score 53.3, dist 11.7 m, area 200.6 m2. L footprint = Period I main block u2.5..10/v-4.6..6.4 + long ell u-17.5..2.5/v0.5..6.4, matching Sec.7 plan.
Identity confidence: confident (exact name, L plan matches). Chosen GERS 23b0e7fb-f51e-4fed-8ca9-3826ae820c36 v1,
score 53.3, dist 11.7 m, area 200.6 m2,
Overture height None, sources ['OpenStreetMap'], name 'Grantham-Edwards-McComb House',
evidence ['dist 11.7m', "name-sim 1.00 'Grantham-Edwards-McComb House'"]. NRHP point [-75.61417099999994, 39.648100000000056] (never the anchor).
Anchor = footprint ring vertex-mean (-75.61434517142857, 39.64825201428572), unverified.
No Mapillary used.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/dormers/shutters as documented; lettering not modelled.

Form: 2.5-story white-stucco Federal main block + long 8-bay ell, dormers, end chimneys.
Heights: eave 6.0 m, total 8.6 m. Main eave 6.0/ridge 8.6 m, ell eave 5.8/ridge 8.0 m from photos (2.5 stories, shallow gables); no Overture height.
Footprint problem: none.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 15000977 (Delaware New Castle tranche NJ4, wave 1)

Separate critical judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ4/ and compared against cached nomination text/photos (cache-NC4) and sculpt.py/README. Note the isometric renderer ignores textures and its painter sorting can hide far-side openings, so materials/openings were also checked in sculpt.py.

Final scores: 4.0/4.0/3.5/4.0/4.5 = 4.0
Verdict: PASS
Largest discrepancy: Ell windows lack the black shutters that are prominent on both ell elevations in the photos.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Massing: 2.5-story five-bay main block plus long eight-bay ell in L plan matches Section 7 and exterior photos; shallow gables and end chimneys correct. Openings: regular five-bay main front with central door and eight-bay ell rhythm both longitudinal sides, aligned floors, no irregular regression. Features: four pedimented ell dormers on SW slope (plus two NE), chimneys and main-front upper shutters present; ell shutters and pedimented door surround missing. Materials: white stucco over brick, grey shingles and black shutters match. Footprint: exact-name L footprint matching the documented plan. Identity confidence: confident (exact Overture name, L plan converges with text/photos).
