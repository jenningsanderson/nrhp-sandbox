---
nrhp_ref: '83002359'
name: Baugh, W. H., House
state: idaho
county: lincoln
city: Shoshone
address: E of Shoshone
gers_id: a315ecac-03a8-42ea-9588-dc7e9cfa2c42
overture_version: 4
status: finished
held_reason: null
lon: -114.311044575
lat: 42.96055855
eave_height_m: 3.3
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002359
sculpt: sculpt.py
anchor:
  lon: -114.311044575
  lat: 42.96055855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ffed0d19ea935cc0ad5a88c4f37a454090279364e7935cc06d01a1f5f07a4540785e2a36e6935cc0fbc9bd65f37a45401ec539eae8935cc03b23a534f67a4540ffed0d19ea935cc0ad5a88c4f37a4540
  bbox:
  - -114.3111632
  - 42.9604785
  - -114.310926
  - 42.9606386
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002359 — Baugh, W. H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo from southeast viewed: rectangular lava-rock house, shallow shingled gable roof close eaves exposed rafters, shiplap gables above one-story stone walls, small horizontal casement high in each gable peak, two small gable dormers each roof side, centered door flanked by 1-over-1 sash on gable facade, flush boxed wooden lintels, irregularly coursed rubble with white beaded mortar, full stone rear porch enclosed with asbestos siding.

## Match decision

Chosen GERS a315ecac-03a8-42ea-9588-dc7e9cfa2c42 v4, score 39.5, dist 0.5 m, area 166.3 m2, Overture 2026-12-16.0. Score 39.5, dist 0.5 m; 16.6x10.2 m rectangle, 166 m2; footprint problem none (Overture height 11.9 m rejected as bogus for 1.5-story house).
Anchor = footprint ring vertex-mean (-114.311044575, 42.96055855), never the NRHP point
(-114.31098602999998, 42.96058938300007).
Footprint problem: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -35°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 3.3 m / total 6.1 m from nomination form,
documented dimensions and photo proportion.
Wall [0.35, 0.30, 0.25, 1], roof [0.27, 0.24, 0.21, 1], accent [0.08, 0.11, 0.14, 1], texture stone.
Gaps: Dormer windows plain; rear enclosed porch as lower rear block.

## Stage 5 fix (2026-12-31, after HELD stage-3 judge 4/3/3/2/3 = 3.00)

Shiplap gables and dormers now light against darker lava-rock walls/roof, with gable siding lines and light asbestos rear-porch siding; palette separated. FootprintProblem none.
footprintProblem: none. Candidate equals `rounds/stage-5.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Stage 6 targeted fix (2026-12-31, after independent re-judge)

E/W inward-offset root cause fixed; openings proud, dark glazing, panelized walls. Gable facade now shows centred door, flanking 1-over-1 sash and peak casement; rear gable casement moved onto house gable (was floating over porch). Dormers rebuilt larger (1.4 m wide) with fronts near the eave and front-only shiplap gables -- no longer tiny/sunk. Shiplap gables/dormers in pale trim [0.92,0.88,0.78] with dark siding lines against lava rock. Rear porch shrunk, stone base, door + windows on rear and sides -- no longer a blank cream slab. Render-verified 4 azimuths z-buffered. footprintProblem: none.
Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Judge reviews

Judged: rounds/stage-3.gltf (independent judge, 4 rotations vs nomination text/photos)
Scores: 4/3/3/2/3 = 3.00
Verdict: HELD
Largest discrepancy: Uniform dark palette loses the shiplap gables above the lava-rock walls
footprintProblem: none
Final scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Gable-facade centered door, flanking sash and peak casements are missing; dormers are tiny/sunk and rear porch is a blank cream slab
footprintProblem: none
Final scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Roof remains steep/long versus the shallow gable in the photo, though door, peak casements, dormers and shiplap two-tone now read clearly
footprintProblem: none
