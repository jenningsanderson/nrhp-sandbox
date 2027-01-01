---
nrhp_ref: '80001245'
name: Tift County Courthouse
state: georgia
county: tift
city: Tifton
address: Courthouse Sq.
gers_id: 1aa6ae83-111e-46fd-a24e-467feaf33649
overture_version: 3
status: finished
held_reason: null
lon: -83.5079759
lat: 31.45441992
eave_height_m: 11.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001245
sculpt: sculpt.py
anchor:
  lon: -83.5079759
  lat: 31.45441992
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004106973380e054c0d56afe4e49743f402a5437177fe054c0059ceff153743f404087f9f282e054c008bd48b258743f4076f97bce82e054c06791370a5a743f4086d162df84e054c08f4c2c955c743f4050cf712486e054c02ac6f99b50743f404106973380e054c0d56afe4e49743f40
  bbox:
  - -83.5081874
  - 31.4542436
  - -83.507757
  - 31.4545377
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 80001245 — Tift County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Beaux Arts Classicism courthouse, H-shaped plan, Ionic tetrastyle entrance with two-story white stone columns against cream brick, 'Tift County Courthouse' cut in stone at third story over columns, cartouche flanked by lion heads at roofline, steps to recessed porch with round-arch windows and small balcony over main doorway, decorative brick quoins, triple windows in corner pavilions with bracketed/radiating lintels. Photos PDF not digitized; text-only.

## Match decision

Chosen GERS `1aa6ae83-111e-46fd-a24e-467feaf33649` v3, score 130.0, dist 0.0 m,
area 727.2 m², sources OpenStreetMap, Microsoft ML Buildings, margin 117.3.
score 130.0 point-in-footprint, name-sim 1.00, dist 0, area 727.2 m2, margin 117.3.
Anchor = footprint ring vertex-mean (-83.50797590, 31.45441992), never the NRHP point
(-83.50781866299997, 31.45440640100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -19.7°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/clocks as
   documented; lettering/clock hands not modelled.

Heights eave 11.0 m / total 12.2 m. Eave 11m/parapet 12.2m from three-story form; Overture height 6.0m rejected as under-read.
Palette WALL [0.82, 0.76, 0.64, 1] / ROOF [0.35, 0.34, 0.33, 1] / ACCENT [0.9, 0.88, 0.82, 1],
texture brick, from evidence above. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text-only, as labelled) were the evidence.

## Judge reviews

# Judge review - 80001245 (Georgia j-ga11, independent judge, local only)

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: H-shaped plan is not readable (solid rectangular slab with shallow pavilion strips) and the Ionic tetrastyle columns are unevenly paired, against the text-only Beaux Arts description
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7/description + photos from cache-ga11 (text-only where Photos PDF not digitized), candidate.gltf render via pipeline/render_gltf_png.py vs stage-1, README match decision. Independent judge j-ga11, separate from sculptor, LOCAL ONLY; sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

TEXT-ONLY (Photos PDF not digitized). Cream-brick mass, white-stone tetrastyle entrance, entablature, inscribed stone band, balcony over the doorway, cartouche/lion-head blocks, recessed round-arch porch windows and three-story corner-pavilion windows are attempted, and identity is secure (score 130, point-in, name match). But corner pavilions carry two windows per floor, not the documented triple windows; decorative brick quoins are absent; column spacing (-2.7/-0.9/4.5/6.3) reads as two pairs flanking a void rather than a tetrastyle; and the flat parapet roof gives no Beaux Arts roofline beyond the cartouche blocks. Cream brick/white stone palette is correct.
Regression/detail check: windows regular in rows, cartouche is a block not a statue, no chimneys/dormers/signage lettering invented. Stage-3 columns/balcony/cartouche are evidence-based but need spacing/plan legibility, not more ornament.

## Re-judge rj-ga11 (independent re-judge, separate from sculptor/fixer, LOCAL ONLY)

Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: H-plan recess and tetrastyle now read, but the low hip roof/parapet slab dominates the massing and the entry steps render detached from the columns
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified byte-identical to rounds/stage-5.gltf; rendered candidate and stage-3 with pipeline/render_gltf_png.py and compared against nomination Section 7/photos cache-ga11 and stage-3 for regression. Sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

TEXT-ONLY (Photos PDF not digitized). Stage-5: evenly spaced Ionic tetrastyle centred on the recessed porch, triple windows in each corner pavilion on all three floors, quoin strips at pavilion corners, entablature, inscribed stone band (lettering not modelled), balcony over doorway, cartouche/lion-head blocks at roofline, recessed round-arch porch windows. Cream brick/white stone palette correct; identity secure (score 130, point-in, name match). Deductions: bracketed/radiating lintels generic, quoins are plain strips, roofline beyond cartouche is a flat parapet/hip slab.

Regression/detail check: Regression vs stage-3: column spacing/triple windows/quoins are text-based improvements, windows regular in triples, cartouche is a block not a statue, no chimneys/dormers/lettering invented.
