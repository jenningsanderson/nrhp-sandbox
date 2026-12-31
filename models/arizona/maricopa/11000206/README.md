---
nrhp_ref: '11000206'
name: Eisendrath, Rose, House
state: arizona
county: maricopa
city: Tempe
address: 1400 N College Ave
gers_id: bc7e8437-fa4c-4d92-84d4-8925c2f5f0d2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.93483363
lat: 33.44450654
eave_height_m: 6.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000206.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000206.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000206
sculpt: sculpt.py
anchor:
  lon: -111.93483363
  lat: 33.44450654
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000004b6df310d7fb5bc0f5d5fac7e7b84040aa8c3512d7fb5bc04273428de7b84040d927db1bd7fb5bc0840ce4d9e5b84040c81baa73d6fb5bc08a11d3cfe5b8404081d14087d4fb5bc031e076b2e5b8404016911788d4fb5bc049f4328ae5b8404082ebe5d2d3fb5bc0ba394b7fe5b84040db0539ded3fb5bc0037cb779e3b84040c392bc84d4fb5bc0fd76c883e3b84040930e208dd4fb5bc045717d0ee2b840401250e108d2fb5bc0f24410e7e1b840400c34e900d2fb5bc06e8ece54e3b840400ba47a21d3fb5bc0a3456c66e3b84040b2892716d3fb5bc0143d9578e5b840406bdd616ed2fb5bc01a42846ee5b84040a682e563d2fb5bc08a0b9b5ce7b84040c3503d88d3fb5bc0bfc2386ee7b8404094cca090d3fb5bc0bfc2386ee7b84040c96c3590d3fb5bc072f7de84e7b8404069ff03acd5fb5bc01e2796a5e7b840409f9f98abd5fb5bc0d7602bb2e7b840404b6df310d7fb5bc0f5d5fac7e7b84040
  bbox:
  - -111.9350042
  - 33.444394
  - -111.9346926
  - 33.4445734
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000206 — Eisendrath, Rose, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Rose Eisendrath House 1930 Pueblo adobe by Robert Evans, Section 7 read: two-story irregular L, irregular stucco walls, rounded parapets flat roofs, protruding log vigas, courtyard inner angle, terraces north/east, Spanish-tile roof-deck structures, cantilevered wood balcony porch at courtyard.

## Match decision

Chosen GERS `bc7e8437-fa4c-4d92-84d4-8925c2f5f0d2` v1, score 51.6, dist 45.1 m,
area 272.0 m². score 51.6 polygon-overlap 1.00 name-sim 0.86, point offset 45m; identity confident by name+overlap
Anchor = footprint ring vertex-mean (-111.93483363, 33.44450654), never the NRHP point [-111.93424118799994, 33.44464414266671].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 6.2 m / total 7.4 m. Palette wall [0.88, 0.79, 0.66, 1], roof [0.85, 0.8, 0.72, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): irregular stepped L ranges at differing heights with rounded parapet corners, irregular fenestration, vigas seated into walls, cantilevered balcony beams, north/east terraces with rails, closed tile roof-deck structure seated on flat roof. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 11000206 Eisendrath, Rose, House

Scores: 3/3/2.5/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: irregular L/rounded parapets/terraces reduced to two sharp rectangular boxes with regular window grid
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Real Section 7: 1930 Pueblo adobe Robert Evans, two-storey irregular L, irregular stucco, rounded parapets flat roofs, protruding log vigas, courtyard inner angle, terraces north/east, Spanish-tile roof-deck structures, cantilevered wood balcony porch courtyard. Renders; renderer ignores stucco TEXTURE, pale flat roofs.

## Critique
Massing: L two ranges correct disposition, irregular/stepped/terraces absent. Openings: regular north/east two-storey grid, courtyard arch, bowtie. Features: vigas tiny dots two faces, balcony slab/rail, tile roof-deck gable shard on roof without walls. Materials: adobe stucco palette plausible, tile only shard. Footprint: name+polygon overlap confident despite 45m point offset; modelled close fp, west shrink.

## Regression / detail check
Regression/detail: regular grid vs irregular evidence; pale flat-roof shards, accent-black rail. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3/3.5/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: irregular L/rounded parapets/terraces improved to stepped ranges but corners and openings still read regular/sharp
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Stepped irregular L ranges with terraces, rounded parapet corner cylinders in sculpt.py, vigas seated into north walls, courtyard balcony porch, tile roof-deck element seated, openings sparser/irregular front and regular opposite, clean panels no bowtie, accent dark glass only, bbox close to footprint. Still short of documented irregular stucco/rounded-parapet adobe character; stucco TEXTURE ignored, palette from README.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
