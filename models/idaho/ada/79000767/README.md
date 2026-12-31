---
nrhp_ref: '79000767'
name: Union Block and Montandon Buildings
state: idaho
county: ada
city: Boise
address: 8th and Idaho Sts.
gers_id: 63236fec-45ab-4b25-9e47-515b4915acdb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.20196048
lat: 43.61632088
eave_height_m: 9.2
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000767.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000767.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000767
sculpt: sculpt.py
anchor:
  lon: -116.20196048
  lat: 43.61632088
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000005ce49eaeee0c5dc0c3876de6ebce4540b97e0bfcf20c5dc0aac024f0e2ce45402e97e887ec0c5dc0c5beae70dcce4540be439b2dea0c5dc05dcdf055e1ce4540069d103ae80c5dc049c62066e5ce45405ce49eaeee0c5dc0c3876de6ebce4540
  bbox:
  - -116.2023306
  - 43.6161023
  - -116.201674
  - 43.6165741
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000767 — Union Block and Montandon Buildings

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

The two buildings separated by a shadow slot at their junction and differentiated: Union Block (8.2 m) with arcaded second storey, clerestory lights, stepped parapet in wall material and pilasters; Montandon (9.2 m) higher with smooth-stone cornice, dentils and triple sash widened in all bays (three sash on Eighth St too); both parapets taller with roof slabs lowered/inset so the pair no longer reads as one dark-roofed slab; storefronts separated by pilasters; rear/side walls fenestrated in the bay rhythm. Total revised to 10.3 m.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Union Block and Montandon Buildings both two-story rusticated sandstone; Union five bays, arcaded second story with clerestory and stepped parapet; Montandon three bays on Idaho, seven on Eighth, each bay three sash, higher smooth-stone cornice/parapet. Photo front/side.

## Match decision

Candidate 0 named Union Block point-in (37.1x38.6 m) plus candidate 1 Fidelity Building (37.5x22.7 m) adjacent NW; bay counts match Montandon 3 Idaho / 7 Eighth bays. Both modelled. Rejected Bannock Building.
Anchor = footprint ring vertex-mean (-116.20196048, 43.61632088), never the NRHP point
(-116.20210267699997, 43.61635295700006). County verified Ada in matches record.
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 9.2 m / total 10.3 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.66, 0.56, 0.46, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: First-story retail alterations simplified; perforated panels over Union east bays not modelled; lettering omitted.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79000767 Union Block and Montandon Buildings (stage-3)
Scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: Both buildings merge into one huge dark-roofed slab; stepped parapets/cornices token, rear blank
footprintProblem: one-of-several

Union Block five bays with arcaded second storey and Montandon three Idaho / seven Eighth bays with triple sash are both present in rusticated sandstone texture, height 10.1 m. But the two footprints (37.1x38.6 m + 37.5x22.7 m) render as a single solid rectangular slab (71.6x65.8 m diagonal) with vast flat dark roofs, tiny slit windows, token stepped parapet/cornice, black-box storefronts and entirely blank rear/side walls. One-of-several is not a cap, but massing/openings/features are too weak to pass. 12,880 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: the two buildings still merge into vast dark flat roof slabs with thin parapets, against the stepped NPS parapets/cornices
footprintProblem: one-of-several

Union arcaded second storey and Montandon triple sash, height difference, shadow slot, pilastered storefronts and fenestrated rear/side walls are present in rusticated stone texture. Separation and parapet silhouette do not read in iso/plan. One-of-several is not a cap; mean is below PASS. Candidate byte-identical to stage-5; 22,638 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
