---
nrhp_ref: '72000438'
name: Nampa Depot
state: idaho
county: canyon
city: Nampa
address: 12th Ave. and Front St.
gers_id: 27a18ff6-3da1-47ee-a454-ab50fc4b03d1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.55876596521739
lat: 43.57958426086957
eave_height_m: 5.6
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000438.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000438.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000438
sculpt: sculpt.py
anchor:
  lon: -116.55876596521739
  lat: 43.57958426086957
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000629dcf25c1235dc0ada987c32dca4540b6735078bf235dc04f93196f2bca4540e00f3fffbd235dc02af97da42dca4540dd561fb4c3235dc0d9e1f95635ca45409b8f6b43c5235dc0390a100533ca454042ebe1cbc4235dc0f25d4a5d32ca454078a27fddc4235dc0ab3bbb2132ca45404e23d2dbc4235dc07528f9c731ca454012503cc2c4235dc0f349dd8431ca45409ba9108fc4235dc0052b984231ca454066ad5747c4235dc0f3bfa61831ca454042ee7d05c4235dc05e00d01731ca45404eca49cdc3235dc05e2ee23b31ca45405b4d8d86c2235dc08e5c925e2fca45404927b792c2235dc0e831ca332fca454073a66494c2235dc0ac1919e42eca454091ed2186c2235dc0c4ffc2972eca454037bcc568c2235dc04221a7542eca45402035dc36c2235dc08fbeee192eca4540435376fac1235dc0a1cdbbfb2dca45404a134abac1235dc0cb4c69fd2dca4540eac5f594c1235dc06b44300e2eca4540f06ec042c1235dc0067fbf982dca4540629dcf25c1235dc0ada987c32dca4540
  bbox:
  - -116.558915
  - 43.5794505
  - -116.5584715
  - 43.5797528
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000438 — Nampa Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: high (name match).

## Evidence (Section 7 read; Photos PDF viewed)

Pressed brick and sandstone depot 113ft7in by 36ft10in, eclectic Romanesque/Renaissance/Baroque, massive central French Renaissance block flanked by two advancing Baroque bays, dormers above bays ending in ogee arches with ornate finials, finials at roof points, reddish tile/shingle roof. Historic photo shows steep tile roofs, central tower-like block, arched entry and flanking bays.

## Match decision

Candidate named Nampa Train Depot, 10.2m from point, 38.6x13.0m vs documented 34.6x11.2m: accepted, modelled at documented size.
Candidate 27a18ff6-3da1-47ee-a454-ab50fc4b03d1 v2, score 49.4, dist 10.2m, area 428.3m2, evidence ['dist 10.2m', "name-sim 0.79 'Nampa Train Depot'"].
Anchor = footprint ring vertex-mean (-116.55876596521739, 43.57958426086957), never the NRHP point [-116.55887634299995, 43.57953191100006].

## Model / stages / palette / heights

1. Massing: documented-form block 34.6x11.2m in footprint frame (u at 137.2°), offset (0,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.48, 0.27, 0.2, 1], roof [0.54, 0.24, 0.17, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture brick; eave 5.6m / total 10.2m from nomination stories/dimensions and photo proportion.

Gaps: Ogee dormer arches approximated with gabled dormer boxes and finial cones; sandstone trim shown as trim bands. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 3/2.5/2.5/3/4 = 3.0; Verdict: HELD; Largest discrepancy: Central tower block too low/plain; arched entry, ogee dormers and steep tile roofs flattened.; footprintProblem: none

Fix: Central tower block raised (walls to 8.3m, TOTAL 10.2->11.5m) with sandstone entablature and steep tile roof; side roofs steepened; advancing bays given hipped roofs; dormers enlarged with ogee-profile stacked caps and finials; entry and facade windows segmental-arched. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Ogee arches approximated by stacked profile; finials are finials, not spires/statues. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Fix round (stage 6)

Judge (stage 5) largest discrepancy addressed: Advancing bays rebuilt rounded (faceted cylinders intersecting the main wall, conical tile caps, sandstone cornice rings) instead of square boxes; ogee dormers enlarged with swell/taper/neck profile and larger arched sash seated into the roof slope; central tower given corner turrets with conical caps and a sandstone band; finials changed from cream trim (white spikes) to dark roof-mat and reduced; facade arches reseated on the main wall (were 0.6m proud/floating) and bay sash placed on the cylinder surface.
Openings verified exterior-proud: plain sash/door helpers are boxes centred on the
wall plane protruding ~0.085m each side (not face-segment offsets), so east/west
end-wall openings are visible, not sunk; plain sash only, glazing accent
[0.10,0.14,0.18], rendered baseColorFactors checked in candidate.gltf.
Rendered 4 azimuths and regression-compared with stage 5. `rounds/stage-6.gltf`
saved; `sculpt.py` builds it as `candidate.gltf` with no arguments (candidate ==
stage-6 verified), FOOTPRINTS embedded, anchor = footprint ring vertex-mean.
Held status retained pending independent re-judge; no new scores claimed.

## Judge reviews

Scores: 3/2.5/2.5/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Central tower block too low/plain; arched entry, ogee dormers and steep tile roofs flattened.
footprintProblem: none

Final scores: 3.5/3/3/3.5/4 = 3.4
Verdict: HELD
Largest discrepancy: Central tower block and ogee dormers still plain/tiny vs ornate photo; advancing bays not rounded, finials read as white spikes.
footprintProblem: none

Final scores: 3.5/3/3/3.5/4 = 3.4
Verdict: HELD
Largest discrepancy: Central tower still low/plain pyramid vs steep ornate Baroque block; ogee dormers tiny, finials/turrets crude, rear blank. Stage-6 rounded advancing bays improve on stage 5, no regression.
footprintProblem: none
