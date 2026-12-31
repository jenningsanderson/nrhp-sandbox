---
nrhp_ref: '73000558'
name: Draper-Adkins House
state: delaware
county: sussex
city: Milton
address: 204 Federal St.
gers_id: a7b05576-f9f5-419e-b797-4d29f7527a2b
overture_version: 2
status: held
lon: -75.31090924
lat: 38.77668893
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000558
anchor:
  lon: -75.31090924
  lat: 38.77668893
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b5b05d90e3d352c00bf54fcb6a634340e4767984e4d352c070e8d2646b634340b520efb0e4d352c0d53db2b96a6343406c51b010e7d352c0f27e37386c634340c5820c2ee7d352c07677f8c66b634340c53a55bee7d352c0404a91216c634340422b8b1de8d352c005c24eb16a634340d21c59f9e5d352c07d6eb2576963434084680822e6d352c030bdfdb968634340a387eb62e4d352c0d74922a067634340b5b05d90e3d352c00bf54fcb6a634340
  bbox:
  - -75.3110422
  - 38.7765999
  - -75.3107644
  - 38.7767401
publishable: false
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive: point in rear garage, merged/too-deep
  footprint'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; identity assumptive: point in rear garage, merged/too-deep
    footprint'
  sculptor_agent: bd9b7b32-1de3-4488-a350-306b6976d918
  judge_agent: 3b092d74-7a16-433c-a136-56942da6cb17
  fix_agent: f100c7d2-0b0b-406f-bdd9-ca8f88a0987b
  rejudge_agent: a712c76b-ce2c-4beb-b17a-42d31ba9ec90
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000558 — Draper-Adkins House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence
Section 7: five-bay, single-pile, 2-1/2-storey, east frontage, weatherboard on brick foundations, two-storey portico, shingle roof with two segmental-arch dormers, lower rear dining/kitchen wing, street-edge siting. Photo p.3: light siding, dark shutters, balcony-railed portico, dormers, end chimneys, screened side porch.
## Match decision
REASSIGNED. Top 99f0c6e0 (90.0, point-in, 50.0 m2, garage) rejected - point in rear garage. Chosen house a7b05576 (35.4, 4.6 m, 182.3 m2, irregular main+rear-wing plan). Northern plain rectangle 8bd88ab1 (233.3 m2) rejected as too large/deep. Identity assumptive-confident by class/plan/address proximity.
## Stages
1 massing: main block, rear wing, far wing, side porch. 2 openings/features: five-bay front, portico/balcony/steps, dormers, wing windows. 3 materials: light weatherboard, dark shutters/roof, chimneys, cornice, brackets.
Uncertainties: main-block depth in footprint is deeper than single-pile ideal (portico/wing merged); dormer arch simplified to gabled dormer. No Mapillary used.
Heights: eave 6.2 m, total 9.0 m. Eave 6.2/ridge 9.0 m from 2.5-storey photo proportion; Overture height 4.02 m noted, below eave, not used.
Chosen footprint: 182.3 m2, score 35.4, dist 4.6 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None, class house.

## Stage 5 (fix round)
Judge largest discrepancy addressed: orientation reworked — five-bay facade, two-storey portico, shutters and dormers moved from the SSW long side to the ENE (-v) face, matching the nomination's east frontage and the southeast photo view (ESE gable end with attic window retained). Main block depth reduced 8.0 m to 6.0 m single-pile; rear dining/kitchen wing now extends behind the main block (+v/SSW) instead of along the facade axis; screened porch placed at the ESE/rear lobe; WNW footprint lobe retained as a lowered side extension. Dormers given segmental-arch fronts; foundations changed from light trim to dark brick tone. Merged-footprint identity remains assumptive (index/GERS unchanged). Render viewed (fixed isometric angle shows rear/gable; front faces ENE away from that camera); candidate == rounds/stage-5.gltf verified by cmp.

## Judge reviews

# Judge review — 73000558 Draper-Adkins House

Independent judge (did not sculpt). Evidence: nomination Text Section 7, Photos exterior
p.3 (view from southeast, Sep 1972), README/sculpt.py, own render of candidate.gltf
(judge-scratch-A3/render-73000558.png; render script ignores wall texture, so colour
judged from sculpt.py WALL/TEXTURE).

Final scores: 2.5/3/3.5/4/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Five-bay facade, portico and dormers are placed on the SSW long side (+v at ANG 158.2 deg) with a gable end facing ESE, contradicting the nomination's east frontage and southeast photo view — facade/roof orientation vs footprint needs rework.
footprintProblem: merged

- Massing/roof 2.5: main block plus lower rear wing and side porch volumes exist, but main block is 9.8x8.0 m — far deeper than the documented single-pile plan — and the "rear" wing extends WNW along the facade axis, reading as a side wing; ridge/facade orientation conflicts with east frontage (sculpt.py comment claims +v is NNE, it is SSW).
- Openings/bays 3: five-bay rhythm, centre door, shuttered windows and gable attic window are correct in themselves but on the wrong face; rear/side fenestration is invented regular rhythm.
- Features 3.5: two-storey portico with balcony rail, columns, brackets and steps, two dormers, end chimneys and screened side porch all present; dormers are gabled, not segmental-arch as documented/photographed, and portico scrollwork is simplified.
- Materials/color 4: light weatherboard, dark shingle roof and dark shutters match photo; foundation is light trim rather than brick.
- Footprint fit 2.5: near-square main footprint (merged main/portico/wing) forces the too-deep block; portico protrudes beyond the outline and the far wing is shifted vs the outline notch.
- Identity: assumptive — house-class footprint 4.6 m from the point (point itself in a rear garage) with a main-plus-wing plan is plausibly this house, but the merged/too-deep footprint and orientation conflict leave the match unproven.

## Re-Judge (independent, stage-5; did not sculpt or fix)

Evidence: initial JUDGE.md, README stage-5 note, sculpt.py (incl. footprint outline converted to sculpt uv frame), nomination Text Section 7 + Photos exterior p.3 view from southeast (cache-A3), fresh render of candidate.gltf (candidate == rounds/stage-5.gltf verified by cmp; fixed isometric render shows rear/gable, ENE front faces away, so facade checked in sculpt.py coordinates).

Re-Judge scores: 3.5/3.5/4.0/4.0/2.5 = 3.5
Verdict: HELD
Largest discrepancy: Merged footprint's WNW lobe is modelled as a ~10 m lower side extension with no nomination/photo evidence, and the WNW half of the facade spills into the footprint notch (u -5.9..-1.4, v -5.2..-3.0), so identity/footprint fit remain unproven.
footprintProblem: merged

Stage-5 FIXED the initial largest discrepancy: five-bay facade, two-storey portico, shutters and dormers moved from the SSW long side to the ENE (-v) face matching the nomination's east frontage and southeast photo, main-block depth reduced 8.0 m to 6.0 m single-pile, rear dining/kitchen wing now behind the main block (+v/SSW), dormers given segmental-arch fronts, foundations dark brick tone. HELD nonetheless: footprint fit 2.5 (pass requires footprint >=3, none <3) because the merged WNW lobe is retained as built volume without evidence and the facade/portico extend beyond the outline notch/front edge; identity remains assumptive (GERS/index unchanged).
- Massing/roof 3.5: single-pile main block, lower rear wing and screened ESE/rear porch now oriented per nomination/photo; the lowered WNW side extension and far lobe are footprint-driven complexity without documentary evidence.
- Openings/bays 3.5: regular five-bay ENE front with centre door, shuttered windows and ESE gable attic window correct; rear/side/lobe fenestration is invented regular rhythm.
- Features 4.0: two-storey portico with balcony rail, columns, brackets and steps, two segmental-arch dormers, end chimneys and screened porch all present; scrollwork simplified.
- Materials/color 4.0: light weatherboard, dark shingle roof/shutters and dark brick-tone foundation match photo/text.
- Footprint fit 2.5: volumes largely follow the 182.3 m2 outline but facade spills into the notch, portico protrudes beyond the front edge, and the merged lobe may not be this house; match unproven. No other stage-5 regression found.
