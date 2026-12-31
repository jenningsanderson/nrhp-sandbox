---
nrhp_ref: '83002389'
name: Silva, Arthur D., Ranch
state: idaho
county: lincoln
city: Shoshone
address: NW of Shoshone
gers_id: 0264bc1c-ff3a-41c8-8cb8-561c6ab71d43
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.4545399
lat: 42.9934796
eave_height_m: 3.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002389.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002389.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002389
sculpt: sculpt.py
anchor:
  lon: -114.4545399
  lat: 42.9934796
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002475a7e0159d5cc0843012352c7f4540f32c5272189d5cc066e954432c7f4540ee27637c189d5cc0bc0dc578287f45401e70b8ea159d5cc0d954826a287f45402475a7e0159d5cc0843012352c7f4540
  bbox:
  - -114.4546195
  - 42.9934209
  - -114.4544603
  - 42.9935383
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002389 — Silva, Arthur D., Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: medium (size convergence within ranch complex).

## Evidence (Section 7 read; Photos PDF viewed)

Ranch complex of shop, bridge piers, barn, pig facility and machine shed. Barn approx. 40 by 31 feet, high shingled lateral gambrel roof, enclosed flared eaves, shiplap gables above one-story random-rubble stone walls, hay door flanked by small square four-paned windows in gable facade, panelled doors, three small square windows high on right wall, poultry-house extension under extended left roof. Photo 1 shows the stone shop; barn form is from text.

## Match decision

Chosen 12.8x12.8m candidate (17.4m from point) by size convergence with documented 12.2x9.4m barn plus poultry extension, over nearer 19.2x7.6m shed-like outline; complex has several buildings so flagged one-of-several, identity of this specific footprint is medium confidence.
Candidate 0264bc1c-ff3a-41c8-8cb8-561c6ab71d43 v4, score 22.6, dist 17.4m, area 163.3m2, evidence ['dist 17.4m'].
Anchor = footprint ring vertex-mean (-114.4545399, 42.9934796), never the NRHP point [-114.45478099699994, 42.993639417000054].

## Model / stages / palette / heights

1. Massing: documented-form block 12.2x9.4m in footprint frame (u at 89.1°), offset (0,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.22, 0.2, 0.18, 1], roof [0.38, 0.35, 0.32, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture stone; eave 3.4m / total 7.0m from nomination stories/dimensions and photo proportion.

Gaps: Gambrel approximated with steep gable plus flared eave bands; which ranch building this footprint is cannot be proven from matches alone. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 2.5/3/3/3/2.5 = 2.8; Verdict: HELD; Largest discrepancy: Documented high lateral gambrel roof rendered as plain steep gable.; footprintProblem: one-of-several

Fix: Plain gable replaced with documented high lateral gambrel profile (flared eave, steep lower slope, shallow upper slope, shiplap gable strips); poultry extension shrunk/darkened; stone wall lightened. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: One-of-several ranch complex; which footprint is the barn is medium confidence. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Fix round (stage 6)

Judge (stage 5) largest discrepancy addressed: Gambrel profile rebuilt as a sharp two-slope form (small flared eave, steep lower slope to a hard break at 5.9m, shallow upper slope) replacing the multi-point profile that read as a round arch; shiplap gables changed from cream trim to wall tone with roof-mat shiplap courses; flared-eave band offset reduced/seated. One-of-several footprint, medium-confidence barn identity unchanged.
Openings verified exterior-proud: plain sash/door helpers are boxes centred on the
wall plane protruding ~0.085m each side (not face-segment offsets), so east/west
end-wall openings are visible, not sunk; plain sash only, glazing accent
[0.10,0.14,0.18], rendered baseColorFactors checked in candidate.gltf.
Rendered 4 azimuths and regression-compared with stage 5. `rounds/stage-6.gltf`
saved; `sculpt.py` builds it as `candidate.gltf` with no arguments (candidate ==
stage-6 verified), FOOTPRINTS embedded, anchor = footprint ring vertex-mean.
Held status retained pending independent re-judge; no new scores claimed.

## Judge reviews

Scores: 2.5/3/3/3/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Documented high lateral gambrel roof rendered as plain steep gable.
footprintProblem: one-of-several

Final scores: 3.5/3.5/3/3/2.5 = 3.1
Verdict: HELD
Largest discrepancy: One-of-several ranch complex with medium-confidence barn identity; gambrel reads as a round arch roof with cream gables.
footprintProblem: one-of-several

Final scores: 3.5/3.5/3/3/2.5 = 3.1
Verdict: HELD
Largest discrepancy: One-of-several ranch complex, medium-confidence barn identity (photos show shop/bridge piers, not barn) caps footprint; regular brick-like texture vs random rubble lava rock. Stage-6 sharp two-slope gambrel and wall-tone shiplap gables fix stage-5 round-arch/cream-gable regression.
footprintProblem: one-of-several
