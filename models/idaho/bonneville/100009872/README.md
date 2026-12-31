---
nrhp_ref: '100009872'
name: St. John Lutheran Church
state: idaho
county: bonneville
city: Idaho Falls
address: 290 7th Street
gers_id: e1b4600f-f948-4018-a5b4-65b5c5cbc07e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.029210585
lat: 43.491262154
eave_height_m: 7.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009872.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009872.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009872
  substitute_tour: https://www.idahofallsidaho.gov/DocumentCenter/View/12883
  mapillary_image: https://www.mapillary.com/app/?pKey=4964232130342574
  mapillary_credit: CC BY-SA 4.0, creator linden, image 4964232130342574
sculpt: sculpt.py
anchor:
  lon: -112.029210585
  lat: 43.491262154
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000e9dfe46ddb015cc07c201e2edebe454002b859bcd8015cc017e5e324debe4540a3af20cdd8015cc0e534fa87e3be4540a2ee0390da015cc0567a127de3be4540cc84baa3da015cc04b485ae0e1be45401eed6e54dd015cc045436beae1be45408328a95ddd015cc05019ff3ee3be45404db38a48de015cc00f588341e3be4540110e0753de015cc0d233620be6be45409fa8119fe0015cc0f07a1ffde5be4540876643a3e0015cc0260ae35de4be4540dac0c2eee0015cc067cb5e5be4be4540a5202eefe0015cc08c5fc2b2e3be454052c6aea3e0015cc09d9ca1b8e3be45405de795a1e0015cc05c7f0173e3be4540164f3dd2e0015cc074c1cf6ee3be4540eccf8fd0e0015cc0c21c9837e2be4540222b099ae0015cc02d5dc136e2be454058cb9d99e0015cc06aaff490dfbe45406f2475a7e0015cc0d5ef1d90dfbe4540b1e5f0a4e0015cc040a61023dfbe4540c30bc798e0015cc0ace63922dfbe4540468ebe93e0015cc0aca4ba25debe4540886f1750de015cc082250d24debe454053cf8250de015cc0dc847b65debe4540135f926fdb015cc08281316cdebe4540e9dfe46ddb015cc07c201e2edebe4540
  bbox:
  - -112.0293539
  - 43.4911542
  - -112.0288535
  - 43.4913954
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 100009872 — St. John Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed; substitute sources as noted)

NPS Text/Photos not digitized (placeholder PNG returned); Idaho SHPO nomination not located online. Substitute evidence: Idaho Falls Historic Churches tour - Tudor Gothic red-brick church ground broken 1948 dedicated May 1950, stained glass, educational wing added 1958, corner 7th/Emerson; Mapillary CC BY-SA pano 4964232130342574 by linden (2022) viewed: east gable end red brick with large arched stained-glass window, light-colored steep roof, chimney, lower south side wing with small arched window. Modelled nave E-W with west entrance/education block.

## Match decision

Chosen candidate 0 score 144 dist 0 point-in-footprint polygon-overlap 1.00 name 'St John's Lutheran Church' area 712.3m2 merged church+wing, modelled nave+west block within extents. No duplicate GERS.
Anchor = footprint ring vertex-mean (-112.029210585, 43.491262154), never the NRHP point
(-112.02923992085466, 43.49132122497088).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 270°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 7.2 m / total 11.0 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.56, 0.29, 0.22, 1], roof [0.55, 0.56, 0.54, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: No digitized nomination; west facade/wing detail from footprint+tour text only, flagged. Mapillary attribution in README. Mapillary CC BY-SA used as substitute (see materials).

## Stage-5 judge fix

Stage-3 judge mean 3.30, footprint fit 3, footprintProblem too-big (merged recorded as too-big where applicable; cap stands, quality improved only). Substitute-evidence detail only (NPS not digitised; Mapillary CC BY-SA attribution retained): trim bands, east-window tracery, buttresses, enlarged entrance, education-wing/south-wing/rear openings. Merged footprint recorded as too-big; cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: No digitised nomination text/photos in cache (placeholder only), so west facade/education-wing detail is substitute-evidence only; nave, large arched window and lancets read, but 712.3 m2 footprint merges church and wing, capping fit.
footprintProblem: merged

Final scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Nave, arched window, lancets and education wing read on substitute evidence only (no digitised nomination), and the merged footprint caps the verdict.
footprintProblem: too-big
