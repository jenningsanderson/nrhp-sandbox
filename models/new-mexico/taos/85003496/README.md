---
nrhp_ref: '85003496'
name: Ojo Caliente Mineral Springs
state: new-mexico
county: taos
city: Ojo Caliente
address: NM 414
gers_id: 9fd74c87-2404-4b0a-a527-716e42778edc
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.05256222
lat: 36.30487684
eave_height_m: 3.8
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003496.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003496.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003496
sculpt: sculpt.py
anchor:
  lon: -106.05256222
  lat: 36.30487684
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002ff603c35e835ac0909b864d092742405ebc1fb75f835ac0e49f19c407274240a4c16d6d61835ac089624dc00a2742407ac95a9e62835ac090e33dbd08274240aca4ba255e835ac0acb3b519022742404af1f10959835ac0a6dcd8470227424026a5452259835ac0ecde8ac404274240908312665a835ac09eb70c930427424007ce19515a835ac0e5492def05274240eff8403c5c835ac0b6977ed3052742402ff603c35e835ac0909b864d09274240
  bbox:
  - -106.0528942
  - 36.3047516
  - -106.0523095
  - 36.3050156
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003496 — Ojo Caliente Mineral Springs

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Ojo Caliente Mineral Springs: complex incl. c.1860 one-story stone recreation building (stucco east, exposed stone west, shed tin portal full east length, pitched asphalt roof, hipped cupola, 12 east openings) and 1917 Spanish Mission Revival adobe hotel, U-shaped open south, rough cement stucco, raised shaped parapets with molded caps, stepped parapets, recessed central veranda on square columns with shallow arches, three windows each end wing + five central. Photos viewed: historic c.1900 complex, courtyard/bathhouse views.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `9fd74c87-2404-4b0a-a527-716e42778edc` v1, score 57.1, dist 3.8 m,
area 692.0 m², name Ojo Caliente Mineral Springs Resort & Spa, evidence ['dist 3.8m', "name-sim 0.84 'Ojo Caliente Mineral Springs Resort & Spa'"].
Top candidate score57.1 dist3.8m name 'Ojo Caliente Mineral Springs Resort & Spa' area692m2 - name convergence; footprint is resort complex, hotel/recreation/bathhouse not separable. Modelled as Mission Revival hotel massing with veranda/parapets.
Anchor = footprint ring vertex-mean (-106.05256222, 36.30487684), never the NRHP point
(-106.05227774899998, 36.304839634000075).
Footprint problem: resort complex merged; recreation building not distinct.

## Model / stages / palette / heights

1. Massing: footprint-rooted 56.80×21.08 m plan on footprint axes
   (u at 157.1°, front at +v), flat roof, eave 3.8 m / total 5.6 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.8 m / total 5.6 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

U-shaped hotel (west/central wings) around courtyard with recessed arched veranda on columns and stepped parapets; stone recreation building as distinct lower volume with shed portal, row of openings and cupola. Remaining: east wing assignment inferred; 12 recreation openings represented by south row.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Merged shell demoted to a low outline wall; hotel U (west/central/east wings) legible around a light courtyard with recessed arched veranda on thicker columns, enlarged arches/windows proud on wing faces and stepped shaped parapets; stone recreation building distinct as a lower dark volume with pitched roof, shed portal, twelve openings (six per long face) and cupola; stucco with explicit baseColorFactor. Hotel/recreation split inside the merged resort footprint is inferred placement, not documented fact. Remaining: merged footprint.
