---
nrhp_ref: 85003390
name: Adams, Joseph Frederick, House
state: utah
county: san_juan
city: Bluff
address: Off US 163
gers_id: ab4fe966-16ae-444e-8122-5da3822cdebb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.5500438
lat: 37.284370775
eave_height_m: 6.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003390.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003390.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003390
anchor:
  lon: -109.5500438
  lat: 37.284370775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000693288b432635bc0bb3ce7b864a44240693288b432635bc03cb36ecd67a44240a3fc492135635bc0a7f397cc67a44240a3fc492135635bc0bb3ce7b864a44240693288b432635bc0bb3ce7b864a44240
  bbox:
  - -109.5501178
  - 37.2843238
  - -109.5499698
  - 37.2844178
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003390 — Adams, Joseph Frederick, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Adams House, Bluff: two-story red sandstone Box Style, locally quarried coursed ashlar, low-pitch hip roof overhanging eaves, gables south/west with diamond-pattern shingle pediments and paired second-story windows, three-part bay with low hip roof on south half of facade, porch spanning remainder, deteriorated one-story frame south addition not modelled (Section 7; Photos pp.1-2 viewed).

## Match decision

Point-in-footprint ab4fe966 score 90, 136 m2, margin decisive. Anchor verified.
Anchor = footprint ring vertex-mean (-109.5500438, 37.284370775), never the NRHP
point [-109.55000110099996, 37.28435578400007]. Footprint 136.1 m2, dist 0.0 m,
score 90.0, sources ['Esri Community Maps'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.2 m, total 8.2 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

red coursed-ashlar texture; south/west gabled pediments with diamond disc + paired windows, three-part bay with low hip roof on south half, porch reduced to remainder of facade (open, columns), regular window bays.

## Judge reviews

# Judge — 85003390 (UT-7, san_juan)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/2.5/2.5/2.5/4.5 = 3.10
Verdict: HELD
footprintProblem: none

Largest discrepancy: South/west gables with diamond-shingle pediments and three-part south bay missing; porch/openings generic, red sandstone is stucco.

Fix instructions: Add gabled pediments with diamond shingles and paired windows, three-part bay with low hip roof, porch over remainder, red coursed-ashlar texture.

## Re-judge (stage 5)

Re-judge scores: 3.5/2.5/3/3.5/4.5 = 3.40
Verdict: HELD
Largest discrepancy: Side elevation nearly blank (two windows plus a floating triangular artifact); diamond-shingle pediments/gables barely read under dominant hip roof.
footprintProblem: none
Regression check: Windows on bay/porch regular but side sparse; floating triangle on side wall; hip roof correct but oversized in render; three-part bay/porch silhouette small.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Verified footprint and red ashlar palette/texture, bay and porch present, but openings <3 and pediment identity weak, so HELD.
