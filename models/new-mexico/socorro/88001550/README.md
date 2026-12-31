---
nrhp_ref: '88001550'
name: Brown Hall
state: new-mexico
county: socorro
city: Socorro
address: New Mexico Institute of Mining and Technology
gers_id: b2b2281c-73be-4dfd-be7c-99d1a3f7dd34
overture_version: 2
status: finished
held_reason: null
lon: -106.90423581
lat: 34.06637301
eave_height_m: 7.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001550.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001550.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001550
sculpt: sculpt.py
anchor:
  lon: -106.90423581
  lat: 34.06637301
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000d520cceddeb95ac00f56ad96850841400ae93a9ee0b95ac0e5d6ff9485084140e0698d9ce0b95ac03b43273a81084140e0698d9ce0b95ac023a534f680084140ce0f6d11e2b95ac08ee55df580084140a490bf0fe2b95ac05bb0f95d7d084140284701a2e0b95ac0842fa75f7d0841405de795a1e0b95ac014a80f6e7c084140fec753a0e0b95ac0d48272367808414005a568e5deb95ac0fe01203878084140d6e1e82addb95ac02881cd397808414036012b2cddb95ac0afb48cd47b0841402fb484c6ddb95ac01af5b5d37b084140c4735bc7ddb95ac0d1e05bfd7d0841408fd3c6c7ddb95ac01f36ec527e0841408fd3c6c7ddb95ac03c35f2d47e084140c4735bc7ddb95ac0c57421567f0841408fd3c6c7ddb95ac0d70d25a47f08414023939dc8ddb95ac0f939f4cc810841402af74c40ddb95ac08ef9cacd8108414089168f41ddb95ac039d55a9885084140d520cceddeb95ac00f56ad9685084140
  bbox:
  - -106.9044231
  - 34.0661686
  - -106.904124
  - 34.066577
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001550 — Brown Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo eastern facade viewed. 1929 George Williamson, two-story symmetrical pitched mission tile roofs bracketed overhangs, masonry/stucco California Mission + Spanish Colonial Baroque, I-shaped curvilinear gables ends of cross sections, small circular window centre each gable, second-floor windows under gables decorative recessed arches, central entrance twisted columns dentil entablature arch, 6/6 windows.

## Match decision

REASSIGNED to candidate 1 named 'Brown Hall' exact 901.1m2 I-shaped dist76m; point-in 'Wells Hall' rejected (different hall). Boundary 100x200ft. Flagged.
Chosen GERS `b2b2281c-73be-4dfd-be7c-99d1a3f7dd34` v2, area 901.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.90423581, 34.06637301), never the NRHP point (-106.90518307099995, 34.066372218000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 45.1×27.5 m frame (u at -89.9°, front E), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 7.4 m / total 9.4 m from nomination form and photo proportion.
Gaps/inference: Curvilinear gables as mission gablet + disc. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: West curvilinear gable built to mirror the east (stepped tiers, round top, circular window), bracketed overhang rows added on both cross-section ends, windows widened.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Curvilinear gable built on the east cross-section facade (stepped profile with rounded crest and circular window), recessed-arch second-floor windows beneath it, central entrance porch with twisted-column markers, dentil entablature and arched door, bracketed eaves, and regular 6/6 windows on the actual I-plan wall planes (none floating). Remaining: west curvilinear gable simplified, twisted columns as banded columns.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
