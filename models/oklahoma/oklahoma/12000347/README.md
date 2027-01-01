---
nrhp_ref: '12000347'
name: Osler Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1200 N. Walker Ave.
gers_id: 2888796c-20bd-4bbd-abe7-7ecb6d8cad9c
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix applied, awaiting re-judge; identity_held: merged
  whole-block redevelopment footprint; Osler-sized block modelled at NRHP-point side'
lon: -97.5220473
lat: 35.48180313
eave_height_m: 23.5
total_height_m: 25.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000347
sculpt: sculpt.py
anchor:
  lon: -97.5220473
  lat: 35.48180313
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000200000011000000ac318dcb5d6158c08bf3dce79dbd4140181692825d6158c02c616d8c9dbd414083cf204f5c6158c0805fc88f9dbd4140bfa2b6685c6158c037e15e99b7bd41409b59a6ba5b6158c061600c9bb7bd4140b9b76cbe5b6158c0ca7a2068bbbd414050a912656f6158c07c53a236bbbd4140ba281f27716158c08af32675b8bd4140c0893265716158c09645bcd0b7bd41402bca5b64716158c0fca0d398b5bd41403d940d10716158c09160aa99b5bd41408b76700b716158c0b8e9cf7ea4bd4140ae635c71716158c0b8e9cf7ea4bd4140f024d86e716158c0c7c90e3b9dbd4140c7ab62e06f6158c05c89e53b9dbd4140c7ab62e06f6158c0c17c68d59dbd4140ac318dcb5d6158c08bf3dce79dbd41400b0000003a3135536b6158c01768d201a4bd4140ecbbc73e6d6158c0ac27a902a4bd4140631dd83b6d6158c05cf1c3f7b4bd41403afaa93b606158c04ab4e4f1b4bd4140c398993e606158c035f74663a3bd4140ab532f09616158c0cab61d64a3bd4140455d1036616158c0f4bf01d2a3bd4140a342d02c646158c0887fd8d2a3bd4140af63b72a646158c034f44f70b1bd414046521c516b6158c0f332d472b1bd41403a3135536b6158c01768d201a4bd4140
  bbox:
  - -97.522549
  - 35.4813608
  - -97.5212237
  - 35.4822817
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 1.0
  footprint_fit: 1.0
  held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality
    noted, iteration continues; stage-5 fix applied, awaiting re-judge; identity_held:
    merged whole-block redevelopment footprint; Osler-sized block modelled at NRHP-point
    side'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000347 — Osler Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting separate re-judge.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Mission/Spanish Colonial Revival blond tapestry-brick building about 80x100 ft, seven floors, U-shaped west elevation, engaged three-story tower right of entry, cast-stone belt courses, soldier-brick lintels, arched sixth-floor windows with medallions and flat membrane roof. Mapillary not used.

## Match decision

Chosen GERS `2888796c-20bd-4bbd-abe7-7ecb6d8cad9c` v3, score 34.0, margin 11.5 over next coordinator candidate, dist 6.0 m, area 9121.3 m2, Overture name
"The Edge at Midtown", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.52204730, 35.48180313), never the NRHP point
([-97.52119516999994, 35.482117052000035]). Identity/evidence flags: identity_held: merged whole-block redevelopment footprint; Osler-sized block modelled at NRHP-point side.

## Model / stages / palette / heights

1. Massing: footprint-rooted 112.7 x 94.4 m frame at 0.3 degrees
   (footprint fill 0.75), roof/massing form `osler` from the evidence above.
2. Openings/features: 7-bay principal rhythm and 7-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.78, 0.66, 0.48, 1], roof [0.42, 0.4, 0.38, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 23.5 m / total 25.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Stage-5 fix: U-shaped west front with projecting wings and recessed A-B-C centre, engaged crenellated three-story tower right of entry, set-back partial seventh floor, arched sixth-floor windows with medallions, cast-stone entry surround. Still HELD: merged whole-block GERS footprint (9121.3 m2) — Osler-sized subset modelled within it, footprint identity unresolved; awaiting separate re-judge.

## Judge reviews

# Judge — 12000347 Osler Building

Independent judge (separate from sculptor), cache-ok7-4. Evidence checked: nomination Section 7 text in cache and photos embedded in Text PDF (west/south elevations, tower, entry), sculptor README/sculpt.py, candidate render. Photos PDF is a placeholder; Text PDF photos were viewed by this judge.

Scores: 2/2.5/2/3/1 = 2.1
Verdict: HELD
Largest discrepancy: Nomination/photos show a U-shaped west front with projecting wings, recessed A-B-C center, engaged three-story crenellated tower right of entry, and set-back partial seventh floor; the model is a solid rectangular 7-story block with uniform grid windows and no readable U-plan, tower, entry surround, or seventh-floor setback.
footprintProblem: merged

Critique: Massing/roof 2 — 24x30 m block approximates 80x100 ft and flat roof, but solid massing contradicts U-plan and stepped sixth/seventh parapets. Openings/bays 2.5 — regular windows and arched top row attempt the sixth-floor arches, but A-B-C/wing counts, soldier lintels, medallions, and quatrefoil/tower windows are absent. Features 2 — bands/steps only; cast-stone entry, tower crenellations/balconettes, urns/cartouches not modelled. Materials/color 3 — blond tapestry-brick tone plausible. Footprint fit 1 — chosen GERS is a merged whole-block redevelopment footprint (9121.3 m2, 'The Edge at Midtown'); Osler-sized subset is offset within it, so footprint identity/fit fails despite correct nominal dimensions.
Regression/detail check: Windows regular but over-uniform vs documented varied bays; silhouette lacks tower crenellation and set-back seventh floor — detail regression by omission. Fix requires U-plan massing, tower/entry, setback, and a defensible sub-footprint/anchor treatment for the merged GERS.

## Re-judge (stage-5, separate judge)
Evidence/render checked: README stage-5 note, candidate.gltf (= rounds/stage-5.gltf, hash-verified) isometric render, prior JUDGE critique. Wall texture is ignored by the render pipeline, so materials scored from palette/code plus render.
Final scores: 2.5/2.5/2.5/3/1 = 2.3
Verdict: HELD
Largest discrepancy: U-front/tower/setback are coded, but the render still reads as a solid block with tiny uniform windows and an oversized set-back slab; the merged whole-block GERS footprint (9121.3 m2, The Edge at Midtown) remains unresolved.
footprintProblem: merged
Critique: Massing 2.5 — U wings/recessed centre and partial seventh floor attempted, not legible in iso render. Openings 2.5 — arched sixth floor/medallions claimed, windows tiny/uniform. Features 2.5 — crenellated tower/entry surround not readable. Materials 3 — blond tapestry brick plausible. Footprint 1 — merged redevelopment footprint, Osler subset offset within it.
Regression/detail check: No new unverified complexity beyond the stage-5 fix; window regularity/silhouette checked in render as noted above. HELD retained — below pass bar (mean>=3.5, none<3, footprint>=3) and/or evidence/identity flags unresolved; ship held with honest scores.
