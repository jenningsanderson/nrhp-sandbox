---
nrhp_ref: '10000734'
name: Tonto National Monument Visitor Center
state: arizona
county: gila
city: Gila
address: Arizona State Highway 188
gers_id: ba50a5b2-7764-4b14-bbda-cb865ff33802
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity name-convergence only 190m; photos not digitized
lon: -111.11301485
lat: 33.64507585
eave_height_m: 6.8
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000734.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000734.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000734
sculpt: sculpt.py
anchor:
  lon: -111.11301485
  lat: 33.64507585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c00000042e268d839c75bc06ad37da598d24040d6fac7e73ac75bc088484dbb98d2404064f72eef3bc75bc0a93121e692d2404099f04bfd3cc75bc0d3b0cee792d2404099c239d93cc75bc06faf16e98fd240404091ddbb3cc75bc05e64027e8dd24040b8b06ebc3bc75bc0b7c370bf8dd24040352e77c13bc75bc00441dbc58fd240409af683703bc75bc00441dbc58fd24040232246193bc75bc00441dbc58fd2404000355ab33ac75bc0e59189a592d2404042e268d839c75bc06ad37da598d24040
  bbox:
  - -111.1130975
  - 33.644943
  - -111.1129056
  - 33.645286
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity name-convergence only 190m; photos not digitized
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000734 — Tonto National Monument Visitor Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

1962-64 flat-roofed two-story irregular-plan visitor center, stuccoed concrete block on concrete foundation, stepped facade/roof planes set into canyon slope, portico porch on timber/steel columns along administration wing, stone masonry museum wall/parapet, roof terrace with shade pavilion. Photos PDF not digitized (placeholder); text only.

## Match decision

Chosen GERS `ba50a5b2-7764-4b14-bbda-cb865ff33802` v1, score 18.9, dist 190.1 m,
area 293.8 m², name Tonto National Monument Headquarters, sources ['OpenStreetMap'].
Named 'Tonto National Monument Headquarters' 190.1m from NRHP point, area 293.8m2; identity by name convergence only.
Anchor = footprint ring vertex-mean (-111.11301485, 33.64507585), never the NRHP point [-111.11368231499995, 33.646899200000064].
Identity flag: identity_held: name match far from point; photos not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.4×12.9 m block on footprint axes (u at 76.6°, front at +v), flat roof.
2. Openings/features: 2 floor(s), 6 front bays, 5 side bays, rect openings per Section 7/photos.
3. Refinement: porch, band, steps, terrace as documented; lettering not modelled.

Heights eave 6.8 m / total 7.6 m from nomination form and photo proportion.
Palette wall [0.8, 0.72, 0.6, 1], roof [0.55, 0.5, 0.44, 1], texture stucco. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Stepped irregular plan: three offset wings at different heights/depths replace rectangular bar; stone museum wall/parapet on central wing, portico only on administration wing, roof terrace/shade pavilion only over central wing. Text-only/identity caveat retained. Regression: generic full porch and regular two-door front removed.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 10000734 Tonto National Monument Visitor Center

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Irregular stepped two-storey plan set into slope is flattened to a 40.4 m rectangular bar; stone museum wall/parapet and wing-specific portico are missing, identity rests on name 190 m from point (text-only).
footprintProblem: complex

## Critique
- Massing/roof 2/5, openings/bays 3/5, features 2/5, materials/color 3/5, footprint fit 3/5.
- Irregular stepped two-storey plan set into slope is flattened to a 40.4 m rectangular bar; stone museum wall/parapet and wing-specific portico are missing, identity rests on name 190 m from point (text-only).

## Regression / detail check
Roof terrace/shade pavilion present; openings generic-regular with two doors. No invented chimney/dormer/signage. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Stepped offset wings replace the rectangular bar, but stone museum wall/parapet, administration-wing portico and slope-set irregular plan remain generic/illegible, with identity resting on a distant name match (text-only).
footprintProblem: complex
Regression: generic full porch and regular two-door front removed; terrace/pavilion confined to central wing.
