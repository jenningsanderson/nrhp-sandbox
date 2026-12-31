---
nrhp_ref: '78001055'
name: Blatchley Hall
state: idaho
county: canyon
city: Caldwell
address: College of Idaho campus
gers_id: 96bfbe4f-85b7-4592-9d24-575854ce30c8
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.6753295090909
lat: 43.6523396
eave_height_m: 7.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001055
sculpt: sculpt.py
anchor:
  lon: -116.6753295090909
  lat: 43.6523396
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000905a7226372b5dc05fd78a9180d345403757282d372b5dc01b32795e85d34540bfefdfbc382b5dc09eb4705985d34540fad346753a2b5dc02137685485d345405ff8776c3a2b5dc0bf130e187fd34540293e3e213b2b5dc000d589157fd3454041800c1d3b2b5dc0490389377cd3454031d9d369382b5dc01a7fec3f7cd34540d1b99168382b5dc0d37602507bd3454097aab4c5352b5dc0a3f265587bd34540d36641cd352b5dc04795bc9580d34540905a7226372b5dc05fd78a9180d34540
  bbox:
  - -116.675484
  - 43.6522007
  - -116.675157
  - 43.6525076
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001055 — Blatchley Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: high (name match).

## Evidence (Section 7 read; Photos PDF viewed)

Colonial Revival Boise sandstone house/hall, two-story pedimented portico with four wooden columns (originally five), denticulated cornice, low hipped roof, asymmetrical tudoresque stuccoed half-timbered second story, circular pediment window, north-of-center front door, one-story carriage porch with hipped roof on Ionic columns north of portico, tall stained-glass stair window on north side, 1928 one-story stucco theater addition at southeast. Photo shows stone lower story, half-timbered upper, portico and carriage porch.

## Match decision

Exact-name point-in-footprint candidate; 33.9x26.2m/666m2 outline includes additions, so main house modelled at reduced documented-form scale with theater addition demoted; one-of-several.
Candidate 96bfbe4f-85b7-4592-9d24-575854ce30c8 v3, score 115.0, dist 0.0m, area 666.2m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Blatchley Hall'"].
Anchor = footprint ring vertex-mean (-116.6753295090909, 43.6523396), never the NRHP point [-116.67527424299999, 43.65248469200003].

## Model / stages / palette / heights

1. Massing: documented-form block 18.0x14.0m in footprint frame (u at 90.5°), offset (2,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.62, 0.55, 0.46, 1], roof [0.38, 0.36, 0.34, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture ashlar; eave 7.2m / total 9.4m from nomination stories/dimensions and photo proportion.

Gaps: Half-timbering shown as trim panel band; circular window simplified to small square sash. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 3/3/2/3/2.5 = 2.7; Verdict: HELD; Largest discrepancy: Portico columns float with no pediment/entablature; half-timbered upper story absent.; footprintProblem: one-of-several

Fix: Portico given entablature slab so columns no longer float, pediment face with plain sash circular-window read; half-timbered upper story added as dark studs/rails on all faces; carriage porch entablature + hipped roof; theater addition shrunk/demoted. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: One-of-several outline with additions; circular window simplified to plain sash (no fan disc). Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Fix round (stage 6)

Judge (stage 5) largest discrepancy addressed: Half-timber regression removed: stage-5 black accent grid (accent is glazing [0.10,0.14,0.18]) on all faces replaced with thin brown roof-mat studs at wide spacing on front/ends only and a single sill rail, no mid rail; blank stone lower story given seated sash on back/end faces and theater-addition sash; portico columns stoutened with capitals.
Openings verified exterior-proud: plain sash/door helpers are boxes centred on the
wall plane protruding ~0.085m each side (not face-segment offsets), so east/west
end-wall openings are visible, not sunk; plain sash only, glazing accent
[0.10,0.14,0.18], rendered baseColorFactors checked in candidate.gltf.
Rendered 4 azimuths and regression-compared with stage 5. `rounds/stage-6.gltf`
saved; `sculpt.py` builds it as `candidate.gltf` with no arguments (candidate ==
stage-6 verified), FOOTPRINTS embedded, anchor = footprint ring vertex-mean.
Held status retained pending independent re-judge; no new scores claimed.

## Judge reviews

Scores: 3/3/2/3/2.5 = 2.7
Verdict: HELD
Largest discrepancy: Portico columns float with no pediment/entablature; half-timbered upper story absent.
footprintProblem: one-of-several

Final scores: 3/3/3/3/2.5 = 2.9
Verdict: HELD
Largest discrepancy: One-of-several outline with additions; half-timbering is an exaggerated black grid on all faces (regression) over blank stone lower story.
footprintProblem: one-of-several

Final scores: 3/3/3/3/2.5 = 2.9
Verdict: HELD
Largest discrepancy: One-of-several outline with additions; half-timbering now under-reads as faint studs on plain cream upper story, portico/carriage-porch columns slender, theater addition blank box. Stage-6 removes stage-5 exaggerated black-grid regression and seats lower-story sash.
footprintProblem: one-of-several
