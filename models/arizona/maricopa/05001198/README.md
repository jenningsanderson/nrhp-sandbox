---
nrhp_ref: 05001198
name: Alma Ward Meeting House
state: arizona
county: maricopa
city: Mesa
address: 809 W. Main St.
gers_id: a13cd078-1d50-4c55-8f75-c4d226e6c419
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.84938416
lat: 33.41703796
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001198.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001198.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001198
sculpt: sculpt.py
anchor:
  lon: -111.84938416
  lat: 33.41703796
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000180225aa5cf65bc09cd54c0867b54040bf15e4c25cf65bc00e7a803859b5404054933bc75bf65bc091fc773359b54040ad7f7cae5bf65bc01f58440367b54040180225aa5cf65bc09cd54c0867b54040
  bbox:
  - -111.8494117
  - 33.4167847
  - -111.8493458
  - 33.4172068
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001198 — Alma Ward Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Colonial Revival meeting house, asymmetrical T plan long axis N-S, two storeys incl street-level basement, intersecting medium gable roofs, brick/stucco, quoins, circular gable ventilators, paired tall semicircular east entry openings with fanlights. Photo 1 viewed.

## Match decision

Chosen GERS `a13cd078-1d50-4c55-8f75-c4d226e6c419` v1, score 38.5, dist 1.5 m,
area 259.8 m², margin vs next listed candidate 13.1.
nearest score38.5 but only 6m-wide fragmented strip; T block modelled offset west from strip toward complex; identity_held fragmented/merged footprint.
Anchor = footprint ring vertex-mean (-111.84938416, 33.41703796), never the NRHP point
(-111.84936312999997, 33.416771511000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): brick/stucco division (stucco upper band), added south arched openings, flat arch/disc panels. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 6.5 m / total 9.5 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.58, 0.32, 0.26, 1], roof [0.38, 0.36, 0.35, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture brick. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 05001198 Alma Ward Meeting House

Scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: fragmented 6 m-wide footprint strip: T block offset west, identity/footprint not proven
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Asymmetrical T plan, intersecting medium gables, tall arched openings, paired semicircular east entry arches, circular gable ventilator discs and corner quoin strips are legible. Openings sparse/bowtie, brick/stucco division not shown. Palette from sculpt.py/README: brick walls, grey roof, dark glass.

Regression/detail: cross-gable/T junction intact, no roofless range, no floating bbox openings over T notch, quoins trim not accent-black, no unevidenced chimney/dormer/signage. Footprint 2 (<3): fragmented strip footprint (259.8 m2, score 38.5, 1.5 m) with T block offset west, identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: fragmented footprint strip: T block offset west, identity/footprint not proven
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Brick/stucco division (stucco upper band), added south arched openings and flat arch/disc panels improve the T-plan meeting house; intersecting gables, paired east entry arches, ventilator discs and quoins legible vs photo. Openings remain sparse/narrow. Palette/texture: brick walls (TEXTURE=brick) with stucco band, grey roof, dark glass. Regression/detail: T junction intact, no floating openings over notch, no unevidenced chimney/signage; fragmented/merged identity cap unchanged at footprint 2.
