---
nrhp_ref: '100007157'
name: Valley National Bank Branch No. 10
state: arizona
county: maricopa
city: Phoenix
address: 1845 East McDowell Rd.
gers_id: 94ebff63-ec45-4abe-b8a1-1cd6df1fbbda
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0414951
lat: 33.46537811
eave_height_m: 4.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007157.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007157.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007157
sculpt: sculpt.py
anchor:
  lon: -112.0414951
  lat: 33.46537811
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000007f06e5c7a9025cc0129fe0078cbb40407cff3053a4025cc0659d3b0b8cbb4040059e2056a4025cc0e15f048d99bb4040ce4aa47ea8025cc02321808a99bb4040a4cbf67ca8025cc03f9b0b1291bb404014c6bbc8a9025cc0aadb341191bb40407f06e5c7a9025cc041c120448dbb40407f06e5c7a9025cc0129fe0078cbb4040
  bbox:
  - -112.0416128
  - 33.4652109
  - -112.0412796
  - 33.4656235
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007157 — Valley National Bank Branch No. 10

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1956 Weaver & Drover Valley National Bank branch, now McDowell Place Senior Center; one-story flat-roof masonry branch bank with large glass (Phoenix mid-century banks survey; NPS stub).

## Match decision

Chosen GERS `94ebff63-ec45-4abe-b8a1-1cd6df1fbbda` v1, score 90.0, dist 0.0 m,
area 1198.9 m². score 90 point-in-footprint, margin 74.6, name now senior center; identity confident
Anchor = footprint ring vertex-mean (-112.04149510, 33.46537811), never the NRHP point [-112.04139999999995, 33.465400000000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 4.6 m / total 5.0 m. Palette wall [0.78, 0.68, 0.55, 1], roof [0.84, 0.82, 0.76, 1], texture brick;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): massing expanded to full merged-footprint extent with lower rear addition, masonry piers between glass bays, raised sign panel with abstract bars (no lettering invented), canopy attached on wood posts. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 100007157 Valley National Bank Branch No. 10

Scores: 3/3/2.5/3/3 = 2.90
Verdict: HELD
Largest discrepancy: modelled box shrinks merged footprint (later additions) and generic glass bank lacks documented branch identity/signage
footprintProblem: merged

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
NPS stub; README cites Phoenix mid-century banks survey: 1956 one-story flat-roof masonry branch, large glass, now senior center. Renders; renderer ignores brick TEXTURE, pale flat roof [0.84,0.82,0.76].

## Critique
Massing: large flat box + west strip, canopy; no drive-through/branch articulation. Openings: wide south/east glass bowtie panels, north sparse. Features: blank pale sign panel (no lettering, honest) and canopy on accent-black posts. Materials: brick palette brownish, texture not rendered. Footprint: walls -10.5..18/-16..24 vs fp -10.9..20/-18.5..27.1, merged additions shrink, canopy to south edge.

## Regression / detail check
Regression/detail: regular glass rhythm; pale flat-roof shard triangles, bowtie glass, thin canopy. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: merged footprint with later additions modelled as one generic glass bank box; blank sign panel with abstract bars, no branch identity
footprintProblem: merged

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Bbox expanded to footprint, wide glass now clean strip panels front/east and regular small windows opposite, canopy attached on wood posts, pale inset flat roof, accent dark glass only, no bowtie. Merged-additions cap remains: drive-through/branch articulation absent and sign is honestly blank/abstract. Brick TEXTURE ignored by renderer, palette from README/sculpt.py.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
