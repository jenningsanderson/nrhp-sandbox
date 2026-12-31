---
nrhp_ref: '91000028'
name: Vigil, Rufina, House
state: new-mexico
county: socorro
city: Socorro
address: 407 Park St.
gers_id: 3ceaae78-af8a-4114-a78c-24021da5ac4a
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.89420772
lat: 34.05426448
eave_height_m: 7.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000028
sculpt: sculpt.py
anchor:
  lon: -106.89420772
  lat: 34.05426448
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e0000006ceee87f39b95ac0af6c301eef0641405467ff4d39b95ac0aff6668aef064140d7451b9139b95ac0fc4bf7dfef06414036655d9239b95ac0a3a4d12ef00641405450f63b39b95ac08b620333f006414018ab724639b95ac0b4c1d375f20641400cfdb8a239b95ac03744cb70f2064140d75c24a339b95ac0a2b20694f2064140c5f1327939b95ac0d164b5aff20641408302a55739b95ac0b34b0ae2f2064140c5ac174339b95ac0362a2625f3064140482f0f3e39b95ac0f5c4ce6ff30641406ca9cd4939b95ac089e0c9b8f306414072dcce6339b95ac0fa8106f6f30641409b898e8939b95ac00cedf71ff4064140a1d398b539b95ac0ade4be30f40641403cdd79e239b95ac0b3e9ad26f40641405969520a3ab95ac0b3bb9b02f40641407dfa19283ab95ac0bf9767caf3064140bed29e373ab95ac054fb1983f30641402a13c8363ab95ac095607138f306414017a53ad33ab95ac0dd26dc2bf3064140942243d83ab95ac071cc0de1f3064140e00f3fff3db95ac042ec4ca1f3064140f87c83e53eb95ac0ba70d696f00641403f43eed83eb95ac00eb7e809f00641403f15dcb43eb95ac08577b988ef064140ecd1657b3eb95ac0af6c301eef06414057b66a323eb95ac0f1d187d3ee0641406ceee87f39b95ac0af6c301eef064140
  bbox:
  - -106.8944639
  - 34.0541634
  - -106.8941183
  - 34.0543271
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000028 — Vigil, Rufina, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo viewed. Large two-story red brick, round three-story conical-roof tower NE corner arrow weathervane Casa de Flecha, low-pitched basically hipped asphalt roof bracketed eaves, one-story main porch low hip Doric-ish posts, large 1/1 windows lug sills square arched hoods keystones, wall projections east/north, cutaway SE corner one-story bay, Queen Anne + Italianate.

## Match decision

REASSIGNED to candidate 1 named 'Rufina Vigil House' 471.1m2 dist22.3m south; point-in 'Keith House' rejected (adjacent 405 Park candidate). Flagged.
Chosen GERS `3ceaae78-af8a-4114-a78c-24021da5ac4a` v3, area 471.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89420772, 34.05426448), never the NRHP point (-106.89413900699998, 34.05454998100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.2×17.1 m frame (u at 2.1°, front N), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 7.0 m / total 9.0 m from nomination form and photo proportion.
Gaps/inference: Tower corner from text NE; weathervane not modelled. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Service wing demoted (4.2 to 3.5m, trim, lower hip) and main hip ridge lowered so the two-story block and round tower dominate the merged footprint.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

House mass concentrated in a two-story block at the east end with the west part as a lower service wing, so it no longer reads as one long hip slab stretched over the merged footprint; round three-story tower at full radius with conical roof, arrow weathervane and arched windows at three levels; main porch with low hip roof, Doric posts and rail; cutaway SE bay; large hooded-arch windows regular both floors. Remaining: footprint still too big/merged, service-wing division approximate.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
