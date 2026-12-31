---
nrhp_ref: '78001029'
name: Alexanders
state: idaho
county: ada
city: Boise
address: 9th and Main Sts.
gers_id: b3a30b72-71ba-4502-803e-43065d1d35b0
overture_version: 1
status: finished
held_reason: null
lon: -116.20426280000001
lat: 43.6163555
eave_height_m: 8.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001029
sculpt: sculpt.py
anchor:
  lon: -116.20426280000001
  lat: 43.6163555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dddc4e11160d5dc0b0cb4b59e1ce4540a3128da4130d5dc08e4358e8dece45402e0840370f0d5dc0006a0f20e8ce454068d201a4110d5dc023f20291eace4540dddc4e11160d5dc0b0cb4b59e1ce4540
  bbox:
  - -116.2044719
  - 43.6161776
  - -116.2040537
  - 43.6165334
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001029 — Alexanders

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Stepped parapet rebuilt (raised centre/corner blocks in wall material over a taller parapet with projecting cornice cap, roof slab lowered and inset); denticulated cornice rows and Ionic pilasters with capitals/bases on both street facades; second-storey squared/round-arched windows widened to 1.6 m; mezzanine window band added between storefronts and upper floor; storefronts separated by pilasters; rear and side walls fenestrated in the facade rhythm instead of blank.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Two-story white terra cotta Second Renaissance Revival corner building; both facades centered inset entries and plate glass; Ionic pilasters, squared and round-arched second-story windows, mock balcony, denticulated cornice/parapet. Photo from southwest.

## Match decision

Candidate 0 point-in, 38.0x14.5 m, area 550 m2: 14.5 m Main St frontage, 38 m depth along 9th. Rejected Eastman Garage candidate 1 (2,961 m2 merged garage).
Anchor = footprint ring vertex-mean (-116.20426280000001, 43.6163555), never the NRHP point
(-116.20427250599994, 43.61627802900006). County verified Ada in matches record.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 8.6 m / total 10.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.42, 0.4, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Mezzanine/signage simplified; rear fenestration omitted.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 78001029 Alexanders (stage-3)
Scores: 3/2/2/4/4 = 3.00
Verdict: HELD
Largest discrepancy: Stepped ornate parapet and large arched/square upper windows reduce to a flat band with narrow slits
footprintProblem: none

Two-storey white terra-cotta corner block (texture mean 0.86,0.84,0.76), centred entries, plate-glass ground floor and mock balcony are present; footprint 38.0x14.5 m point-in, height 10.0 m. But Ionic pilasters, denticulated cornice/parapet and wreathed plaques are absent (token parapet blocks), second-storey windows are narrow slits instead of squared/round-arched lights, mezzanine band is missing, storefronts are solid black boxes, and the long rear/side walls are completely blank. Roof slab shows above parapet in iso. 4,176 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: stepped ornate parapet still reads as a flat thin band in iso, with pilasters/dentils faint against the NPS photo
footprintProblem: none

White terra-cotta corner block, centred entries, plate glass, mezzanine band, widened squared/round-arched upper windows, mock balcony and fenestrated rear/side walls are present, roof slab inset. Signature parapet silhouette is not recovered. Candidate byte-identical to stage-5; 8,648 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.

## Final re-judge (stage-6)

Final scores: 3/4/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: stepped parapet, shields and mock balcony remain faint cream-on-cream against the NPS photo, and entries are blank grey slabs
footprintProblem: none

Two-storey white terra-cotta corner block with centred inset entries, plate glass, mezzanine band, canopy, Ionic pilasters and squared/round-arched second-storey windows on both street facades, fenestrated rear/side walls and inset roof slab; stepped centre/corner parapet blocks now read in iso. Ornament contrast is the remaining gap. 10,132 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature parapet/arcade/fleche/porch/turrets/cornice) checked against cached NPS Text/Photos in cache-tranche2-29, README evidence/match claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-6.gltf. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
