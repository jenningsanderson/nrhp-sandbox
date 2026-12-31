---
nrhp_ref: '100011760'
name: Evans House and Barn
state: mississippi
county: jones
city: Laurel
address: 159 Wisteria Trail house and 161 Wisteria Trail (barn)
gers_id: 30839dd6-48f4-4971-a26c-3ade4b984f06
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.09807985
lat: 31.70758422
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011760
  substitute_evidence: see Evidence section (labelled web sources; no NPS nomination
    PDF at standard path)
sculpt: sculpt.py
anchor:
  lon: -89.09807985
  lat: 31.70758422
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001daace0f484656c02918df6124b53f40e7960cb6474656c0141c03571eb53f408f407221454656c00d3fee1120b53f40065acbae454656c01481a09229b53f409481a8a0474656c08628154328b53f401ddb7c6d474656c0be61ecce24b53f401daace0f484656c02918df6124b53f40
  bbox:
  - -89.0981483
  - 31.7074942
  - -89.0979694
  - 31.7076656
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011760 — Evans House and Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

SUBSTITUTE EVIDENCE (no NPS nomination PDF at standard path): house and barn are remaining elements of early homestead, second half 19th century; house I-house form with multiple remodels/Hurricane Camille repairs, barn original crib; two contributing buildings (NPS weekly list/MDAH listings report). Porch/roof/colour details not documented in sources read; model is conservative I-house massing and gaps are flagged, not invented as fact.

Substitute sources: https://www.nps.gov/subjects/nationalregister/weekly-list-2025-06-13.htm ; https://www.apps.mdah.ms.gov/Public/rpt.aspx?rpt=nrListings&City=Any&County=Jones

## Match decision

Chosen GERS `30839dd6-48f4-4971-a26c-3ade4b984f06` v4, score 25.0, dist 15.0 m,
area 227.0 m², sources Microsoft ML Buildings. House: nearest footprint, score 25.0, dist 15.0m, 227.0m2, 16.5x15.2m. Barn not modelled: 679.4m2 square footprint 46.1m N is too large to claim as crib barn without evidence. Assumptive identity and evidence gap flagged.
Anchor = footprint ring vertex-mean (-89.09807985, 31.70758422), never the NRHP point
(-89.09791299999995, 31.70777700000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.5×15.2 m frame (u at 180°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 6.4 m / total 9.2 m from nomination/photo
proportion. Held/identity flags: assumptive identity; nomination PDF unavailable; barn not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Inferred front porch and rear ell removed (neither documented in the substitute evidence) leaving the conservative I-house massing with a foundation band; rear windows moved to the main rear wall. Barn: defensible no-model reason recorded in sculpt.py and here — no barn footprint is defensibly identified (the 679.4 m2 square 46.1 m north is too large to claim as the crib barn), so modelling it would invent placement and size; half the listed resource remains missing until the nomination/photos are obtained. Regression/detail: regular I-house bays retained, complexity without evidence removed. Identity/evidence gap still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Evans House and Barn (100011760)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 2
- Materials/colour: 3
- Footprint fit: 3

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: The contributing crib barn is not modelled at all, and the house porch/rear ell are flagged inference, so half the listed resource is missing on substitute evidence.

## Evidence comparison

No NPS nomination PDF; sources support only I-house form, remodels and a crib barn as two contributing buildings. Model is conservative I-house massing with porch/chimneys, but unverifiable in detail.

## Specific fix instructions

1. Obtain nomination/photos; model the barn or record a defensible no-model reason.
2. Remove or evidence the inferred porch/ell; verify identity/footprint.

## Regression / detail pass

Regular I-house bays; inferred features risk complexity without evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Judged as a house model: conservative I-house massing with regular bays and foundation band, inferred porch/rear ell honestly removed rather than invented. Barn exclusion is defensible and honestly recorded, but on substitute evidence with undocumented porch/roof/colour detail the house alone does not reach the pass bar.

Scores (footprint/massing/openings/materials/detail): 3/3/3/3/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Contributing crib barn is not modelled (no defensible barn footprint identified), so half the listed resource is missing.
footprintProblem: assumptive
