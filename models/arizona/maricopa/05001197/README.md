---
nrhp_ref: 05001197
name: Selleh House
state: arizona
county: maricopa
city: Tempe
address: 1104 S. Mill AVe.
gers_id: 4c34f475-5ec1-4fca-9f26-f534ba6a5728
overture_version: 2
status: held
held_reason: identity_held assumptive nearest match
lon: -111.9402736
lat: 33.4172596
eave_height_m: 3.2
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001197.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001197.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001197
sculpt: sculpt.py
anchor:
  lon: -111.9402736
  lat: 33.4172596
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e84b6f7f2efc5bc0f5d8960167b54040e4dc26dc2bfc5bc0f5d8960167b54040e4dc26dc2bfc5bc005a8a9656bb54040e84b6f7f2efc5bc005a8a9656bb54040e84b6f7f2efc5bc0f5d8960167b54040
  bbox:
  - -111.940338
  - 33.417206
  - -111.940177
  - 33.41734
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held assumptive nearest match
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001197 — Selleh House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1940 red-brick early ranch, hipped Spanish clay-tile roof, large brick chimney, steel casements, belt course, low horizontal profile, entry/fireplace front NE corner. Photo 1 viewed.

## Match decision

Chosen GERS `4c34f475-5ec1-4fca-9f26-f534ba6a5728` v2, score 29.8, dist 10.2 m,
area 221.6 m², margin vs next listed candidate 3.1.
nearest 10.2m score29.8 west of Mill Ave 222m2 fits house; rear apartment/other houses rejected; assumptive identity_held.
Anchor = footprint ring vertex-mean (-111.9402736, 33.4172596), never the NRHP point
(-111.94006710399998, 33.41723550000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): front door/window overlap removed (NE bay door only, windows in separate bays); flat panels. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 3.2 m / total 5.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.56, 0.29, 0.22, 1], roof [0.66, 0.36, 0.24, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture brick. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 05001197 Selleh House

Scores: 4/2.5/3.5/4/3 = 3.40
Verdict: HELD
Largest discrepancy: front door and window occupy same NE bay (overlapping bowtie opening)
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Low horizontal early-ranch massing, hipped Spanish clay-tile roof, large brick chimney, belt-course band and steel-casement rhythm match photo well. Palette from sculpt.py/README: red brick, terracotta tile roof, dark glass. The overlapping door/window bay is a clear opening defect in front render and script.

Regression/detail: no floating openings elsewhere, hip roof intact, band trim not accent-black, chimney documented, no unevidenced dormer/signage/porch. Footprint capped at 3: assumptive nearest 221.6 m2 at 10.2 m, score 29.8, identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 4/3.5/3.5/4/3 = 3.60
Verdict: PASS
Largest discrepancy: assumptive identity caps footprint at 3; otherwise legible early-ranch house
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Front door/window overlap removed: NE bay is door only, flat-panel steel-casement windows in separate regular bays front and opposite. Low horizontal massing, hipped Spanish clay-tile roof, large brick chimney and belt course match photo. Palette/texture: red brick (TEXTURE=brick), terracotta tile roof, dark glass. Regression/detail: hip intact, band is trim not accent-black, chimney documented, no unevidenced dormer/signage/porch; assumptive identity_held cap unchanged at footprint 3.
