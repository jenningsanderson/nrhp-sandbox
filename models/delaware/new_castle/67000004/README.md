---
nrhp_ref: '67000004'
name: Corbit-Sharp House
state: delaware
county: new_castle
city: Odessa
address: SW corner of Main and 2nd Sts.
gers_id: dd5c15fd-7142-41f2-9ee3-7b8273fd1ccd
overture_version: 1
status: finished
lon: -75.65709938888888
lat: 39.453832222222225
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/67000004.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/67000004.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/67000004
anchor:
  lon: -75.65709938888888
  lat: 39.453832222222225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005ff70c970bea52c0944f8f6d19ba4340d5dc1b8d0dea52c0ce8f1a6e1bba43404c38f4160fea52c0069bdfd517ba4340e19ba6cf0eea52c0717fe48c17ba43409ed4f25e10ea52c0f05014e813ba4340405c284f0fea52c07f9b6ad212ba4340f37ffdc60dea52c060d2736616ba4340110f72280dea52c02a638dc415ba43405ff70c970bea52c0944f8f6d19ba4340
  bbox:
  - -75.6572492
  - 39.4536994
  - -75.6569574
  - 39.4539621
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 4.0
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

# 67000004 — Corbit-Sharp House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text + Photos pp.1-4 viewed. 'two-and-a-half story brick structure, 46 feet long and 36 feet deep, Flemish bond, molded water table, granite beltcourse and carved granite window lintels, pedimented doorway with arched transom, white paneled shutters lower / green louvered blinds second story, cornice with mutule blocks under low hipped roof, arched dormer windows front, lattice railing around roof deck between massive capped chimneys, two-story brick kitchen wing on south end added prior to 1800.' Photos: five-bay east front, two arched dormers, wing to left.

Match decision: Top candidate chosen despite NRHP point 214.1 m away: exact Overture name 'Corbit-Sharp House', polygon-overlap 1.00, score 55.0, area 280.8 m2. Footprint = main block u-1.8..13.0 (14.8 m ~46 ft) x v-5.9..6.3 (12.2 m ~36 ft) + kitchen wing u-16.3..-1.8/v-2.0..4.6. Locator point is displaced; identity by name+polygon.
Identity confidence: confident (exact name + polygon overlap; locator point displaced). Chosen GERS dd5c15fd-7142-41f2-9ee3-7b8273fd1ccd v1,
score 55.0, dist 214.1 m, area 280.8 m2,
Overture height None, sources ['OpenStreetMap'], name 'Corbit-Sharp House',
evidence ['polygon-overlap 1.00 of footprint', "name-sim 1.00 'Corbit-Sharp House'"]. NRHP point [-75.65780271709454, 39.45182383141955] (never the anchor).
Anchor = footprint ring vertex-mean (-75.65709938888888, 39.453832222222225), unverified.
No Mapillary used.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/shutters as documented; lettering not modelled.

Form: 2.5-story Flemish-bond brick Georgian, low hip roof + deck, arched dormers, kitchen wing.
Heights: eave 7.0 m, total 10.6 m. Main eave 7.0/hip top 9.8 m, chimneys 10.6 m, wing eave 5.6/ridge 7.8 m from photos; no Overture height.
Footprint problem: none; NRHP point 214 m off, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 67000004 (Delaware New Castle tranche NJ4, wave 1)

Separate critical judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ4/ and compared against cached nomination text/photos (cache-NC4) and sculpt.py/README. Note the isometric renderer ignores textures and its painter sorting can hide far-side openings, so materials/openings were also checked in sculpt.py.

Final scores: 4.5/4.0/4.0/4.0/4.5 = 4.2
Verdict: PASS
Largest discrepancy: Pedimented doorway with arched transom simplified to a plain arched door, and dormers rectangular rather than arched.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Massing: 2.5-story main block at documented 46x36 ft under a low hip roof with deck, plus lower two-story kitchen wing, matches front/rear photos. Openings: regular five-bay east front, aligned side bays and wing windows; no irregular shapes. Features: two front dormers, massive capped chimneys flanking a railed roof deck, beltcourse/cornice bands, white lower and dark-green upper shutters all present; door pediment/transom detail simplified. Materials: Flemish-bond red brick palette and grey roof correct. Footprint: exact-name footprint, main/wing split and dims converge with text (NRHP locator point displaced, not used). Identity confidence: confident (exact Overture name plus polygon overlap and dimension match).
