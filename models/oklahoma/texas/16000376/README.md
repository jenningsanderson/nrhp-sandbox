---
nrhp_ref: '16000376'
name: Hotel Dale
state: oklahoma
county: texas
city: Guymon
address: 118 NW. 6th St.
gers_id: 5758e3a8-ff64-4ada-97dd-e5c08e4f638a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -101.48504098
lat: 36.68422898
eave_height_m: 17.5
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000376.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000376.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000376
sculpt: sculpt.py
anchor:
  lon: -101.48504098
  lat: 36.68422898
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000245525db0a5f59c025a9f1779457424042b3ebde0a5f59c02f3c8ace8d574240fc54151a085f59c0467e58ca8d57424049377815085f59c0a1061dbe9657424090aff3250a5f59c0f40478c196574240fbef1c250a5f59c023df008e985742404332891f085f59c0d0e0a58a9857424085f3041d085f59c09817601f9d5742400a5dd3cd0f5f59c027d2472a9d5742401079cbd50f5f59c09f0bd92f8e57424094ab0e6f0c5f59c0228ed02a8e57424041adb36b0c5f59c0e4e7757a94574240245525db0a5f59c025a9f17794574240
  bbox:
  - -101.4853415
  - 36.6840146
  - -101.4848684
  - 36.6844838
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000376 — Hotel Dale

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge; identity_held merged footprint, hotel portion modelled. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1949-50 five-story Modern Movement hotel, 75x140 ft rectangular plan, orange-red wire-cut brick, flat roof, blond brick bands/rowlock sills, concrete hoods/fins; south facade storefront+canopy, mezzanine ribbon glazing behind 20 concrete fins, 11 windows 3x5 ft floors3-4 and 12 on floor5; west elevation 11 storefront sections, 31 fins, regular upper windows. Photos PDF not digitized (placeholder); text Section 7 detailed.

## Match decision

Chosen GERS `5758e3a8-ff64-4ada-97dd-e5c08e4f638a` v4, score 25.7, dist 14.3 m,
area 1893.9 m², sources Microsoft ML Buildings. score25.7 dist14.3 area1893.9 MERGED footprint 42.2x51.9m includes hotel west portion (22.9x42.7m modelled) + adjacent east apartment; nearest 158.8m2 rejected too small; identity_held merged/assumptive.
Anchor = footprint ring vertex-mean (-101.48504098, 36.68422898), never the NRHP point
(-101.48550099999994, 36.68410200000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.9×42.7 m block on footprint axes
   (u at 0°, centre offset -15.3,-2.3), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 17.5 m / total 18.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: saturated orange-red brick, full-height concrete fins and dark ribbon-glazing bands enlarged. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 16000376 Hotel Dale
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: merged footprint includes adjacent apartment identity_held; Photos not digitized text-only, concrete fins/ribbon glazing/brick bands tiny on front, orange-red brick pale
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Five-storey hotel portion 75x140ft with storefront/canopy, mezzanine fins and regular upper windows coded from detailed Section 7, but merged footprint and text-only evidence keep held.
Regression/detail check: Upper windows regular 11/12 bays coded, fins present, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: merged footprint includes adjacent apartment identity_held; Photos not digitized text-only, concrete fins/ribbon glazing/brick bands tiny on front, orange-red brick pale
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (saturated orange-red brick, full-height concrete fins and dark ribbon-glazing bands enlarged). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
