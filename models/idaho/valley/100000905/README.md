---
nrhp_ref: '100000905'
name: Payette Lakes Club
state: idaho
county: valley
city: McCall
address: 1585 Warren Wagon Rd.
gers_id: 3b6fb2cf-6518-4063-8c9c-2c487c5a82e9
overture_version: 4
status: finished
held_reason: null
lon: -116.1275569
lat: 44.9239277
eave_height_m: 9.0
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000905.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000905.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000905
sculpt: sculpt.py
anchor:
  lon: -116.1275569
  lat: 44.9239277
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000066bb421f2c085dc014e97e4e417646404f7974232c085dc027bc04a73e7646408c2d043928085dc05740a19e3e764640a46fd23428085dc0fc8c0b0742764640e692aaed26085dc02c11a8fe41764640161747e526085dc01efb592c4576464015e3fc4d28085dc0ee76bd34457646402d25cb4928085dc0e1606f6248764640021077f52a085dc0b1dcd26a48764640d28bdafd2a085dc00c90680245764640d27135b22b085dc00c90680245764640a2ed98ba2b085dc014e97e4e4176464066bb421f2c085dc014e97e4e41764640
  bbox:
  - -116.127694
  - 44.923786
  - -116.127374
  - 44.924085
publishable: true
footprint_problem: one-of-several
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000905 — Payette Lakes Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

1914-15 Payette Lakes Club/Inn: three-story side-gabled wood-frame T plan, main section 33x100 ft, three front-facing (east/lake) gables, jerkinhead north/south ends with six large wooden brackets each, cross-gable brackets, steep corrugated-metal roof (orig. shingles), wide eaves/exposed rafter tails, gabled dormers (seven east), 34x16 ft recessed front porch under cross-gable on eight square timbers with low balustrade, multi-light casements/French doors/double-hung multi-light, clapboard with board-and-batten gable ends, SW kitchen ell 22x24 ft, brick chimneys. Photos viewed: east/southeast elevations, dark stained siding, white shutters, metal roof; roof plan figure also viewed.

## Match decision

Top candidate score 90 point-in-footprint, 595 m2 T/complex outline 33x25 m vs documented main 30.5x10.1 m plus ell/porch; decisive margin. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.1275569, 44.9239277), never the NRHP point
(-116.12761767299997, 44.923970344000054). Chosen candidate score 90.0, dist 0.0 m,
area 594.8 m2, evidence ['point-in-footprint', 'dist 0.0m'].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.5x10.1 m block on footprint axes (u at 90°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 9.0 m / total 13.8 m from nomination form, documented dimensions
and photo proportion. Wall [0.3, 0.2, 0.14, 1], roof [0.72, 0.74, 0.72, 1], accent [0.88, 0.85, 0.78, 1], texture wood.
Gaps: Dormer count east seven per text, west reduced; ell position SW per text. Mapillary not used — NPS text/photos were sufficient.

## Fix note

Stage-5 fix (2026-12-30): east/lake front = -v face, main 33x100 ft section along u, SW kitchen ell; jerkinhead north/south ends with six large stepped brackets each; three front-facing cross-gables (centre over recessed porch + two side) each with six brackets; seven east dormers (three west, reduced); French doors with transoms, casements with white shutters, plain dark sash; porch on eight square timbers with balustrade, deck and steps seated, rafter tails, flagpole.
Rounds now include `rounds/stage-5.gltf` (= candidate).

## Judge reviews

# Independent judge — 100000905

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Jerkinhead ends, three front-facing cross-gables and their large brackets are missing/simplified, dormers are six rather than seven east, and fenestration is a regular grid rather than the documented multi-light casement/French-door mix.
footprintProblem: complex

Three-story dark wood T plan at documented 33x100 ft main section, steep metal roof, recessed porch on square timbers, SW ell, dormers and brick chimneys match exterior photos/plan; point-in footprint.
Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Jerkinheads, three cross-gables and seven east dormers now present, but large eave brackets are illegible at render scale and porch timbers overcount/splay versus the eight square timbers documented.
footprintProblem: complex
