---
nrhp_ref: '80001222'
name: Pike County Courthouse
state: georgia
county: pike
city: Zebulon
address: Courthouse Sq.
gers_id: a2096c60-66d4-4637-95a0-e758613ffe70
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.34206088
lat: 33.10257078
eave_height_m: 8.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001222
sculpt: sculpt.py
anchor:
  lon: -84.34206088
  lat: 33.10257078
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000021e0b5f0e11555c0899c1958228d4040e00731e1e11555c0642a583e268d4040c2bdd7b5e21555c0c9659247268d404019816731e71555c0168d1079268d4040667ad33ee71555c0837d8516238d40403d43ddace61555c07140a610238d40402b1d07b9e61555c01949ccfd1f8d404001b562c9e61555c0271d9bd31b8d40400234000ae41555c0392c68b51b8d404044f57b07e41555c027a7d13f1c8d4040fd063763e21555c05d305d2d1c8d40401b4ef454e21555c0852dd1b41f8d404057f3774ae21555c0dd9a745b228d404021e0b5f0e11555c0899c1958228d4040
  bbox:
  - -84.3422391
  - 33.1024081
  - -84.3419116
  - 33.1027366
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001222 — Pike County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1895 Romanesque two-story painted-brick courthouse, compact exterior with four gabled pavilions, projecting clock tower (top replaced smaller after cyclone), large round-arch front entry, segmental-arch first-floor windows, round-arch second-floor windows with ornamental keystones, some chimneys remain. Photos PDF not digitized; text-only.

## Match decision

Chosen GERS `a2096c60-66d4-4637-95a0-e758613ffe70` v4, score 130.0, dist 0.0 m,
area 942.6 m², sources OpenStreetMap, Microsoft ML Buildings, margin 105.0.
score 130.0 point-in-footprint, name-sim 1.00, dist 0, area 942.6 m2, margin 105.0 over 57.2 m2 neighbour.
Anchor = footprint ring vertex-mean (-84.34206088, 33.10257078), never the NRHP point
(-84.34217593399995, 33.10251685000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/clocks as
   documented; lettering/clock hands not modelled.

Heights eave 8.0 m / total 16.0 m. Eave 8m/pavilion ridge 11m/tower 16m from two-story form; Overture height 9.08m corroborates eave/ridge zone, tower taller.
Palette WALL [0.78, 0.72, 0.64, 1] / ROOF [0.28, 0.29, 0.32, 1] / ACCENT [0.22, 0.24, 0.28, 1],
texture brick, from evidence above. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text-only, as labelled) were the evidence.

## Judge reviews

# Judge review - 80001222 (Georgia j-ga11, independent judge, local only)

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: projecting clock tower and large round-arch front entry are not legible as the front focus (tower reads as a small hipped block in the west notch, front orientation inferred) against the text-only Romanesque description
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7/description + photos from cache-ga11 (text-only where Photos PDF not digitized), candidate.gltf render via pipeline/render_gltf_png.py vs stage-1, README match decision. Independent judge j-ga11, separate from sculptor, LOCAL ONLY; sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

TEXT-ONLY (Photos PDF not digitized). Two-story painted-brick mass with four gabled pavilions, hip/gable roofs, arched windows both floors, chimneys, clock disc and entry arch are present in kind, and identity is secure (score 130, point-in-footprint, name match, 942.6 m2). However pavilion/main roofs merge into a sprawling cross mass, first-floor segmental arches are modelled as round arches like the second floor, keystones are absent, chimney count (four) is invented from 'some remain', and the replacement smaller tower top is a plain pyramid with no readable clock stage. Painted-brick tan/dark-roof palette is plausible but roof colour is inferred.
Regression/detail check: window bays regular on all elevations; tower cap is a pyramid roof, not a spire/statue, chimneys present, no signage/dormers invented. Stage-3 bands/clock/chimneys do not over-complicate, but do not resolve front/tower legibility.

## Re-judge rj-ga11 (independent re-judge, separate from sculptor/fixer, LOCAL ONLY)

Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: clock tower now projects but its smaller replacement top reads as a flat truncated block with a sunken inset pyramid and the clock stage is barely legible in render, on a text-only record with inferred front orientation
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified byte-identical to rounds/stage-5.gltf; rendered candidate and stage-3 with pipeline/render_gltf_png.py and compared against nomination Section 7/photos cache-ga11 and stage-3 for regression. Sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

TEXT-ONLY (Photos PDF not digitized). Stage-5: tower projects clear of the west notch with clock discs/bands, large round-arch entry, segmental (rectangular) first-floor vs round-arch second-floor windows, chimneys reduced to two for 'some remain', main hip lowered below pavilion gables. Four gabled pavilions and painted-brick mass are present and identity is secure (score 130, point-in, name match). Still sprawling/merged pavilion roofs, keystones not readable, roof colour inferred, front legibility depends on the inferred west orientation.

Regression/detail check: Regression vs stage-3: tower/entry/clock emphasis is evidence-based, window bays regular, pyramid cap is a roof not a spire/statue, no signage/dormers invented; no complexity without evidence.
