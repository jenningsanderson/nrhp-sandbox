---
nrhp_ref: 06000768
name: McNair, Jonas, House
state: arizona
county: maricopa
city: Glendale
address: 5919 W. Myrtle Ave.
gers_id: 56000ef2-d26e-4cb7-967b-f1d5b9be1319
overture_version: 2
status: held
held_reason: identity_held small margin over adjacent house
lon: -112.1871258
lat: 33.5419822
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000768
sculpt: sculpt.py
anchor:
  lon: -112.1871258
  lat: 33.5419822
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fdf84b8bfa0b5cc0a54e401361c540402c7de882fa0b5cc0ee96e4805dc54040939048dbf80b5cc08f8eab915dc54040630cace3f80b5cc04546072461c54040fdf84b8bfa0b5cc0a54e401361c54040
  bbox:
  - -112.187167
  - 33.541916
  - -112.187064
  - 33.542027
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held small margin over adjacent house
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000768 — McNair, Jonas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Gable-front-and-wing Folk Victorian, T plan, steep standing-seam metal roofs, recessed front porch turned posts, horizontal lap siding, 1/1 windows, paired French entry doors, rear shed addition, small chimney. Photo 1 viewed.

## Match decision

Chosen GERS `56000ef2-d26e-4cb7-967b-f1d5b9be1319` v2, score 39.5, dist 0.5 m,
area 113.0 m², margin vs next listed candidate 1.7.
nearest 0.5m score39.5, 9.6x12.3m fits narrow deep house on 45ft lot; adjacent east house score37.8 rejected by dimensions/margin; identity_held small margin.
Anchor = footprint ring vertex-mean (-112.1871258, 33.5419822), never the NRHP point
(-112.18705940499996, 33.54196963600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): sculpt.py rebuilt to full final model: flat-panel openings (French doors, 1/1 windows, attic/rear), porch posts+steps, chimney, trim bands — script now equals candidate; TEXTURE clapboard for lap siding. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 3.4 m / total 6.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.78, 0.82, 0.84, 1], roof [0.62, 0.65, 0.67, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture clapboard. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 06000768 McNair, Jonas, House

Scores: 4/2/2.5/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: candidate.gltf is fuller than sculpt.py: script contains stage-1 massing only, no openings/porch posts/chimney
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Candidate renders show gable-front-and-wing T plan, steep metal roofs, recessed porch, rear shed, openings and chimney matching photo; but committed sculpt.py (the parquet-shipped model) stops after massing/porch roof, so openings/features scores reflect the reproducible script, not the orphan candidate. Palette from sculpt.py/README: pale blue-grey lap siding, grey standing-seam metal roof, dark glass; TEXTURE=stucco is wrong for lap siding.

Regression/detail: candidate porch attached/legible and cross-gables intact, no accent-black misuse or unevidenced signage in candidate; script regression is the defect - stage-2/3 geometry lost. Footprint capped at 3: nearest 113 m2 at 0.5 m, score 39.5, margin only 1.7 over adjacent house, identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: small-margin identity caps footprint at 3; script now reproduces the full candidate
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Verified candidate.gltf == rounds/stage-5.gltf (md5 667c7006) and sculpt.py now contains the full model: flat-panel French doors/1-1/attic/rear windows, porch posts+steps, chimney and trim bands (temp-copy run outside repo cannot resolve pipeline root, so verified by hash + script contents per brief alternative). Gable-front-and-wing T plan, steep metal roofs and recessed porch match photo in front/opposite renders. Palette/texture: pale blue-grey lap siding (TEXTURE=clapboard), grey standing-seam metal roof, dark glass. Regression/detail: cross-gables intact, porch attached/legible, no unevidenced signage; small-margin identity_held cap unchanged at footprint 3.
