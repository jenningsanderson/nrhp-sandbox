---
nrhp_ref: 02000800
name: 915 E. Pierce Street/Grand Pyramid House
state: arizona
county: maricopa
city: Phoenix
address: 915 E. Pierce St.
gers_id: 45e94f17-0138-4967-9ef2-92896e71f15c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0611584
lat: 33.44656896
eave_height_m: 7.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000800.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000800.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000800
sculpt: sculpt.py
anchor:
  lon: -112.0611584
  lat: 33.44656896
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b7aba11eec035cc0a120675023b940403d5ae6bee6035cc04d501e7123b940408a6a5bdee6035cc0db9145f531b9404004bc163eec035cc02e628ed431b94040b7aba11eec035cc0a120675023b94040
  bbox:
  - -112.0612941
  - 33.4463902
  - -112.0609586
  - 33.4468371
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 02000800 — 915 E. Pierce Street/Grand Pyramid House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Two-storey brick Grand Pyramid House, truncated pyramidal belcast hip roof, central dormers, recessed entry, offset front porch single classical column, corbelled/segmental brick arches, oversized double-hung windows, one surviving narrow chimney. Text detailed; photo 1 interior only.

## Match decision

Chosen GERS `45e94f17-0138-4967-9ef2-92896e71f15c` v1, score 38.9, dist 1.1 m,
area 1492.2 m², margin vs next listed candidate 9.5.
nearest 1492m2 merged north footprint score38.9; house modelled shrunk at south/street end toward point, small south strip rejected as fragment; identity_held merged.
Anchor = footprint ring vertex-mean (-112.0611584, 33.44656896), never the NRHP point
(-112.06098745399999, 33.446384101000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): flat arched panels (segmental-arch read), both side elevations both storeys, door bay de-overlapped. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 7.2 m / total 9.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.55, 0.3, 0.22, 1], roof [0.34, 0.3, 0.28, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture brick. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 02000800 915 E. Pierce Street/Grand Pyramid House

Scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: 1492.2 m2 merged footprint: house shrunk to south/street end, identity not proven
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Text-led (photo 1 interior only): two-storey block, truncated pyramidal hip roof with flat cap, central dormers, offset porch on single column, narrow chimney and oversized window rhythm are present. Openings are asymmetric/sparse (one side largely blank upstairs) and bowtie; corbelled/segmental arches not legible. Palette from sculpt.py/README: brick walls, dark roof, dark glass.

Regression/detail: porch attached/legible, dormers/chimney documented, band trim not accent-black, no unevidenced signage, no floating openings over notches. Footprint 2 (<3): merged oversize footprint despite score 38.9/1.1 m, modelled block shrunk/offset, identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: 1492.2 m2 merged footprint: house shrunk to south/street end, identity not proven
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Flat arched panels now populate both side elevations on both storeys with de-overlapped door bay, fixing the blank-side defect; truncated pyramidal hip, central dormers, offset porch on single column and chimney retained (photo evidence interior only, text-led). Corbelled/segmental arch detail still not legible. Palette/texture: brick walls (TEXTURE=brick), dark roof, dark glass. Regression/detail: porch attached, no floating openings, no unevidenced signage; merged identity cap unchanged at footprint 2.
