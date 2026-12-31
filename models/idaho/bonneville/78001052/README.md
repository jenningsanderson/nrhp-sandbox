---
nrhp_ref: '78001052'
name: First Presbyterian Church
state: idaho
county: bonneville
city: Idaho Falls
address: 325 Elm St.
gers_id: 18780454-52de-4e18-aae1-4ffe52577866
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.035731642
lat: 43.48945565
eave_height_m: 8.8
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001052
sculpt: sculpt.py
anchor:
  lon: -112.035731642
  lat: 43.48945565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000a224c91844025cc06b1382b0aebe45409afffc6346025cc09aed0a7db0be4540c32d1f4949025cc0f73c7fdaa8be454046578e3548025cc0f2f510e8a7be4540d556917648025cc06383e04ca7be45403f32c2804a025cc0b67b03dda8be45404bc6d6d84a025cc0c27174f0a7be454026eabb114c025cc0b67b03dda8be454056f5f23b4d025cc0c3bf63d3a5be4540324d220c4d025cc0585128b0a5be45406116da394d025cc0abc54c47a5be4540f1bc546c4c025cc0f9d85da0a4be45406ef5413b4c025cc0a6643909a5be454015addc0b4c025cc029b91ee0a4be454015f2f7414c025cc07cff3053a4be4540ce797c314a025cc02ad9fb9ea2be4540d46762154a025cc053b4cde8a2be4540c2fc70eb49025cc0008860c1a2be45402d99be324a025cc000a2050da2be4540c960206349025cc013f9895ea1be45403473373e49025cc0604e1ab4a1be45401189e71148025cc01f4b1fbaa0be454000975bb546025cc0350bb43ba4be4540e80f728346025cc0769e1d15a4be4540f0236d9942025cc02ac8cf46aebe4540c54263dc43025cc0290a4f43afbe4540a224c91844025cc06b1382b0aebe4540
  bbox:
  - -112.035964
  - 43.48928
  - -112.0353149
  - 43.489761
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001052 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Neoclassical Revival church 1918-20 resembling Palladian villa, low Roman dome, two-story Ionic portico with four monolithic Boise sandstone columns, wide entrance steps, Denver turkey-egg brick/Boise sandstone, slate roof, stained-glass windows except under portico, terraced lot, auditorium diagonal from entry, low modern north side addition 1958-59. Photos front from southeast and side/dome.

## Match decision

Chosen candidate 0 score 115 dist 0 point-in-footprint name 'First Presbyterian Church' area 1169.9m2 merged main+1958 addition/neighbouring strip; modelled Palladian main block at SE end plus low addition, historic block not overscaled to merged footprint. No duplicate GERS.
Anchor = footprint ring vertex-mean (-112.035731642, 43.489455650), never the NRHP point
(-112.03566740699995, 43.48937064100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 61°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 8.8 m / total 15.5 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.68, 0.55, 0.42, 1], roof [0.42, 0.44, 0.46, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Dome as cylinder drum+shallow cone; diagonal auditorium not modelled; addition extent capped within footprint. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 2.80, footprint fit 2.5, footprintProblem too-big (merged recorded as too-big where applicable; cap stands, quality improved only). Raised fuller Roman dome on trim drum, 1958 addition lowered/inset in distinct material so Palladian block dominates, duplicate thin portico columns removed leaving four Ionic columns with pediment gable, sandstone base, added stained-glass/arch openings. Merged footprint recorded as too-big; cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Low Roman dome reads as a flattened disc inset in a wide low roof and the 1958 addition is a huge blank slab dominating the Palladian main block; Ionic portico is present but stained-glass openings are sparse. 1169.9 m2 merged footprint caps fit.
footprintProblem: merged

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Raised Roman dome and Ionic portico now read and the addition gained openings, but it remains a long slab on a merged oversize footprint.
footprintProblem: too-big
