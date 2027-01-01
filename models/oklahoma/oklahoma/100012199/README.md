---
nrhp_ref: '100012199'
name: Baptist Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1141 N. Robinson Ave.
gers_id: ebcaadf2-1598-4eba-a9cc-9a94ad5d83ce
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51655157
lat: 35.4797311
eave_height_m: 17.5
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012199
sculpt: sculpt.py
anchor:
  lon: -97.51655157
  lat: 35.4797311
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000031934d5e096158c045775ac86dbd41404a438d42126158c09e7aa4c16dbd414056647440126158c08f55a58867bd4140f7bafbd2116158c024157c8967bd4140f7bafbd2116158c0729e567666bd41408cd99255116158c0729e567666bd4140c2792755116158c0f03504c765bd4140aaf23d23116158c0f03504c765bd4140df92d222116158c026ab22dc64bd4140d036ed180d6158c0e4e9a6de64bd414064f6c3190d6158c066321ccf67bd414023635a400d6158c066321ccf67bd414023635a400d6158c07150679368bd4140d2730b5d096158c0c54ec29668bd414031934d5e096158c045775ac86dbd4140
  bbox:
  - -97.5167395
  - 35.4796405
  - -97.5161965
  - 35.4799128
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012199 — Baptist Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting separate re-judge.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute evidence: four-story Art Deco Baptist Building built 1948-1950 in Bedford limestone/granite, strong vertical elements, stepped elevations, vertical ribbon bays, spandrels, geometric ornament and custom cast aluminum. Mapillary not used.

## Match decision

Chosen GERS `ebcaadf2-1598-4eba-a9cc-9a94ad5d83ce` v2, score 90.0, margin 80.2 over next coordinator candidate, dist 0.0 m, area 1176.8 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.51655157, 35.47973110), never the NRHP point
([-97.51647299999996, 35.47983400000004]). Identity/evidence flags: identity confident by point-in footprint; evidence_held: nomination not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 47.4 x 28.9 m frame at -179.9 degrees
   (footprint fill 0.80), roof/massing form `baptist` from the evidence above.
2. Openings/features: 11-bay principal rhythm and 4-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.82, 0.78, 0.68, 1], roof [0.48, 0.46, 0.43, 1], accent [0.2, 0.22, 0.25, 1], texture `stone`.
Heights eave 17.5 m / total 19.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Stage-5 fix: inset pyramidal roof slab and central tower box removed; stepped Deco crown tiers with centre fins, tall vertical ribbon bays with dark spandrel panels and continuous piers, entrance canopy. Still HELD: nomination not digitized; awaiting separate re-judge.

## Judge reviews

# Judge — 100012199 Baptist Building

Independent judge (separate from sculptor), cache-ok7-4. Evidence checked: sculptor README/sculpt.py and candidate render; NPS Text/Photos PDFs in cache are 2.0K not-digitized placeholders. Substitute evidence: four-story 1948-1950 Art Deco, Bedford limestone/granite, vertical elements, stepped elevations, vertical ribbon bays, spandrels, geometric ornament, cast aluminum.

Scores: 3/2.5/2.5/3/4 = 3.0
Verdict: HELD
Largest discrepancy: The render's roof/stepped top reads as a large inset pyramidal slab and the elevations as small dark punched windows between piers, not the documented Art Deco vertical ribbon bays with spandrels and geometric ornament; no digitized nomination/photos verify the composition.
footprintProblem: none

Critique: Massing/roof 3 — four-story block and setback attempt present, but central box to total height and roof slab are crude. Openings/bays 2.5 — 11-bay/4-floor grid and vertical piers present, windows too small/dark for ribbon bays. Features 2.5 — bands/piers suggest Deco verticality; ornament/cast-aluminum detail absent. Materials/color 3 — limestone cream with dark accent plausible. Footprint fit 4 — point-in-footprint, score 90.0, area 1176.8 m2, fill 0.80; identity confident.
Regression/detail check: Window grid is regular; silhouette stepped crown/central projection needs evidence, signage absent (lettering not modelled, acceptable if undocumented). Fix roof/crown, enlarge/ribbon windows, add evidenced Deco spandrel/ornament once photos are obtained.

## Re-judge (stage-5, separate judge)
Evidence/render checked: README stage-5 note, candidate.gltf (= rounds/stage-5.gltf, hash-verified) isometric render, prior JUDGE critique. Wall texture is ignored by the render pipeline, so materials scored from palette/code plus render.
Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Vertical ribbon bays, dark spandrels, piers, canopy and stepped crown now read as Art Deco, but a broad flat roof slab still dominates, side elevations are largely blank, geometric ornament/cast aluminum is absent, and the nomination is not digitized.
footprintProblem: none
Critique: Massing 3 — stepped crown tiers/fins replace pyramidal slab and tower box, roof plane still crude. Openings 3 — tall ribbon bays with spandrels. Features 3 — canopy/piers present, ornament absent. Materials 3 — Bedford limestone cream/dark accent plausible. Footprint 4 — point-in-footprint, score 90.0, fill 0.80.
Regression/detail check: No new unverified complexity beyond the stage-5 fix; window regularity/silhouette checked in render as noted above. HELD retained — below pass bar (mean>=3.5, none<3, footprint>=3) and/or evidence/identity flags unresolved; ship held with honest scores.
