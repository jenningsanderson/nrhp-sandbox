---
nrhp_ref: '99001295'
name: Bradford, W.H., Hook and Ladder Fire House
state: vermont
county: Bennington
city: Bennington
address: 212 Safford St.
gers_id: 62ba5e28-439e-4c43-948f-4d86fe456cea
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Segmental-arched
  truck bays with corbeled bands, paired triple round-arched windows with lancet transoms, four attached
  wood sheds and stepped corbeled cornice/parapet fix the stage-3 east-facade discrepancy; still held
  because sheds are blank trim-material boxes, cornice/arch bands render garbled at the eaves, side/rear
  elevations are largely blank, and the L-plan-plus-sheds footprint remains merged (fill 0.38).
lon: -73.188027725
lat: 42.8812142625
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001295
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Segmental-arched
    truck bays with corbeled bands, paired triple round-arched windows with lancet transoms, four attached
    wood sheds and stepped corbeled cornice/parapet fix the stage-3 east-facade discrepancy; still held
    because sheds are blank trim-material boxes, cornice/arch bands render garbled at the eaves, side/rear
    elevations are largely blank, and the L-plan-plus-sheds footprint remains merged (fill 0.38).
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 3.0
footprint_problem: L-plan + sheds merged in footprint (fill 0.38); modelled as north/south bays + shed
sculpt: sculpt.py
anchor:
  lon: -73.188027725
  lat: 42.8812142625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002d6f5864054c52c03fa253a1cb704540fb0626370a4c52c038cb76cfcb704540a7f1c1210a4c52c078a85c97d0704540d69d38ca0b4c52c083e04ca7d07045400650e7e50b4c52c0ec33677dca7045405c32d81e074c52c0f20a444fca704540eaecbf29074c52c0c34a60cec770454098c68a75054c52c0235399bdc77045402d6f5864054c52c03fa253a1cb704540
  bbox:
  - -73.1882262
  - 42.8810956
  - -73.1878291
  - 42.8813676
publishable: false
---

# 99001295 — Bradford, W.H., Hook and Ladder Fire House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 a93645efe79ef134a2f8df20df7de729), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 1893-94 fire house: 2-story 2-bay L-shaped flat-roofed brick block, north bay almost 3x as deep as south, rubble stone foundation, 18in parapet, corbeled brick cornice (Sec.7).
- East facade symmetrical: two segmental-arched truck bay openings, paired triple round-arched windows above with lancet transoms, 3ft corbeled cornice; four attached wood sheds rear/sides.

## Match decision

matched score 54.5, 7.9m, exact name. Footprint problem: L-plan + sheds merged in footprint (fill 0.38); modelled as north/south bays + shed.
Anchor = footprint ring vertex-mean (-73.188027725, 42.8812142625), never the NRHP point.
Eave 8.2m, total 9.4m; Overture height 8.2.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3.0,
openings_bays 2.5, features 2.5, materials_color 3.0,
footprint_fit 3.0). Largest discrepancy: East facade signature openings are rectangles: segmental-arched truck bays and paired triple round-arched windows with lancet transoms are absent, only one of four attached wood sheds is modelled, and corbeled cornice/parapet is a plain band.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): East facade signature openings rebuilt: segmental-arched truck bays with corbeled arch bands, paired triple round-arched windows above with lancet transoms, the three remaining attached wood sheds added (rear/sides, four total with the existing one), and stepped corbeled cornice/parapet bands replacing the plain band.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 a93645efe79ef134a2f8df20df7de729). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
