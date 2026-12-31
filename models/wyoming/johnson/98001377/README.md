---
nrhp_ref: '98001377'
name: Sussex Post Office and Store
state: wyoming
county: Johnson
city: Kaycee
address: Sussex Rd. and Powder R.
gers_id: 1807a2e6-11b3-42d9-9025-eee4b114dfe9
status: finished
lon: -106.29538805
lat: 43.6975889
eave_height_m: 3.4
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001377
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.29538805
  lat: 43.6975889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000dee4b7e8e4925ac0b6d5517a4bd945403b93910eea925ac09d03159f4cd94540ac4bd75dea925ac0c2b755b549d945404f9dfd37e5925ac0db89929048d94540dee4b7e8e4925ac0b6d5517a4bd94540
  bbox:
  - -106.2955546
  - 43.697527
  - -106.2952215
  - 43.6976508
publishable: true
held_reason: null
---

# 98001377 - Sussex Post Office and Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (all 200,
no 429), Section 7 read, photos viewed; Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: 1914 one-story wood-frame hall 86x26 ft (26.2x7.9 m), concrete foundation, original novelty siding, corrugated metal over asphalt-shingle gable roof, wide overhanging eaves with knee braces/brackets, corner boards, plain surrounds; east door flanked by paired double windows, west back door flanked by windows, each long side three long awning ventilation openings (one now a double window, rest nailed shut) + sided-over side doors, two shed-roofed NE additions (WPA/vestibule/storage), stove pipes.
- Photos 1,3,5,7 viewed: long white hall, metal roof, east/west gable-end doors + windows, boarded long-side openings.

## Match decision

Top candidate `1807a2e6` accepted: exact name 'Sussex Post Office and Store', 11.6 m, 255.9 m2. **Footprint-fit evidence for coordinator (footprintProblem): outline is 25.6x9.9 m vs documented hall 26.2x7.9 m — length matches, width +2.0 m from merged NE shed additions; modelled as 7.9 m hall on the SW edge + NE shed strip inside the outline.** Anchor unverified.

## Stages

1. Massing: hall on SW edge of footprint, wide-overhang gable roof, two NE shed additions.
2. Openings/features: east/west doors + paired windows, boarded awning openings + replacement windows, vestibule door.
3. Materials/refinement: knee braces, corner boards, concrete foundation, stove pipes, stoops. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

White novelty siding, grey corrugated-metal roof, dark sash. Eave 3.4 m, ridge 5.7 m (photo proportion).

## Gaps

- NE shed split/placement estimated; awning-opening positions from Section 7 + Photo 5.

## Judge reviews

# Judge review — 98001377 Sussex Post Office and Store (stage 3)

Independent judge (not the sculptor), very critical. Evidence: nomination
Section 7 + Photos 1/3/5/7 from the NPS cache; stage-3 `render.png`.
Wireframe triangulation / X-window marks are render artifacts, not
geometry, and were not scored. Pass bar (SKILL.md): mean >= 3.5,
no category < 3, footprint fit >= 3.

Identity flag: CORRECT identity — exact-named footprint, 25.6 m length
matches the documented 86 ft hall; width +2.0 m is the merged NE shed
additions (footprintProblem for coordinator). Anchor unverified
(sculpt origin).

| Category | Score /5 |
|---|---|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 3.0 |
| **Mean** | **3.5** |

Verdict: PASS

## Largest discrepancy
The two NE shed-roofed additions (WPA/storage/vestibule) barely read as
volumes — they appear as small bumps under the main roof edge rather
than distinct lean-to blocks against the NE wall, so the merged-width
footprint is explained in text but not legible in the model. Secondary:
gable-end windows read as single wide openings where photos/Section 7
show paired double windows flanking each end door, and the long-side
awning ventilation openings are small relative to the documented long
boarded openings.

## Fixes (stage 5+, polish — not blocking)
1. Make the two NE shed additions legible lean-to volumes with their
   own shed roofs, vestibule door, and siding, inside the outline.
2. Split gable-end openings into paired double windows flanking the
   east (6-light panelled) and west (5-panelled) doors, with plain
   surrounds and stoops/platforms as photographed.
3. Enlarge long-side awning openings (three per side, mostly nailed
   shut/boarded, one double window each side) and sided-over side doors.
4. Keep wide eave overhang + knee braces (present, good); weather the
   white novelty siding slightly and keep corrugated-metal roof grey;
   verify three stove pipes (SE slope, NE, SW per Section 7).
