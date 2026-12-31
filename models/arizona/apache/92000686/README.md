---
nrhp_ref: '92000686'
name: Butterfly Lodge
state: arizona
county: apache
city: Greer
address: Forest Rd. 245 E of AZ 373, Apache NF
gers_id: a9175eb2-4985-4d6c-840f-811d20ae8c9c
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive: near-tied rival, chosen score/plan ratio'
lon: -109.449745
lat: 34.01878625
eave_height_m: 3.1
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000686.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000686.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000686
sculpt: sculpt.py
anchor:
  lon: -109.449745
  lat: 34.01878625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000069554b3aca5c5bc0a164726a67024140e1d39cbcc85c5bc0c6a2e9ec64024140a6ef3504c75c5bc095b6b8c6670241402e71e481c85c5bc0a0fcdd3b6a02414069554b3aca5c5bc0a164726a67024140
  bbox:
  - -109.449843
  - 34.018705
  - -109.449647
  - 34.018867
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity assumptive: near-tied rival, chosen score/plan
    ratio'
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000686 — Butterfly Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD at stage-3; stage-5 fix applied, awaiting independent re-judge.

## Evidence

Butterfly Lodge log cabin, exterior 40 ft 10 in x 32 ft 6 in, shorter front side facing southwest, original 18x24 ft log cabin with inside chimney at east end, bark-on hewn logs, plank/slab shed additions, simple gable roof (tar paper historically, later light covering in photo), front porch with railing, strip of front windows, decorative door trim, deer skull at gable apex historically (not modelled). Photo viewed.

## Match decision

Chosen GERS `a9175eb2-4985-4d6c-840f-811d20ae8c9c` v4, score 32.5, dist 7.5 m,
area 161.1 m², sources Microsoft ML Buildings. score 32.5, dist 7.5 m, area 161.1 m2 (13.7x11.9 m incl. porch/overhang), margin 0.5 over 113.9 m2 rival at 8.0 m; chosen on nearest/top score and plan ratio closer to documented 12.45x9.9 m. Identity_held: near-tied rival footprint NE.
Anchor = footprint ring vertex-mean (-109.449745, 34.01878625), never the NRHP point
(-109.44974963399994, 34.01893397500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.45×9.9 m block on footprint axes (u at 44.8°,
   centre offset 0,0 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

5. Stage-5 fix (judge HELD 3.00): front elevation now documented row of four horizontal windows with door near the south corner (was three windows + door); shed addition front given its two documented casements (was blank); roof darkened to tar/green asphalt, log walls darkened. Identity still held (near-tied rival footprint). Awaiting re-judge.

Heights eave 3.1 m / total 5.1 m from nomination form, documented
dimensions and photo proportion. Wall [0.42, 0.32, 0.24, 1], roof [0.5, 0.47, 0.44, 1], accent [0.3, 0.22, 0.16, 1],
texture clapboard. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 92000686 Butterfly Lodge

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/2/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Front elevation has three windows plus door instead of the documented row of four horizontal windows with door near the south corner; shed addition presents a blank wall
footprintProblem: none

Log-cabin gable massing at documented 40'10"x32'6", front porch with railing/columns, inside chimney at the east end and plank/slab shed addition are present. Dark log walls are right in colour but clapboard texture does not read as bark-on logs; roof should be darker tar/green asphalt. Deer skull at gable apex correctly omitted as historic. Near-tied rival footprint keeps identity held.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.

## Re-judge — stage-5 (independent)

Independent re-judge (did not sculpt/fix this model). Compared stage-5/candidate render vs stage-3 render, README stage-5 note, and cache-az1-0 nomination text/photos. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Roof is dark green and walls clapboard-textured rather than bark-on hewn logs with asphalt/tar (light in photo); front porch and deer-skull gable detail missing, footprint rival near-tied
footprintProblem: none

Stage-5 fixes documented front elevation: row of four horizontal windows with door near south corner, and shed addition gains two casements instead of blank wall; gable massing/chimney retained. Regression/detail: window row now regular as documented, no added ornament; materials/porch simplification and identity_held near-tied rival keep it below pass bar.
