---
nrhp_ref: '93000624'
name: Eagar School
state: arizona
county: apache
city: Eagar
address: 174 S. Main St.
gers_id: be506d68-8057-4e4c-bbf8-76f5aa9ba598
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.29227108
lat: 34.10787373
eave_height_m: 4.3
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000624
sculpt: sculpt.py
anchor:
  lon: -109.29227108
  lat: 34.10787373
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000008088c388b3525bc0b8a51f1ed30d4140701816edbb525bc0d5480158d30d41408255f5f2bb525bc048aef60bd10d414064af777fbc525bc0306c2810d10d414017cd1484bc525bc025de4b2bcf0d4140357392f7bb525bc0d2dff027cf0d4140a6cfb3febb525bc044bbaf6fcc0d41406f06c94cb3525bc0fd982034cc0d41402d454d4fb3525bc06ecacb50cb0d4140b00ffcb9b2525bc0860c9a4ccb0d4140c24cdbbfb2525bc0933655f7c80d414064d7ace9b0525bc0dbfcbfeac80d4140e759a4e4b0525bc0c23ef0e7ca0d41406be2d352af525bc0c843dfddca0d41408e45894caf525bc05b3ffd67cd0d41405eec623fb0525bc0023cb36ecd0d4140db526232b0525bc0dc679599d20d414047681547af525bc0356bdf92d20d41406bcbca40af525bc0e0a8cb18d50d4140030bbb83b3525bc03ada2736d50d41408088c388b3525bc0b8a51f1ed30d4140
  bbox:
  - -109.2927561
  - 34.107694
  - -109.2919466
  - 34.1080692
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000624 — Eagar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD at stage-3; stage-5 fix applied, awaiting independent re-judge.

## Evidence

1930 six-room one-story Prairie/neoclassical school, roughly C-shaped plan, symmetric facade to Main Street (east) with two short end wings projecting toward street, stuccoed brick, vertically proportioned windows in strips of two to four with common sills, pedimented parapets on pilasters framing entries, broad stairs with cheek blocks, recessed windowless panels on wing ends, low-pitched hip roof wide overhangs, exposed rafter tails, diamond asbestos shingles/mission-tile ridges, massive low chimney at south wing, 1951 rear (west) addition in same footprint. Photo viewed.

## Match decision

Chosen GERS `be506d68-8057-4e4c-bbf8-76f5aa9ba598` v2, score 19.8, dist 20.2 m,
area 1917.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 19.8, dist 20.2 m, area 1917.3 m2, name 'Eagar Town Hall, Eagar Police Department, Eagar Elementary School' at 174 S. Main St.; footprint merges historic east block + 1951 west addition, historic C-plan modelled at east end where wing projections match outline. Identity high by name/address, footprint merged/complex.
Anchor = footprint ring vertex-mean (-109.29227108, 34.10787373), never the NRHP point
(-109.29228538999996, 34.10823953200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.8×26.0 m block on footprint axes (u at 0°,
   centre offset 15.2,0 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

5. Stage-5 fix (judge HELD 2.80): single wide windows replaced with vertically proportioned strips of three with common sill line; wing-end windows replaced with recessed windowless panels; exposed rafter tails added under eaves; roof darkened. Merged footprint (historic block + 1951 rear addition) placement at east end remains approximate. Awaiting re-judge.

Heights eave 4.3 m / total 6.3 m from nomination form, documented
dimensions and photo proportion. Wall [0.86, 0.8, 0.7, 1], roof [0.52, 0.48, 0.44, 1], accent [0.42, 0.3, 0.24, 1],
texture stucco. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 93000624 Eagar School

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged footprint including the 1951 rear addition: historic C-plan block placement at the east end is approximate, and window strips are single wide windows
footprintProblem: merged

One-story stucco school with low hip roof, two short wings projecting toward Main Street, symmetric facade, broad entry stairs, pedimented parapet and low south chimney follow Section 7/photo in outline. Vertically proportioned windows grouped in strips of two to four, recessed windowless wing-end panels (modelled as windows), exposed rafter tails and diamond shingles are not captured. Footprint fit fails the bar.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.

## Re-judge — stage-5 (independent)

Independent re-judge (did not sculpt/fix this model). Compared stage-5/candidate render vs stage-3 render, README stage-5 note, and cache-az1-0 nomination text/photos. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged footprint (historic block + 1951 rear addition) placement at east end approximate, and C-plan wing projection/pedimented entries read weakly under the large hip roof
footprintProblem: merged

Stage-5 replaces single wide windows with vertically proportioned strips of three with common sill, wing-end windows with recessed windowless panels, and adds exposed rafter tails under wide eaves; roof darkened. Regression/detail: strip rhythm regular/evidenced, panels correct, no unsupported ornament; stairs/cheek blocks, pedimented parapets and massive low chimney remain simplified.
