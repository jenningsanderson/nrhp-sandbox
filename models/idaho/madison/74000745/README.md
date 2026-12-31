---
nrhp_ref: '74000745'
name: Rexburg Stake Tabernacle
state: idaho
county: madison
city: Rexburg
address: 25 N. Center St.
gers_id: ac81f0b9-5b5c-47ff-b638-7c49369fd86b
overture_version: 2
status: held
lon: -111.784313856
lat: 43.827415681
eave_height_m: 7.8
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000745
sculpt: sculpt.py
anchor:
  lon: -111.784313856
  lat: 43.827415681
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000322a5f8635f25bc0888961e2eae945402545bf1138f25bc0c94adddfeae945403166a60f38f25bc09d0c33d9e4e945407ca64d8b30f25bc0af4912dfe4e945407ca64d8b30f25bc0918c8b59e5e945408352b4722ff25bc0254c625ae5e945404db21f732ff25bc0e95b8bbbe6e945403afcda9f30f25bc0549cb4bae6e94540055c46a030f25bc07d9f60b5e8e9454053e5208d2ff25bc0125f37b6e8e945401d458c8d2ff25bc0418177f2e9e94540523ea99b30f25bc0418177f2e9e945401d9e149c30f25bc0d554bbcbeae9454087318e3633f25bc0acd50dcaeae945401bf1643733f25bc05156c2c9ece94540c7e9358735f25bc028d714c8ece94540322a5f8635f25bc0888961e2eae94540
  bbox:
  - -111.7846722
  - 43.8272964
  - -111.784146
  - 43.8275387
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000745 — Rexburg Stake Tabernacle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Italianate stone tabernacle, two square towers flanking three-arched entrance, each tower three tall narrow round-arched windows per face, flat-pitched tower roofs wide eaves finials, baroque entry silhouette, round arches/windows over entry, local stone. Photo front three-quarter.

## Match decision

Chosen top candidate ac81f0b9 named 'Tabernacle / Civic Center' (859.3 m2, point-in-footprint, 0.0 m) at 25 N Center St - identity verified by name. Outline is tabernacle + civic-center addition; historic stone tabernacle modelled in the east/front portion (26.8 m front, twin towers flanking three-arched entry kept), addition envelope west left empty. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `ac81f0b9-5b5c-47ff-b638-7c49369fd86b` v2, score 90.0, dist 0.0 m, area 859.3 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-111.784313856, 43.827415681), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.8x22.0 m block on footprint axes (u at -90°, front at +v, centre offset OU=-0.2 OV=2.5 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 7.8 m / total 12.6 m from nomination form and
photo proportion. Palette wall [0.62, 0.58, 0.52, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture ashlar. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: compact tabernacle massing in the merged civic-centre envelope; twin square towers moved in to flank the three-arched entrance closely (three tall narrow round-arched windows per tower face, wide eaves, flat-pitched roofs, finials); round windows over entry, baroque entry silhouette as stepped half-disc gable (exploded drum removed), regular tall side arches. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Towers raised/narrowed over lower main gable roof (no hip slab); entry arches and round windows enlarged; stepped baroque gable with disc; regular dark side arches. Merged-envelope cap stands. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 74000745 Rexburg Stake Tabernacle (madison, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 1/2/1/3/2 = 1.8
Verdict: HELD
Largest discrepancy: Twin towers sit at diagonal opposite corners instead of flanking the three-arched entrance, with an exploded curved wall and chaotic roof planes
footprintProblem: wrong-shape

Photo: stone tabernacle, two square towers flanking three round arches, three tall narrow round-arched windows per tower face, round windows over entry, baroque gable silhouette, flat-pitched tower roofs with finials. Narrow 29.1x11.4 m assumptive footprint cannot hold the photo plan as modelled. Fix: rematch/replan footprint, place towers either side of entry, restore round windows and entry arches.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 2/2/3/3/3 = 2.6
Verdict: HELD
Largest discrepancy: Towers now flank entry but are squat under a huge hip-roof slab; three arches and round windows miniaturised, sides sparse/blank
footprintProblem: merged (name-verified tabernacle+civic-centre envelope, historic portion modelled)

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Twin towers flank three arches with round windows, but towers squat with flat caps under huge hip slab and sides sparse in merged tabernacle+civic envelope
footprintProblem: merged
