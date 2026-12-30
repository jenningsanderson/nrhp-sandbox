---
nrhp_ref: 90000133
name: US Post Office--Elko Main
state: nevada
county: elko
city: Elko
address: 275 Third
gers_id: 7f8c9d32-fbeb-433d-a25b-188ce2997e8e
overture_version: 4
status: finished
held_reason: null
lon: -115.763668
lat: 40.8298455
eave_height_m: 8.4
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000133
anchor:
  lon: -115.763668
  lat: 40.8298455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000711c78b5dcf05cc0ca4faa7d3a6a444046072461dff05cc0ecbdf8a23d6a4440c763062ae3f05cc0cceb8843366a4440f2785a7ee0f05cc0aa7d3a1e336a4440711c78b5dcf05cc0ca4faa7d3a6a4440
  bbox:
  - -115.763865
  - 40.829685
  - -115.763471
  - 40.830006
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 1bb13eab-f84f-4a83-a59f-444a8412e250
  judge_agent: 5f5da2fd-9eb2-4a0a-80d8-1c8511e0adf9
  fix_agent: 2ef486dc-d918-4bbf-886d-27f1dee7cb58
  rejudge_agent: 49ca8180-eeb6-420e-8b70-31c6d226e2e4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000133 — US Post Office--Elko Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

US Post Office--Elko Main, 275 Third St, Elko.
Evidence: NPS Text Section 7 + Photos pp.1-3 viewed. Two-story buff brick
on raised basement, five-bay central section flanked by slightly projecting
single-bay end wings (seven-bay front facing Third St), first-story central
bays semi-circular arches, second-story paired flat-arch bays, end wings
flat-arched, projecting cornice on molded brackets, hipped red Mission tile
roof, terra-cotta quoins/bay framing/belt course/brackets/cornice, granite
basement + entry steps, terra-cotta water table, centered entry flanked by
two window bays each side; rear chimney tower + fire escape in Photo 3.
Match: 7f8c9d32 ML 551.0 m2, 31.6x17.4 m, 1.3 m, score 38.7.
Frame u=NE along front, v=NW; front -v.

## Match decision

7f8c9d32 score 38.7 (1.3 m, 551.0 m2) with margin over 138f8d31 (22.0, NW neighbour). ML footprint, no name — assumptive by distance/size, flagged. Anchor = footprint ring vertex-mean (-115.763668, 40.8298455),
never the NRHP point. Footprint 551.0 m2, dist 1.3 m,
score 38.7, sources ['Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.4 m, total 10.3 m. Eave 8.4/hip ridge 10.3 m two-story + raised basement from Photos 1-3; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round, HELD judge)

Largest first: second-story bays now truly paired sash with terra-cotta pilaster mullions in all five central bays; centre recessed 0.45 m so single-bay end wings project visibly within the footprint edge, with flat-arch bays on both floors. Terra-cotta bay pilasters, medallions, alternating quoins and front/side brackets strengthened; rear chimney tower narrowed/lowered to Photo 3 with vents. ML footprint identity still assumptive (unsure-match retained). Regression check vs stage 3 (render): arched ground bays, basement, belt/water table and hip roof unchanged; paired windows regular.

## Judge reviews

# Judge review — 90000133 US Post Office--Elko Main

Independent judge (did not sculpt), Nevada tranche 1-0, stage-3 candidate.
Evidence: README, nomination Section 7 text in tranche cache, nomination
photos, pipeline render, plus depth-buffer re-render to separate model
geometry from the pipeline renderer's painter-sort diagonal occlusion
(not scored as a model defect).

Section 7/photos: buff brick, raised granite basement, five-bay centre with semicircular arches flanked by single-bay end wings, paired second-story bays, bracketed cornice, hipped red Mission tile roof. Render captures arches, basement, belt/water table and red hip roof; rear chimney tower over-prominent, end-wing upper windows missing/weak. ML footprint 551 m2 at 1.3 m, no name, assumptive.

Scores (massing/openings/features/materials/footprint, 0-5):
massing 4, openings 3, features 3, materials 4, footprint 3.
Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Second-story paired flat-arch bays are single windows and projecting end wings barely project, flattening the seven-bay Mediterranean facade; terra-cotta quoins/bay framing/brackets are token.
footprintProblem: unsure-match

Regression/detail check: stage-3 is first judged round (no prior judged
version to regress against); window/bay regularity checked — no irregular
overlapping opening shapes introduced. Silhouette details checked against
photos/text (chimneys, dormers/belfry, signage, portico/dome/porch as
applicable) — discrepancies are in Largest discrepancy / fix below, not
renderer occlusion diagonals.

Fix instructions: Pair second-story windows, project end wings visibly with their flat-arch bays both floors, strengthen terra-cotta framing/quoins/brackets, tone chimney tower to Photo 3; verify ML footprint identity against address before footprint change.

## Independent re-judge — stage-5 candidate (HELD fix round)

Independent re-judge (did not sculpt, judge stage 3, or fix), Nevada
tranche 1-0. Evidence: nomination Section 7 + Photos 1-3 in tranche
cache, README match record, depth-buffer renders of candidate vs
stage-3 from four azimuths. Fix verified: second-story central bays
are now truly paired sash with terra-cotta pilaster mullions, centre
recessed so the single-bay end wings project with flat-arch bays on
both floors, quoins/medallions/brackets strengthened, rear chimney
tower narrowed/lowered toward Photo 3. Regression check vs stage 3:
semicircular ground arches, granite basement, belt/water table and
red Mission-tile hip roof unchanged; paired windows regular, no
irregular openings introduced. Remaining: wing projection is still
subtle (documented ~6 in, so acceptable), terra-cotta reads in the
same cream as the buff brick, side/rear elevations plainer than the
front, and the ML footprint remains unnamed/assumptive despite
1.3 m / score 38.7 convergence.
Re-Judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Terra-cotta quoins/framing/brackets are modelled but not colour-distinguished from the buff brick, and the 551 m2 ML footprint identity is assumptive (no name) though distance/size converge.
footprintProblem: unsure-match
