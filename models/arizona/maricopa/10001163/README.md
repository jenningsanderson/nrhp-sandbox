---
nrhp_ref: '10001163'
name: Diller, Adam, House
state: arizona
county: maricopa
city: Phoenix
address: 8702 N 7th Ave
gers_id: 883d3adb-6449-4859-b94a-425bb8206452
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08283633
lat: 33.56362667
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001163
sculpt: sculpt.py
anchor:
  lon: -112.08283633
  lat: 33.56362667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000056f88e754c055cc0a5619dcf25c840402c79e1734c055cc09f701bb226c84040139ed0eb4f055cc069e78fc426c84040e31934f44f055cc054e57b4622c84040575aeb304b055cc0e371512d22c84040b05d352a4b055cc0ff64e7c825c8404056f88e754c055cc0a5619dcf25c84040
  bbox:
  - -112.083005
  - 33.563543
  - -112.0827127
  - 33.5636831
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10001163 — Diller, Adam, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Adam Diller House, Section 7 read: 1.5-story rusticated block, belcast hipped asphalt roof, central dormer, partial wraparound front porch Ionic columns on rusticated piers, clapboard sleeping quarters rear, chimneys north slope/transition/NE corner. Fronts east on 7th Ave.

## Match decision

Chosen GERS `883d3adb-6449-4859-b94a-425bb8206452` v1, score 27.4, dist 12.6 m,
area 386.8 m². nearest 12.6m score 27.4 assumptive identity_held; 387m2 footprint incl rear quarters, road frontage east
Anchor = footprint ring vertex-mean (-112.08283633, 33.56362667), never the NRHP point [-112.08281534699995, 33.56379537000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 3.6 m / total 6.0 m. Palette wall [0.78, 0.72, 0.64, 1], roof [0.4, 0.36, 0.34, 1], texture ashlar;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): partial wraparound porch only (east + south return), Ionic columns on rusticated piers with entablature, closed central dormer seated on hip slope, third chimney seated. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 10001163 Diller, Adam, House

Scores: 3.5/3/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: partial wraparound porch on Ionic columns/rusticated piers modelled as full slabs on thin posts; assumptive identity
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Real Section 7: 1.5-storey rusticated block, belcast hipped asphalt roof, central dormer, partial wraparound front porch Ionic columns on rusticated piers, clapboard sleeping quarters rear, chimneys. Fronts east. Renders; renderer ignores ashlar TEXTURE.

## Critique
Massing: hip main + rear gable sleeping quarters + dormer correct. Openings: east door/windows, north/south regular, bowtie; upper dormer only. Features: east+south porch slabs overlap corner, posts not Ionic/piers; chimneys present. Materials: single ashlar texture cannot show rusticated block vs clapboard. Footprint: assumptive nearest 12.6m cap 3; modelled bbox close fp.

## Regression / detail check
Regression/detail: porch extent over-modelled vs partial; accent-black posts, roof shards. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: assumptive identity cap; partial wraparound porch piers/columns still chunky and porch extent simplified
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Porch now on rusticated-look piers with columns, central dormer closed box seated on east hip slope, rear clapboard sleeping quarters with windows, chimneys seated, clean regular openings front+opposite, no bowtie, accent dark glass only, bbox close to footprint. Single ashlar TEXTURE cannot show rusticated block vs clapboard (renderer ignores it anyway); assumptive nearest-match identity_held caps footprint.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
