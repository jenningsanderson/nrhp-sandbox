---
nrhp_ref: 05001592
name: Chicot County Courthouse
state: arkansas
county: chicot
city: Lake Village
address: 108 Main St.
gers_id: f0ebefc9-cd56-49b3-9121-e61cce0a88cb
overture_version: 3
status: held
held_reason: 'identity held: reassigned by exact name, NRHP point ~205m offset'
lon: -91.28197335
lat: 33.3315701
eave_height_m: 10.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001592
sculpt: sculpt.py
anchor:
  lon: -91.28197335
  lat: 33.3315701
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000004ff5bc90ed256c0af3b82c06faa4040c04d356909d256c003e4f0ee6daa4040f54c8aea08d256c02b99ad0672aa40403afeb04a0ed256c0d7f03ed873aa404004ff5bc90ed256c0af3b82c06faa4040
  bbox:
  - -91.2821525
  - 33.3314799
  - -91.2817942
  - 33.3316603
publishable: false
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
  held_reason: 'identity held: reassigned by exact name, NRHP point ~205m offset'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001592 — Chicot County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
Art Deco three-story-plus-basement brick courthouse, flat built-up tar roof, no cornice, small wings projecting symmetrically from ends of south (front) elevation, one-story concrete porches centered on east/south/west, continuous concrete casing spanning 2nd/3rd-story windows, scroll relief over entries, front double glass doors with transom and Art Deco ironwork in two-story concrete entryway, 3 awning windows flanking entry each side on 1st floor, 3 sets of paired casements each side on 2nd, nine casement+transom sets on 3rd, 'Chicot County Court House' lettering above, chimney centered on north elevation with radio tower (tower not modelled), 1st-floor four-paned awning / upper casement windows.

## Match decision

REASSIGNED by name+size: chosen named 'Chicot County Courthouse' footprint 438.6m2, 31.1x14.1m, Overture height 10.2m fits 3-story 9-bay front; nearest candidate to the NRHP point (185.4m2, 15.7m, score 24.3) explicitly rejected as too small for the documented building and the NRHP point sits ~205m north of the named footprint. Identity confidence high (exact name), identity_held flag for point offset.
Chosen GERS `f0ebefc9-cd56-49b3-9121-e61cce0a88cb` v3, candidate score 2.1,
dist 37.9 m from its source record point, area 438.6 m²,
sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.28197335, 33.3315701), never the NRHP point [-91.28205340099998, 33.333417051000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 31.1×14.1 m
   on footprint axes (u at 168.6°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 10.2 m / total 10.7 m from nomination form and
story count. Wall [0.52, 0.3, 0.24, 1], roof [0.25, 0.24, 0.23, 1], accent [0.78, 0.74, 0.66, 1],
texture brick. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 05001592 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/05001592-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: east/west one-story concrete porches are missing (only the south porch is modelled) and the third floor shows seven casement sets against the documented nine
footprintProblem: none

## Critique

Flat-roof three-story brick massing with projecting front end wings, two-story concrete entry surround, lettering band, concrete casing strips and north chimney all read correctly. Front bay rhythm is regular and symmetrical, though second-floor paired casements are simplified to singles and casing strips sit behind/around the windows rather than as a continuous casing. Brick/tar/concrete palette matches Section 7. Footprint is the exact-name courthouse footprint; identity remains held for the ~205 m NRHP-point offset, and wings/porch extend slightly beyond the outline.

## Regression / detail check

Window regularity: good, no irregular/overlapping openings. Silhouette: flat roof and no cornice correct; radio tower omitted as flagged, chimney present, no invented spire/statue/signage (lettering band blank).
