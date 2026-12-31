---
nrhp_ref: '100009871'
name: Melba I.O.OF. Lodge Hall
state: idaho
county: canyon
city: Melba
address: 310 Carrie Rex Avenue
gers_id: a9506f53-ccd8-47d7-8d3c-a3d2eb011964
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.52961375
lat: 43.375004775
eave_height_m: 6.4
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009871
sculpt: sculpt.py
anchor:
  lon: -116.52961375
  lat: 43.375004775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000021dd19b7e2215dc0d0752b9501b0454060e811a3e7215dc07672e19b01b04540306475abe7215dc084e453b6feaf45405c99a6bee2215dc04223d8b8feaf454021dd19b7e2215dc0d0752b9501b04540
  bbox:
  - -116.529765
  - 43.3749607
  - -116.5294626
  - 43.3750491
publishable: false
footprint_problem: none
footprintProblem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009871 — Melba I.O.OF. Lodge Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

NPS nomination not digitized (Text/Photos URLs return placeholder PNG; SG100009871 likewise, checked 2026-12-31). Secondary evidence: built 1919 as Gardner Hotel, kitchen/dining downstairs, ten-plus bedrooms upstairs, rear addition 1922; IOOF bought 1927, remodelled upstairs to meeting/dance hall and altered roof; now Melba Valley Museum (Idaho Architecture Project; Idaho Magazine). Two-story long block on footprint.

## Match decision

Top-scored candidate is the neighbouring US Post Office (named, rejected). Second candidate is named "Melba Valley Museum" in Overture, 12.6m from NRHP point, 236.1m2, 24.3x9.8m rectangle: name convergence with documented museum use proves identity despite lower score. Footprint used at full size, no inset.
Candidate a9506f53-ccd8-47d7-8d3c-a3d2eb011964 v2, score 27.4, dist 12.6m, area 236.1m2, evidence ['dist 12.6m'].
Anchor = footprint ring vertex-mean (-116.52961375, 43.375004775), never the NRHP point [-116.52977920899997, 43.37516225600007].

## Model / stages / palette / heights

1. Massing: 24.3x9.8m block in footprint frame (u at 0°), roof form per evidence.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.56, 0.48, 0.4, 1], roof [0.32, 0.3, 0.28, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture stucco; eave 6.4m / total 8.2m.

Gaps: No nomination text/photos available: wall material/colour, roof form (altered 1927-29), and exact fenestration are inferred, labelled as such; sparse sash only, no invented regular grid beyond hotel-room rhythm; Mapillary panorama search within 250m returned none, so no CC BY-SA imagery used.

## Fix round (stage 5)

Judge (stage 3): Scores: 3/2.5/2.5/3/4 = 3.0; Verdict: HELD; Largest discrepancy: No digitized nomination; generic long block with invented regular windows and no rear addition.; footprintProblem: none

Fix: Invented regular window grid removed: sparse irregular sash only, labelled inferred; documented 1922 rear addition modelled as demoted lower block within footprint; roof lowered TOTAL 8.2->7.7m. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: No digitized nomination exists; material/roof/fenestration remain inferred, not fabricated as documented. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Fix round (stage 6)

Judge (stage 5) largest discrepancy addressed: Stage-5 regression removed: floor/eave bands were drawn around the full footprint rectangle and floated as a detached cream frame over the narrower, lower 1922 rear addition. Bands now scoped to each block's own walls (main cornice seated; addition floor/eave bands seated on addition walls); one inferred addition-front sash added. Form/fenestration remain inferred and labelled as such (no digitized nomination).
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
Largest discrepancy: No digitized nomination; generic long block with invented regular windows and no rear addition.
footprintProblem: none

Final scores: 3/2.5/2.5/3/4 = 3.0
Verdict: HELD
Largest discrepancy: No digitized nomination so form/fenestration inferred; rear-addition roof trim floats as a detached cream frame (stage-5 regression).
footprintProblem: none

Final scores: 3/2.5/2.5/3/4 = 3.0
Verdict: HELD
Largest discrepancy: No digitized nomination (placeholder PDFs, no Mapillary candidates) so form/fenestration inferred and capped unsure; generic long block, sparse windows, blank ends. Stage-6 removes stage-5 floating cream frame regression.
footprintProblem: none
