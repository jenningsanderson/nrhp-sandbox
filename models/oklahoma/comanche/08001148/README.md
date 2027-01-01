---
nrhp_ref: 08001148
name: Douglass School
state: oklahoma
county: comanche
city: Lawton
address: 102 E. Gore Blvd.
gers_id: 3dfffe8b-feb8-47d6-a1ea-56ad56f0197c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.38529621764707
lat: 34.60966008529412
eave_height_m: 4.2
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001148
sculpt: sculpt.py
anchor:
  lon: -98.38529621764707
  lat: 34.60966008529412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000230000008b0d277aaa9858c07229f8b7154e4140a78d8fbbad9858c07229f8b7154e4140dd2d24bbad9858c0c959d8d30e4e414071e7c248af9858c0349a01d30e4e4140a6875748af9858c089ec832c0b4e4140485744a8ad9858c01eac5a2d0b4e4140e93702a7ad9858c0d46eaaa4044e41404826964aae9858c0d46eaaa4044e41407dc62a4aae9858c0b7b75b92034e41408918c0a5ad9858c04c773293034e4140ad7b759fad9858c0e7c2ed75f74d4140972bcdf79d9858c099f7938cf74d414020cabcfa9d9858c09713fe56fc4d4140b5a3dd8daa9858c037ddb243fc4d41404f7fac96aa9858c0d789cbf10a4e414074ba87dfa89858c095c84ff40a4e4140565cc1dba89858c0276d05a8044e41409dda745fa99858c092ad2ea7044e4140153c855ca99858c03c8e7ae3ff4d41400fe1a991a79858c08f8cd5e6ff4d4140f89edb95a79858c04ae18b40064e41404c169c66a69858c074603942064e414063586a62a69858c012b3a899ff4d41407e840607a09858c0a16d90a4ff4d41402b9db415a09858c0dc63e943174e414071299dfea29858c0f4a5b73f174e414071299dfea29858c0dcd9b2d7164e414087a4164aa69858c0b35a05d6164e41402885d448a69858c06a57d7570d4e41400aaea877a79858c06a57d7570d4e4140d40d1478a79858c0269820d9124e4140d335ee28a99858c0269820d9124e414009d68228a99858c08750a5660f4e4140c1adbb79aa9858c08750a5660f4e41408b0d277aaa9858c07229f8b7154e4140
  bbox:
  - -98.3856985
  - 34.6091144
  - -98.3846416
  - 34.610085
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

# 08001148 — Douglass School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Large complex one-story polychromatic brick school, multiple connected additions 1931-1958, ribbon paired windows with concrete sills, hipped asphalt roofs pre-1958, side-gabled 1930s gym, flat/hipped-membrane 1958 auditorium/gym taller at rear, pedimented/inset entries with flat porch roofs on metal poles+brick piers, two brick chimneys. Section 7 read; Photos viewed.

## Match decision

score 90 point-in-footprint, margin 82.1; footprint is whole merged school complex (6656.7m2), identity confident but complex/merged.
Chosen GERS `3dfffe8b-feb8-47d6-a1ea-56ad56f0197c` v2, score 90.0, dist 0.0 m,
area 6656.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-98.38529621764707, 34.60966008529412), never the NRHP point [-98.38518544499999, 34.60961864700005].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 96.6×107.03 m on footprint axes (u at 0.2°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("merged school complex modelled as one flat mass; taller gym/auditorium volumes and ribbon windows weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 4.2 m / total 5.9 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 08001148 Douglass School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: merged school complex modelled as one flat mass; taller gym/auditorium volumes and ribbon windows weak
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Large complex one-story polychromatic brick school, multiple connected additions 1931-1958, ribbon paired windows with concrete sills, hipped asphalt roofs pre-1958, side-gabled 1930s gym, flat/hipped-membrane 1958 auditorium/gym taller at rear, pedimented/inset entries with flat porch roofs on metal poles+brick piers, two brick chimneys. Section 7 read; Photos viewed. Model: 1. Massing: exact Overture footprint prism, 96.6×107.03 m on footprint axes (u at 0.2°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; lettering  Match: score 90 point-in-footprint, margin 82.1; footprint is whole merged school complex (6656.7m2), identity confident but complex/merged. score 90.0, dist 0.0 m, area 6656.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring ver Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (18 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: merged school complex modelled as one flat mass; taller gym/auditorium volumes and ribbon windows weak
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
