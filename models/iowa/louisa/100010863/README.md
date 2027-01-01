---
nrhp_ref: '100010863'
name: Mellinger Memorial Library
state: iowa
county: Louisa
city: Morning Sun
address: 11 East Division Street
gers_id: ad9a30c5-841a-498e-bfc6-991349a63c63
status: held
held_reason: "independent re-judge mean 3.10; nomination Text/Photos not digitized (NPS stub), main-roof/side-rear fenestration inferred from secondary sources; see JUDGE.md Re-Judge"
footprint_problem: none
lon: -91.25509674
lat: 41.09563729
eave_height_m: 5.4
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010863
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: "independent re-judge mean 3.10; nomination Text/Photos not digitized (NPS stub), main-roof/side-rear fenestration inferred from secondary sources; see JUDGE.md Re-Judge"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-10 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -91.25509674
  lat: 41.09563729
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000090000001766a19d53d056c0b6ecb5453e8c4440ec39443756d056c0ce5c96653e8c4440f871344756d056c035d252793b8c444071b7da7951d056c0eeafc33d3b8c44400660a86851d056c0101e12633e8c4440703e75ac52d056c01c5602733e8c4440e89f85a952d056c0da4ccf053f8c44402fa86f9953d056c0fdc68d113f8c44401766a19d53d056c0b6ecb5453e8c4440
  bbox: [-91.25527954101562, 41.09555435180664, -91.25496673583984, 41.09567642211914]
publishable: false
---

# 100010863 - Mellinger Memorial Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos where digitized. No generic generator, no photo textures; windows are
regular rectangles/arches at evidenced bay rhythm. Index/county README are the
coordinator's; not touched here (any GERS reassignment below is for the
coordinator to apply). Status: **held, HELD pending independent re-judge (stage-5 candidate)**.
NPS PDFs cache-first in iowa nps-cache, sequential paced fetch, no 429.

## Evidence (nomination Section 7 / inventory read; photos viewed where digitized)

1937 (dedicated 30 May 1937), James Troup engineer; one-storey gray brick trimmed in white Bedford stone on raised basement (library top floor, city hall/fireplace room lower), four-storey square entrance tower with stone corner edges topped by rectilinear clock block (four clock faces, fluted corner pilasters) under low hipped roof; two windows each side of tower coupled vertically with raised-basement windows, upper stone lintels with projecting keystones (SAH Archipedia IA-01-ME316; Mellinger library history page). SW corner of Main and Division, so entrance front is north to Division St. NPS nomination not digitized: pdfhost returned a 1,965-byte stub image for both Text and Photos, saved as .notdigitized in cache.

## Match decision

Index candidate ad9a30c5 accepted: 262 m2, 24.9x12.9 m, 5.3 m from NRHP point, and its north tower projection (x -0.6..4.3, projecting 2.1 m) matches the SAH entrance-tower description; no reassignment. footprintProblem: none. Anchor unverified.

## Stages

1. Massing: footprint-locked volumes, roof forms, tower/pavilions/wing as evidenced.
2. Openings/features: doors, regular windows at evidenced bays, entrance steps, signature features.
3. Materials/refinement: bands/cornices/trim, texture + baseColorFactor wall colour.
5. Fix round addressing the independent judge's largest discrepancy (see Stage 5 section). Candidate = stage 5 (`rounds/stage-5.gltf` = `candidate.gltf`), HELD pending independent re-judge; stage-3 scores above unchanged.

## Palette / heights

Gray brick, white Bedford stone trim, dark low hip roofs. Eave 5.4 m, main ridge 6.9 m, tower 11.2 m, clock block to 13.2 m, cap 14.4 m (proportion).

## Gaps

- Main roof form (modelled low hip behind parapet band), east/west/rear window counts, and tower height are photo-proportion estimates; nomination not digitized.
- No independent judge score claimed; held_reason above is the sculptor's honest uncertainty label.

## Independent judge (2026-12-31, stage 3)

Mean 3.00 (massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 3.5); verdict HELD, footprint_problem none. Tower+clock block+low-hip main block and raised basement read, and outline's north tower projection matches SAH description, but main hip is oversized/dominant, cream basement band is too tall/prominent vs gray-brick-over-raised-basement description, front coupled windows (two each side of tower, vertically coupled with basement) are sparse/irregular in render, and only one clock face is legible. Largest discrepancy: unverifiable identity detail — NPS Text/Photos are 1,965-byte not-digitized stubs, so roof form, side/rear fenestration and tower height rest on SAH Archipedia/library history alone. Fix: obtain digitized nomination or dated photos, regularise front coupled bays with stone lintels/keystones, shrink basement band, show four clock faces + fluted corner pilasters, verify main roof behind parapet. Full review in JUDGE.md.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Regularised front coupled bays (two each side of tower at segment thirds, 1.4 m upper / 1.3 m basement, aligned) with stone lintels + projecting keystones; shrunk cream basement band from 2.35 m to a 0.55 m water table plus thin stone course at 2.3-2.55 m so basement windows read; lowered/flattened main hip (ridge 6.9->6.25 m, inset 5.0->6.5); four clock faces (added south, enlarged 1.5->1.7 m) and clock-block corner pilasters. Regression: windows regular rectangles, bay rhythm/heights otherwise unchanged, tower/clock silhouette retained. Largest discrepancy only partly fixable here: nomination still not digitized, roof/side-rear fenestration remain inferred from SAH/library history. Saved `rounds/stage-5.gltf` (= candidate, stage=5, texture/wall baseColorFactor from stage 3 retained), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Re-Judge (independent, stage 5, 2026-12-31, Iowa W2-10)

Judge: independent re-judge agent (did NOT sculpt this building), 2026-12-31, Iowa W2-10 stage-5 re-judge.
Evidence: Nomination Text+Photos NOT digitized in cache (.notdigitized stubs); judged on README-cited SAH Archipedia IA-01-ME316 + library history, stage-5 render.png/candidate. No sculpt edits made by judge; cache-first, no NPS download needed (no 429).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.10** |

Verdict: **HELD** (ships with quality noted; iterate up to 10 rounds while improving).
footprint_problem: none
held_reason: "independent re-judge mean 3.10; nomination Text/Photos not digitized (NPS stub), main-roof/side-rear fenestration inferred from secondary sources; see JUDGE.md Re-Judge"

Critique / largest discrepancy / fix instructions: Stage-5 fixes land: front coupled bays regularised with stone lintels/keystones, cream basement band shrunk to water table + thin course, main hip lowered/flattened, four enlarged clock faces + clock-block corner pilasters (two faces legible in render). Tower+clock block+low-hip main block and raised basement read, north tower projection matches SAH description. But identity detail remains unverifiable: NPS Text/Photos are not-digitized stubs, so main roof form, side/rear fenestration and tower height rest on secondary sources alone, and the dark hip still dominates the side/rear render. Largest discrepancy: unverifiable roof/fenestration. Fix: obtain digitized nomination or dated photos and verify main roof behind parapet, side/rear bays and tower height before any pass.

Regression/detail check: stage-5 vs stage-3 compared for regression/over-complication; opening regularity/bay rhythm (regular rectangles/arches, no merged strips) and silhouette details (tower/spire/clock/belfry, parapet, chimneys, ornament, signage) checked against nomination text/photos (or cited secondary evidence where not digitized) as noted above; render wireframe triangulation over glazing/roof slab was not counted as a geometry defect. No regression from stage 3 found beyond the discrepancies noted.
