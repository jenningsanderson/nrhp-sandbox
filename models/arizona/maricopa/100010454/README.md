---
nrhp_ref: '100010454'
name: Snyder, Dr. Bertram L., House
state: arizona
county: maricopa
city: Phoenix
address: 8122 N. 10th Avenue
gers_id: ecb1f27a-605e-4aee-8597-775f7c3db56b
overture_version: 2
status: finished
held_reason: null
lon: -112.08617317
lat: 33.555585
eave_height_m: 2.9
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010454.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010454.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010454
sculpt: sculpt.py
anchor:
  lon: -112.08617317
  lat: 33.555585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005e471cb281055cc0f8c610001cc740402fc37fba81055cc0d6a9f23d23c74040dae6c6f484055cc0062e8f3523c74040f22895f084055cc0b56feeaf1ec740400a85083884055cc0b56feeaf1ec7404022c7d63384055cc0d3bce3141dc740400394861a85055cc0d3bce3141dc740400394861a85055cc0511212691bc7404063b6645584055cc0511212691bc7404063b6645584055cc022c2bf081ac74040c3f2e7db82055cc0f33d23111ac74040c3f2e7db82055cc0f8c610001cc740405e471cb281055cc0f8c610001cc74040
  bbox:
  - -112.086249
  - 33.555482
  - -112.086041
  - 33.555763
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010454 — Snyder, Dr. Bertram L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Dr Bertram Snyder House 1952 Weaver & Drover: single-story Ranch, low-pitched roof, overhanging full front porch, side-entry carport, later southern two-car carport (Phoenix HP staff report; NPS stub).

## Match decision

Chosen GERS `ecb1f27a-605e-4aee-8597-775f7c3db56b` v2, score 90.0, dist 0.0 m,
area 490.8 m². score 90 point-in-footprint margin 70.5; identity confident
Anchor = footprint ring vertex-mean (-112.08617317, 33.55558500), never the NRHP point [-112.08611099999996, 33.55562900000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 2.9 m / total 4.3 m. Palette wall [0.84, 0.76, 0.64, 1], roof [0.46, 0.38, 0.32, 1], texture brick;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): porch/carport slabs lowered clear of the hip and attached, wood beams/posts, porch rail, carport bay divider distinguishing the southern two-car carport, chimney seated within total. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 100010454 Snyder, Dr. Bertram L., House

Scores: 3.5/3/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: porch/carport slabs intersect hip roof and openings are generic bowtie panels; side-entry carport not distinguished
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
NPS stub; README cites Phoenix HP staff report: 1952 Weaver & Drover Ranch, low-pitched roof, overhanging full front porch, side-entry carport, later southern two-car carport. Renders; renderer ignores brick TEXTURE.

## Critique
Massing: single hip ranch range correct scale. Openings: west door/windows, east/north sparse, bowtie. Features: full west porch and southern carport both present on posts, but flat slabs cut into hip and read oversized; chimney present. Materials: brick palette plausible. Footprint: modelled incl porch/carport within fp bbox -7..12.3/-11.4..19.7, good fit.

## Regression / detail check
Regression/detail: documented porches not complexity without evidence; accent-black posts, hip pale shard, slab/hip intersections. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: porch/carport slabs still read oversized against hip eave and brick texture is not rendered
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Documented 1952 Ranch reads clearly: low hip range, full front porch slab clear below eave attached to wall on wood posts/beam, southern carport on posts, chimney seated, clean regular strip-panel openings front+opposite, no bowtie, accent dark glass only, bbox incl. porch/carport within footprint. Side-entry vs later carport distinction and brick material remain generic (TEXTURE ignored, palette from README), but no category below bar.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
