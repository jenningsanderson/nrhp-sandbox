---
nrhp_ref: '78002230'
name: Meers Mining Camp
state: oklahoma
county: comanche
city: Lawton
address: 20 mi. (32 km) NW of Lawton
gers_id: f6fdbd2a-ba98-4e65-b9b0-384b339dd22e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.57943296785713
lat: 34.78259404285714
eave_height_m: 4.0
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002230
sculpt: sculpt.py
anchor:
  lon: -98.57943296785713
  lat: 34.78259404285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d0000008a0fa26b15a558c09e6d24bf34644140b39f200c17a558c0273dc21f34644140d1b8cbd916a558c0a5ee14bc326441407756c15e17a558c057c7968a326441407d44a74217a558c0e76d11bd31644140faefc16b17a558c004b5ceae3164414059b3df2417a558c059d306712f644140b9a40f0217a558c01213d4f02d6441402fcf392e19a558c00c569c6a2d644140e795a1e018a558c09188df032a644140dd0dfd6e15a558c0a9de1ad82a644140ba652c3f15a558c0686b8ebd28644140a89b7a9315a558c00fde0d58286441400745f30016a558c057a4784b286441402a919fe815a558c0f8bb1c1b266441400d9535a014a558c0b728b3412664414025d7039c14a558c09f5caed925644140e48b513214a558c0c3d66ce52564414096a9ee3614a558c058207a52266441405b35199f13a558c0f2b0f5b127644140554733bb13a558c0d954826a2864414073edb02e13a558c0ebd3e06c296441406d8c9df012a558c0bb2132512964414008967e1d13a558c0b4160be82a644140b5dc3e5013a558c0202922c32a644140021bc69313a558c05f20add62e644140ead55b5e14a558c0be50c0763064414055a0bbc914a558c041a5a54d306441408a0fa26b15a558c09e6d24bf34644140
  bbox:
  - -98.5796619
  - 34.7824051
  - -98.579281
  - 34.7828597
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002230 — Meers Mining Camp

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Meers Store: single frame false-fronted south section c.1902-03 former drugstore with later north additions, weathered wood siding, storefront door/windows, multiple painted signs (Meers/Royal Crown/Coca-Cola; lettering not modelled), stone steps, cafe/post office/gas station use. Section 7 read; Photos viewed.

## Match decision

score 90 point-in-footprint, named 'Meers', 846.5m2 merged store+additions footprint; identity confident, complex flag.
Chosen GERS `f6fdbd2a-ba98-4e65-b9b0-384b339dd22e` v2, score 90.0, dist 0.0 m,
area 846.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-98.57943296785713, 34.78259404285714), never the NRHP point [-98.57955004299998, 34.782635811000034].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 32.47×50.56 m on footprint axes (u at 8.3°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("merged store+additions footprint as flat slab; false-front south section and storefront/signage weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 4.0 m / total 5.4 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 78002230 Meers Mining Camp
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: merged store+additions footprint as flat slab; false-front south section and storefront/signage weak
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Meers Store: single frame false-fronted south section c.1902-03 former drugstore with later north additions, weathered wood siding, storefront door/windows, multiple painted signs (Meers/Royal Crown/Coca-Cola; lettering not modelled), stone steps, cafe/post office/gas station use. Section 7 read; Photos viewed. Model: 1. Massing: exact Overture footprint prism, 32.47×50.56 m on footprint axes (u at 8.3°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; lettering  Match: score 90 point-in-footprint, named 'Meers', 846.5m2 merged store+additions footprint; identity confident, complex flag. score 90.0, dist 0.0 m, area 846.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-98.5 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: merged store+additions footprint as flat slab; false-front south section and storefront/signage weak
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
