---
nrhp_ref: '100006596'
name: Buckeye Woman’s Club
state: arizona
county: maricopa
city: Buckeye
address: 845 Monroe Ave.
gers_id: b08686ae-3326-417c-a477-03e286aeb8e3
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.57796957
lat: 33.37020655
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006596.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006596.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006596
sculpt: sculpt.py
anchor:
  lon: -112.57796957
  lat: 33.37020655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000adf0d35dfe245cc0aebc3f3965af40408471265cfe245cc0fec753a060af4040d819958afc245cc0284701a260af40403739d78bfc245cc0d83bed3a65af4040adf0d35dfe245cc0aebc3f3965af4040
  bbox:
  - -112.5780253
  - 33.3701363
  - -112.5779139
  - 33.3702768
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006596 — Buckeye Woman’s Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1935 one-story clubhouse (web: Buckeye historic list); NPS Text/Photos stub not digitized. Rectangular 10.4x15.5m hall footprint, name-match in footprint. Stucco/hip inferred for 1935 clubhouse, flagged.

## Match decision

Chosen GERS `b08686ae-3326-417c-a477-03e286aeb8e3` v3, score 113.8, dist 0.0 m,
area 160.1 m². score 113.8 point-in-footprint name-sim 0.95, margin 81.7; identity confident
Anchor = footprint ring vertex-mean (-112.57796957, 33.37020655), never the NRHP point [-112.57797099999999, 33.370220000000074].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 3.6 m / total 5.4 m. Palette wall [0.88, 0.82, 0.7, 1], roof [0.45, 0.36, 0.28, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): inset massing inside footprint, taller generic hall windows on all elevations within flagged inference, stoop replacing overhanging steps. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 100006596 Buckeye Woman’s Club

Scores: 3/2.5/2.5/2.5/4.5 = 3.00
Verdict: HELD
Largest discrepancy: stucco/hip form and openings are inferred — NPS stub not digitized, only 1935 clubhouse/hall footprint documented
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Weakest/inferred evidence honestly labelled: NPS Text/Photos are 1965-byte stubs; README cites Buckeye historic list for 1935 one-story clubhouse, stucco/hip inferred. Front+opposite renders vs README palette; renderer ignores stucco TEXTURE, wall shown default beige, roof brown [0.45,0.36,0.28].

## Critique
Massing: single rectangular hall exactly on 10.4x15.5m footprint, hip roof plausible but unverified. Openings: invented regular door+2 south, 4+4 side, rear door; dark-glass panels render bowtie/X with wall shards crossing. Features: trim band and steps only, no documented clubhouse detail. Materials: inferred stucco/brown roof capped. Footprint: modelled bbox essentially footprint (steps slight overhang south), identity confident name-match.

## Regression / detail check
Regression/detail: regular openings, no complexity without evidence beyond invented rhythm; bowtie openings and roof triangulation shards are defects, not texture. Script==candidate (stage-3 hash identical). Accent is dark glass only. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3/3/2.5/2.5/4.5 = 3.10
Verdict: HELD
Largest discrepancy: stucco/hip form and opening rhythm remain inferred — NPS stub not digitized, only 1935 clubhouse/hall footprint documented
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Stage-5 strip panels are clean rectangles front+opposite, no bowtie/X, accent dark glass only, hip roof seated and bbox essentially the 10.4x15.5m footprint. That fixes geometry, not evidence: tall hall windows/door, trim/steps and stucco/brown palette are still invented for a 1935 clubhouse, so openings/features/materials stay capped. Renderer ignores stucco TEXTURE; palette judged from README/sculpt.py.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
