---
nrhp_ref: '10001167'
name: Smith, Walter Lee, House
state: arizona
county: maricopa
city: Phoenix
address: 7202 N 7th Ave
gers_id: 51c1136b-c90d-496b-95a3-ece3b6cc51d9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0829951
lat: 33.5423283
eave_height_m: 5.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001167
sculpt: sculpt.py
anchor:
  lon: -112.0829951
  lat: 33.5423283
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000adbeba2a50055cc03b1dc87a6ac54040efad484c50055cc0018750a566c54040c0779b374e055cc01fa0fb7266c540400e15e3fc4d055cc039b5334c6dc540401f4c8a8f4f055cc07ba4c16d6dc54040d7851f9c4f055cc09faeee586cc54040adbeba2a50055cc06f2a52616cc54040957cec2e50055cc02e3bc43f6cc54040dd28b2d650055cc0cf328b506cc54040956247e350055cc0db148f8b6ac54040adbeba2a50055cc03b1dc87a6ac54040
  bbox:
  - -112.083062
  - 33.542189
  - -112.082885
  - 33.542402
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10001167 — Smith, Walter Lee, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Walter Lee Smith House 1926 Tudor Revival, Section 7 summary read: two-story cast stone + brick, stucco/half-timber gables, high-pitch cross-gable roof, rear gable dormers, overhanging eaves exposed rafters.

## Match decision

Chosen GERS `51c1136b-c90d-496b-95a3-ece3b6cc51d9` v2, score 21.2, dist 18.8 m,
area 286.7 m². nearest 18.8m score 21.2 assumptive identity_held; only plausible house footprint, road frontage 7th Ave west
Anchor = footprint ring vertex-mean (-112.08299510, 33.54232830), never the NRHP point [-112.08269651299997, 33.542186781000055].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 5.4 m / total 9.0 m. Palette wall [0.76, 0.68, 0.58, 1], roof [0.44, 0.38, 0.34, 1], texture stone;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): rear gable dormers as closed boxes seated on the east/rear slope, half-timber south gable panel with wood grid, exposed rafter ends seated under eaves, east/south elevations fenestrated. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 10001167 Smith, Walter Lee, House

Scores: 3/2.5/2/2.5/3 = 2.60
Verdict: HELD
Largest discrepancy: rear gable dormers modelled as open boxes on front/west slope; half-timber gable is a pale panel, assumptive identity
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Real Section 7 summary: 1926 Tudor Revival two-storey cast stone+brick, stucco/half-timber gables, high-pitch cross-gable, rear gable dormers, overhanging eaves exposed rafters. Renders; renderer ignores stone TEXTURE.

## Critique
Massing: high main gable + cross-gable wing plausible. Openings: west regular two-storey + arch door, east sparse, bowtie. Features: two west dormer boxes detached-looking, half-timber panel, band; rafters/eaves absent. Materials: single stone texture/palette cannot show cast stone/brick/stucco/half-timber. Footprint: assumptive nearest 18.8m cap 3; modelled shrink ~1.2m all sides vs fp.

## Regression / detail check
Regression/detail: dormer placement contradicts rear evidence; roof shards, blank south/east. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3/2.5/3 = 3.10
Verdict: HELD
Largest discrepancy: assumptive identity cap; single stone material cannot show cast stone/brick/stucco/half-timber combination
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Rear east-slope gable dormers are closed boxes seated into slope, half-timber south gable panel with wood timber grid, exposed rafter ends seated under eaves, arched entry and regular two-storey openings east/west clean with no bowtie, accent dark glass only, bbox widened toward footprint. High-pitch cross-gable massing plausible, but assumptive nearest-match identity_held and material simplification keep it held; stone TEXTURE ignored.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
