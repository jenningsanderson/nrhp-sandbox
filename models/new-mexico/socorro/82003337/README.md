---
nrhp_ref: '82003337'
name: Salome Store
state: new-mexico
county: socorro
city: Magdalena
address: 1st St.
gers_id: a7487b09-9a0f-4f49-ad0a-d68b43016720
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.24530645
lat: 34.1160241
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003337
sculpt: sculpt.py
anchor:
  lon: -107.24530645
  lat: 34.1160241
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c9ca2f83b1cf5ac0b958ac3cdc0e4140dfcfdf3ab5cf5ac0c626439fd90e4140f15476b0b4cf5ac086b3b684d70e4140db4fc6f8b0cf5ac079e51f22da0e4140c9ca2f83b1cf5ac0b958ac3cdc0e4140
  bbox:
  - -107.2454364
  - 34.1159521
  - -107.2451765
  - 34.1160961
publishable: false
footprint_problem: merged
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

# 82003337 — Salome Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 sheet Bldgs 32+65 read; Photos PDF first photo is warehouse, store described: south side First between Elm/Oak, one-story adobe gable roof, front red brick Dutch gable parapet masking gable, Mission Revival, standard commercial front centre inset door flanking display windows transoms, pressed-metal ceilings, additions west brick flat-roof + concrete block, rear concrete-block gable addition.

## Match decision

REASSIGNED to candidate 3 'Darrell's Valero Services' 175.7m2 south side of First dist28.9m (store+additions merged along street); top e3b142c2 footprint is half of MacDonald Mercantile east, name misplaced, rejected. Provisional, flagged.
Chosen GERS `a7487b09-9a0f-4f49-ad0a-d68b43016720` v1, area 175.7 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-107.24530645, 34.11602410), never the NRHP point (-107.24572061999999, 34.11606984000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.7×7.7 m frame (u at -157.1°, front N), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 4.2 m / total 6.4 m from nomination form and photo proportion.
Gaps/inference: Footprint long along street vs boundary 10x30m; additions merged. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Dutch-gable false front raised in taller stepped tiers (top 6.7 to 7.9m) with copings and sign panel lifted to match, masking the lowered roof ridge; stucco additions kept demoted.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Dutch-gable brick parapet rebuilt as a stepped/curved profile in wall brick with trim coping masking the gable (no floating red bands); standard commercial front with centre inset door, four large display windows with transoms and a sign panel with letter ticks in the gable; wall material changed to the documented red-brick front with brick texture/baseColorFactor, stucco additions as rear panels. Remaining: merged store+additions footprint provisional, additions simplified.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
