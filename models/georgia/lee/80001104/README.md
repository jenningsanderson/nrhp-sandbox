---
nrhp_ref: '80001104'
name: Lee County Courthouse
state: georgia
county: lee
city: Leesburg
address: Courthouse Sq.
gers_id: afd7b456-de9d-47f9-bc9f-d2c35dfacca7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.17085857
lat: 31.73268136
eave_height_m: 7.6
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001104
sculpt: sculpt.py
anchor:
  lon: -84.17085857
  lat: 31.73268136
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000006d1b4641f00a55c0f148bc3c9dbb3f403524eeb1f40a55c059de550f98bb3f40a20e2bdcf20a55c033fe7dc685bb3f40027ff8f9ef0a55c03753211e89bb3f40fca71b28f00a55c0cb68e4f38abb3f405036e50aef0a55c059c16f438cbb3f40b515fbcbee0a55c0bfee74e789bb3f40394206f2ec0a55c077da1a118cbb3f40336b2920ed0a55c00bf0dde68dbb3f40c311a452ec0a55c0d57abfd18ebb3f40bc202235ed0a55c053211e8997bb3f40a4aa09a2ee0a55c001fbe8d495bb3f406878b306ef0a55c0ab048bc399bb3f40f01307d0ef0a55c0e179a9d898bb3f406d1b4641f00a55c0f148bc3c9dbb3f40
  bbox:
  - -84.171185
  - 31.73251
  - -84.170674
  - 31.732868
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 849eb630-3028-4036-9f0e-87c7120f58c4
  judge_agent: 8e7fc25d-0fe5-4061-ab78-e54f798aa0f0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001104 — Lee County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1917-18 Neoclassical brick courthouse, stone trim, Doric tetrastyle projecting entrance, brick quoins on entrance/end pavilions, emphasized keystones on 2nd-floor windows, bracketed entablature+cartouche over entry, small square domed clock tower in three stages center of hipped roof (clocks 2nd stage, pediment, coupled pilasters), cross plan, rear annex/additions. Photos PDF NOT digitized - text-only.

## Match decision

Chosen GERS `afd7b456-de9d-47f9-bc9f-d2c35dfacca7` v2, score 79.6, dist 0.4 m,
area 1136.7 m², margin 62.4 over next candidate, evidence ['dist 0.4m', "name-sim 1.00 'Lee County Courthouse'", 'house-number in building name'],
candidate name Lee County Courthouse. Anchor = footprint ring vertex-mean (-84.17085857, 31.73268136),
never the NRHP point [-84.17113871299995, 31.732663065000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.1×30.6 m frame (u at 18.8°, front +v, scaled to footprint area), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos as in sculpt.py.
3. Refinement: bands/porch/tower/chimneys/brackets as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): clock discs moved onto tower second stage on all four faces, pyramid replaced with drum+domed (conical) cap, second-floor arches removed (keystones only), main block inset with separate rear annex instead of full rectangle plus outside pavilions. Regression-checked vs stage-3; no added complexity without evidence.

Heights eave 7.6 m / total 14.5 m. Gaps/inference: Text-only; footprint includes rear annex so main rectangle scaled to footprint area; tower height from text proportion.
Mapillary not used — NPS text/photos (or text-only where noted) were the evidence.

## Judge reviews

# Judge review - 80001104 Lee County Courthouse (lee County, Georgia)

Separate independent judge (j-ga6), not the sculptor. Local only; sculpt.py not edited.
Evidence: Thematic nomination description viewed; Photos PDF not digitized - text-only; render viewed.
Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Clock discs float on the facade planes instead of sitting on the tower, whose dome is a pyramid; footprint includes the rear annex.
footprintProblem: too-big

## Critique

Massing/roof: two-story block, hipped roof and central tower are present, but the cross plan and end pavilions are merged into a full rectangle with pavilion strips added outside it. Openings/bays: regular bays, but second-floor windows are arched without textual support (text says emphasized keystones), and the four clock discs are placed at the center of each full facade segment at tower height, floating in air in the render. Features: Doric tetrastyle portico (four columns), entablature/pediment and cartouche disc are attempted; tower is three stages but capped by a pyramid rather than the described small square domed clock tower, with no coupled pilasters or clock faces on the tower itself; brick quoins missing. Materials/color: brick with stone trim palette is correct. Footprint fit: 1137 m2 outline includes rear annex/additions; full-rectangle model plus projecting pavilions/portico overfills it.

## Regression / detail check

Regression/detail: stages present, candidate = stage-3. Window rhythm is regular; silhouette detail fails on dome-vs-pyramid and floating clock discs - a detail-pass defect, not ornament. Fix first: put clock faces on the tower stages and dome the tower; then shrink massing to the cross plan.

## Re-judge (rj-ga6, independent, stage-5)

Separate re-judge agent, not sculptor/fixer. Evidence: nomination Section 7 text + photos from cache-ga6 (text-only where Photos not digitized); candidate.gltf rendered via pipeline/render_gltf_png.py and verified identical to rounds/stage-5.gltf (md5), compared vs stage-3 render. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Clock tower is underscaled with a conical cap rather than a small square domed tower; footprint includes rear annex/additions.
footprintProblem: too-big

Critique: Clock discs now sit on tower second stage (not floating on facades), second-floor arches removed leaving keystone emphasis, main block inset with separate rear annex. Doric tetrastyle portico/entablature/cartouche attempted; brick/stone palette correct. Quoins and coupled pilasters missing, side/rear openings sparse, cross plan/end pavilions still merged.

Regression/detail check: Regression vs stage-3: floating clocks and pyramid cap removed, annex no longer double-counted outside rectangle; no unsupported detail added. Window regularity regular; silhouette tower/dome still weak.
