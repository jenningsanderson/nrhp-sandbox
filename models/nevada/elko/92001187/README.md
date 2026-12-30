---
nrhp_ref: 92001187
name: Gold Creek Ranger Station
state: nevada
county: elko
city: Mountain City
address: E of Mountain City, Humboldt NF
gers_id: 4b5c92ec-babd-40f6-818a-78b9740221c5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.6759438
lat: 41.75104295
eave_height_m: 3.3
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001187
anchor:
  lon: -115.6759438
  lat: 41.75104295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000055a4c2d842eb5cc0a034d42824e044406c1107bf43eb5cc06c89a6fd20e0444037d3ce7a42eb5cc090eff73020e0444020668a9441eb5cc0c49a255c23e0444055a4c2d842eb5cc0a034d42824e04440
  bbox:
  - -115.6760099
  - 41.7509824
  - -115.6758777
  - 41.7511035
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1bb13eab-f84f-4a83-a59f-444a8412e250
  judge_agent: 5f5da2fd-9eb2-4a0a-80d8-1c8511e0adf9
  fix_agent: 2ef486dc-d918-4bbf-886d-27f1dee7cb58
  rejudge_agent: 49ca8180-eeb6-420e-8b70-31c6d226e2e4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001187 — Gold Creek Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Gold Creek Ranger Station (compound, 1910-1938), E of Mountain City.
Evidence: NPS Text Section 7 + Photos 1-10 viewed. Nine wood-frame single
story gable buildings, white with green trim. Modelled building = dwelling/
office (Photo 1, key 1): original 22x28 ft rectangular frame, gabled wood
shingle (now asbestos) roof, cove shiplap, 1915 storage-shed addition on west
side with hip roof, 1916 screened half-width drop-roof porch on front/east
covering entry, interior brick chimney, concrete slab. Other compound
buildings (root cellar, gas house, barn, cabins, garage, shop) NOT modelled.
MATCH FLAG (assumptive, complex): nearest 4b5c92ec ML (81.4 m2, 11.6x7.0 m,
14.1 m W, score 25.9) taken as dwelling+addition; identity among nine
compound buildings unverified (could be a cabin of similar size).
Frame u=NNE along dwelling, v=WNW; porch/front -v (ESE).

## Match decision

Assumptive nearest <=25 m: 4b5c92ec (81.4 m2, 14.1 m, score 25.9) modelled as dwelling+1915 addition; complex of nine buildings, identity unverified — footprintProblem candidate. Next d60a3d6b 116.6 m2 at 24.9 m. Anchor = footprint ring vertex-mean (-115.6759438, 41.75104295),
never the NRHP point. Footprint 81.4 m2, dist 14.1 m,
score 25.9, sources ['Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.3 m, total 5.2 m. Eave 3.3/ridge 5.2 m single-story dwelling from Photo 1; Overture ML height 2.11 m rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round, HELD judge)

Largest first: dwelling identity among nine compound buildings still unverified (one-of-several retained; no footprint change). Screened half-width porch rebuilt pale (knee panel/head rail/posts, narrower screens), chimney recoloured brick-brown and widened, window glass dark not green (accent changed; green survives only as dark trim band), addition lowered/narrowed with trim-board separation at its hip junction. Regression check vs stage 3 (render): dwelling/addition/porch massing and window rhythm unchanged, no green glass/chimney.

## Judge reviews

# Judge review — 92001187 Gold Creek Ranger Station

Independent judge (did not sculpt), Nevada tranche 1-0, stage-3 candidate.
Evidence: README, nomination Section 7 text in tranche cache, nomination
photos, pipeline render, plus depth-buffer re-render to separate model
geometry from the pipeline renderer's painter-sort diagonal occlusion
(not scored as a model defect).

Section 7/Photo 1: 22x28 ft dwelling/office, gable roof, cove shiplap white/green trim, west hip-roof storage addition, front screened drop-roof porch, interior brick chimney. Render has dwelling+addition+porch massing, but addition hip merges awkwardly, porch over-wide/solid green, chimney green, windows green-filled. Other eight compound buildings correctly not modelled, but that makes footprint choice one-of-several.

Scores (massing/openings/features/materials/footprint, 0-5):
massing 3, openings 3, features 2, materials 3, footprint 2.
Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Modelled dwelling identity among nine compound buildings is unverified (nearest ML 81.4 m2, 14.1 m, score 25.9), and screened porch is solid green glass-like panels with green chimney/window glass — porch/chimney identity details wrong (brick chimney, screened half-width porch).
footprintProblem: one-of-several

Regression/detail check: stage-3 is first judged round (no prior judged
version to regress against); window/bay regularity checked — no irregular
overlapping opening shapes introduced. Silhouette details checked against
photos/text (chimneys, dormers/belfry, signage, portico/dome/porch as
applicable) — discrepancies are in Largest discrepancy / fix below, not
renderer occlusion diagonals.

Fix instructions: First verify which compound footprint is dwelling/office (key 1) vs cabin/garage/shop; if unverifiable keep one-of-several flag. Recolour chimney brick, porch as screened (pale/mesh, posts) half-width, windows dark not green, separate addition hip roof junction.

## Independent re-judge — stage-5 candidate (HELD fix round)

Independent re-judge (did not sculpt, judge stage 3, or fix), Nevada
tranche 1-0. Evidence: nomination Section 7 (dwelling/office key 1:
22x28 ft, west hip-roof storage addition, screened half-width drop-roof
porch, interior brick chimney, white with green trim) + Photo 1 in
tranche cache, README match record, depth-buffer renders of candidate
vs stage-3 from four azimuths. Fix verified: porch rebuilt narrower
and pale-framed (knee panel/head rail/posts), chimney recoloured
brick-brown, window glass dark instead of green, addition
lowered/narrowed with trim separation at the hip junction. Regression
check vs stage 3: dwelling/addition/porch massing and window rhythm
unchanged, no irregular openings; but the documented green trim is now
largely lost (dark trim band only) and porch screens still read as
dark solid panels rather than screening. Identity among the nine
compound buildings remains unverified.
Re-Judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Modelled dwelling identity among nine compound buildings is unverified (nearest ML 81.4 m2, 14.1 m, score 25.9 — could be a similar cabin); white-with-green-trim identity also weak in the candidate palette.
footprintProblem: one-of-several
