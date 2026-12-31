---
nrhp_ref: 84002434
name: Cross, Charles W., House
state: utah
county: weber
city: Ogden
address: 451 17th St.
gers_id: d9013f3b-8d90-49e9-96ff-f015f65ace18
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.98029947
lat: 41.2361459
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002434.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002434.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002434
anchor:
  lon: -111.98029947
  lat: 41.2361459
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009600a19ab7fe5bc05a4f08782d9e4440726fd97cb7fe5bc0eabc7ca1369e44409c78bdeab7fe5bc03dbbd7a4369e4440559b49e5b7fe5bc0726c3d43389e4440dd330175b9fe5bc096e6fb4e389e4440ad815259b9fe5bc0a91e1fe3409e4440bf767aefb9fe5bc091dc50e7409e444089bfdcddb9fe5bc06b64575a469e4440e4ee18c3c1fe5bc0f4476293469e4440e40522d5c1fe5bc0d9d0cdfe409e444020f35c3ac1fe5bc05c53c5f9409e4440e564e256c1fe5bc02573d135389e444091042b98c2fe5bc08aae0b3f389e444031fcf1a8c2fe5bc0517af024339e444008c89750c1fe5bc0577fdf1a339e4440731fca61c1fe5bc05aab2cc02d9e44409600a19ab7fe5bc05a4f08782d9e4440
  bbox:
  - -111.98064422607422
  - 41.235755920410156
  - -111.97993469238281
  - 41.23653030395508
publishable: false
footprint_problem: merged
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: 287c2f6d-46e4-4ff3-91de-d89a9242a0f6
  rejudge_agent: c002a6a4-c9bd-4980-b54e-10cf71e48603
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002434 — Cross, Charles W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1890-91 Queen Anne, 2-story brick, irregular plan, stone foundation, pyramid roof with three gable cross-wings (E/W/N) each ending in 3-part bay + decorative gable, fishscale shingles; main double door east half of north facade, porch wraps NE corner with conical roof over circular porch projection, fluted columns, balustrade; small 2nd-story screen porch over entrance; 1-story brick kitchen wing rear with multi-hip roof. Photo p.1: north/east front, porch, gables.

## Match decision

Point-in-footprint score 90 but trace 3833 m2/57x85 m is a merged block trace, not the house; house modelled as sub-volume at north frontage only, merged trace NOT filled; identity_held for merged trace/placement.
Anchor = footprint ring vertex-mean (-111.98029947, 41.2361459),
never the NRHP point [-111.98021039799994, 41.236160736000045]. Footprint 3862 m2,
Overture version 3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
height 6.239951133728027, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.2 m, total 11.2 m. Eave 7.2 (2 story), pyramid ridge 11.2 scaled from photo; merged trace height 6.24 ML not used for house.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round (UT-16 judge HELD)

NE wrap porch completed east return, balustrades, more/larger fluted columns, larger conical porch roof, screen-porch rail, gable bands/brackets, rear windows. Merged 3833 m2 trace itself could not be rematched in this round - identity/footprint held remains. Regression pass: duplicate/overlapping front-facade window rows removed where present, window regularity and silhouette checked in render against stage 3; FOOTPRINTS unchanged. Candidate rebuilt no-args and saved as `rounds/stage-5.gltf`.

## Judge reviews

# Judge review - 84002434 Cross, Charles W., House (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint is a 3833 m2 merged block trace, not the house; wrap porch columns/balustrade and bay detail weak
footprintProblem: merged
Fix instructions: Rematch to a house-only footprint or keep sub-volume flagged; strengthen NE wrap porch, conical porch roof, gable bays
Identity-held: merged trace, not proven; stays HELD.
Regression check: candidate = stage-3 (identical triangle count); stage1->2->3 added openings/features without removing massing. Window/bay regularity checked in az45/225 renders - no irregular overlapping openings beyond panelisation. Silhouette details checked against photo/Section 7 (see largest discrepancy).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Rendered rounds/stage-5.gltf
(candidate.gltf identical) at azimuths 0/45/135/225/315 plus stage-3 az45 for
regression, compared with cache-ut16 nomination photo and Section 7 text.
Painter artifacts distinguished from geometry: flat renderer ignores embedded
wall texture (cream walls), dark flat-roof planes dominate elevation projections,
and window quads show bowtie triangulation outlines; materials scored from
glTF palette (wall texture mean, roof/trim/accent factors). Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Identity-held stays HELD unless proven.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 3833 m2 merged block trace still includes non-house volume (side wing); identity not proven
footprintProblem: merged
Regression check: see justification (stage3 vs stage5 triangle counts and opening regularity checked).
Justification: Wrap porch with columns/balustrade and conical corner now present, pyramid/cross-gable massing and bay windows read at az0/135, but extra merged-trace volume remains and gable/fishscale detail is thin. Wall texture 0.48/0.29/0.23 dark brick plausible. Regression: porch added stage3->5 (1304->2200 tris), no massing removed; identity-held stays HELD.
