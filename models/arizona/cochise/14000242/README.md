---
nrhp_ref: '14000242'
name: U.S. Inspection Station--Douglas, Arizona
state: arizona
county: cochise
city: Douglas
address: Pan American Hwy. & 1st St.
gers_id: c5f8ae54-95fe-4ce8-9f53-f45a89f55f08
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.55960365
lat: 31.33449041
eave_height_m: 7.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000242
sculpt: sculpt.py
anchor:
  lon: -109.55960365
  lat: 31.33449041
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000031896995cf635bc00e993cafc2553f40d1692794cf635bc0c37872f2c7553f40beaa0e14d3635bc06a7528f9c7553f402f07301bd3635bc04bc8073d9b553f403a98a839d4635bc07547b53e9b553f40cf577f3ad4635bc065d4c62297553f40cf3ddaeed4635bc08f53742497553f40f8bc87f0d4635bc0c443183f8d553f40e1f6bafbd2635bc07045bd3b8d553f40ac5626fcd2635bc0361fd7868a553f4098ed540acb635bc0bfa6bd778a553f4099d9e731ca635bc0a131ee618a553f406f5a3a30ca635bc0deb4746094553f400f4f6507cb635bc0deb4746094553f4060aba9d1d0635bc0012f336c94553f4024ef1ccad0635bc0619797b2c2553f4031896995cf635bc00e993cafc2553f40
  bbox:
  - -109.5598718
  - 31.3341428
  - -109.5592156
  - 31.3350826
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000242 — U.S. Inspection Station--Douglas, Arizona

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1933 Spanish Colonial Revival inspection station: 2-story main section (55x34.5ft) with 1-story annexes north (43x65ft) and south (22x43ft), stucco over brick, ceramic tile roofs, arched/deeply recessed entries, west porch and inspection canopy, garage north (separate). Text Section 7 read; Photos PDF not digitized.

## Match decision

Chosen GERS `c5f8ae54-95fe-4ce8-9f53-f45a89f55f08` v3, score 33.6, dist 6.4 m,
area 2302.4 m², name None, sources ['OpenStreetMap']. Score 33.6 dist 6.4m but footprint 2302.4m2 is merged port complex (canopy/dock/head house); modelled main+annex N-S strip (west portion of footprint) only, merged/complex + identity_held.
Anchor = footprint ring vertex-mean (-109.55960365, 31.33449041), never the NRHP point
(-109.55982680999995, 31.334545541000068).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 14.0×62.0 m on footprint axes
   (u at 0.0°, offset (-8.0,18.0) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): lengths set to documented main 55ft + north annex 65ft + south annex 43ft (163ft total); annexes flat-roofed with decorative tile shed parapets on west elevations, four arched bays + recessed centre entry + shield per annex. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 7.4 m / total 9.2 m from nomination form and photo proportion.
Wall [0.9, 0.84, 0.74, 1], roof [0.65, 0.35, 0.24, 1], accent [0.4, 0.3, 0.22, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 14000242 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: annexes get full hip tile roofs and the strip runs c.62.8m, whereas nomination says annexes are flat-roofed with tile shed parapets and main+annex lengths total c.163 ft
footprintProblem: merged

## Critique
2-storey centre with 1-storey north/south annexes, stucco/tile palette, west porch/canopy attempt match text (photos not digitized). But arched annex bays, shields, deeply recessed entries and flat annex roofs are missing/wrong, openings are sparse, and merged port-complex footprint (2302m2) drives oversize.

## Regression/detail check
No invented signage/statue; detail failure is roof silhouette—hipped annexes instead of flat roofs with decorative tile parapets.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: annex roofs still read as red hip/shed tile roofs rather than flat roofs with tile shed parapets, and arched annex bays/shields are token
footprintProblem: merged

### Critique
Lengths now total documented 163ft (55+65+43) with 2-storey centre, 1-storey annexes, stucco/tile palette, recessed entry and arched bays attempted (text-only, photos not digitized). Openings remain sparse, shields/deeply recessed entries are not legible, and the merged port-complex footprint identity is held.

### Regression/detail check
Length/roof changes are documented; no regression, openings regular but sparse, no signage/statue issue, parapet silhouette still wrong in render.
