---
nrhp_ref: '86001348'
name: Louisburg School
state: minnesota
county: lac_qui_parle
city: Louisburg
address: First St. at Third Ave.
gers_id: a8b2cd54-766b-432c-bd5b-4ee2d39fd613
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.1713269
lat: 45.1683698
eave_height_m: 7.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001348
sculpt: sculpt.py
anchor:
  lon: -96.1713269
  lat: 45.1683698
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000077e2cd75f50a58c0101da78d8f954640da28a1aaf80a58c0222c746f8f954640f2536694f80a58c04285d9ba8a9546408e0d935ff50a58c030760cd98a95464077e2cd75f50a58c0101da78d8f954640
  bbox:
  - -96.1714274
  - 45.1682962
  - -96.1712264
  - 45.1684434
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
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

# 86001348 — Louisburg School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1911 two-story Victorian public school, soft brown brick, concrete trim, symmetrical main facade, rectangular woodframe bell tower at southeast corner with fishscale shingles, hipped roof, flagpole, rounded-arch belfry openings with balustrades, double-leaf entrance under fanlight in rounded arch with Public School panel, tall narrow segmental-arched 1/1 sash on main and six-bay sidewalls, dentilled cornice. Front south.

## Match decision

Chosen GERS `a8b2cd54-766b-432c-bd5b-4ee2d39fd613` v4, score 23.1, dist 16.9 m,
area 245.9 m², sources Microsoft ML Buildings. score 23.1 dist 16.9m nearest by far (next 152.8m), 15.8x16.3m square school; assumptive nearest<=25m at First/Third, identity_held.
Anchor = footprint ring vertex-mean (-96.17132690, 45.16836980), never the NRHP point
(-96.17132149199995, 45.168593385000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.8×16.3 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 7.4 m / total 9.6 m from nomination form and
photo proportion. Gaps/inference: Roof form from photo (hipped); lettering not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — lac_qui_parle 86001348

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/4/3/3/3 = 3.30
Verdict: HELD
Largest discrepancy: assumptive identity (score 23.1, 16.9m) plus corner tower lacks fishscale shingles, balustraded belfry and flagpole base detail
footprintProblem: unsure-match

Critique: Two-story square school, hip roof, southeast tower with pyramidal cap, arched entrance and tall segmental windows incl. six-bay sides match evidence. Soft brown brick rendered tan. Detail: regular arched rhythm, Public School panel blank, tower cap present.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
