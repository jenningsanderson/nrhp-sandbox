---
nrhp_ref: '10000159'
name: Portia Club
state: idaho
county: payette
city: Payette
address: 225 N. 9th St.
gers_id: 3ba42107-96f1-4bb4-a6d4-4b3c90bdc4da
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.93440449166667
lat: 44.07978028333333
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000159
sculpt: sculpt.py
anchor:
  lon: -116.93440449166667
  lat: 44.07978028333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a9633a19c13b5dc03769bf5a5a0a464083eedcc5c53b5dc0ee68d25c5d0a4640f3ee2312e03b5dc0444c2e6b070a4640b3846ba4db3b5dc0cedf8442040a464001f15fc5ce3b5dc0fffdce9b2f0a4640d9c23de0cb3b5dc030fe6c9a2d0a4640b1ab240dc93b5dc03197546d370a46403ed065c5cb3b5dc0fa63b554390a46406e3df9aacb3b5dc0eee30dd5390a4640f043ef9ecd3b5dc00bf7802f3b0a4640038aa251cb3b5dc0673dc626430a4640e1d39cbcc83b5dc0a3a36659410a4640a9633a19c13b5dc03769bf5a5a0a4640
  bbox:
  - -116.9355512
  - 44.078255
  - -116.9336608
  - 44.0809742
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000159 — Portia Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Single-story stucco Spanish Colonial Revival clubhouse (1927) measuring 32x56 ft (9.8x17.1 m) with rear (west) kitchen addition 18x24 ft; rectangular, concrete foundation, dedication block 1927 at southeast corner; entrance portico on eastern wall near northeast corner, battered open walls, arched entry with three decorative tiles, gabled barrel mission-tile roof, built-in planter boxes; primary east facade four original metal multi-paned triple-hung windows with blind arches, heavy hoods and centred diamond tile, arcaded wing wall at southeast; south elevation minimal with small windows toward corners and circular medallions near parapet; west rear kitchen ell toward north end, three evenly spaced windows on original west wall; north elevation large end-wall brick chimney with two 6x6 sash west of it; parapet obscures shed roof. Photos PDF is a not-digitized placeholder; description from Section 7 (photographs bound in Text PDF).

## Match decision

Chosen 3ba42107 v2, score 39.1, dist 0.9 m, but area 7702.6 m2 — a merged campus-scale polygon, not the clubhouse. Historic portion modelled at documented 9.8x17.1 m scale inset, centre offset (-35.7,-29.3 m) from the footprint vertex-mean to the NRHP point location so placement is at 225 N. 9th St.; footprint_problem merged, anchor unverified. Rejected b560db75 (2520.9 m2 merged diagonal, 12.9 m) as equally overscaled with worse score. No unmerged footprint exists in candidates; confidence low on GERS identity, high on documented form.
Anchor = footprint ring vertex-mean (-116.93440449166667, 44.07978028333333), never the NRHP point
(-116.93485055199994, 44.079515514000036). Match confidence: low (merged GERS; documented-scale inset at point).

## Model / stages / palette / heights

1. Massing: 9.8x17.1 m stucco block (long axis N-S, east facade to 9th St.) inset at point offset, parapet with shed roof behind, west kitchen ell demoted, NE entry portico with tile gable.
2. Openings: four east windows with blind-arch hoods (arch kind, not pointed), arched portico entry, south corner windows, west three windows + kitchen door/windows, north chimney flanked by sash.
3. Refinement: parapet coping band, diamond-tile accent boxes, medallion discs south, planter boxes, brick chimney.

Heights eave 4.6 m / total 5.6 m: Single-story clubhouse parapet eave 4.6m/total 5.6m (portico gable) from Section 7 form; Overture height 3.58m is merged-polygon average.
Wall [0.88, 0.82, 0.7, 1], roof [0.62, 0.34, 0.22, 1], accent [0.55, 0.36, 0.26, 1], texture stucco.
Gaps: GERS is merged campus polygon — inset placement relies on NRHP point; judge should verify against imagery. Mapillary not used.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. documented 9.8x17.1m inset in merged campus, larger east triple-hung arch windows with tile blind-arch hoods/diamond tiles, battered stepped portico walls with tile gable seated, shed roof inset behind parapet (no slab), brick end chimney with sash west, demoted kitchen ell; merged cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (independent-judge HELD)

All four east arched windows moved clear of the NE portico (t=0.10/0.30/0.50/0.68), enlarged with blind-arch hood fields and centred diamond tiles, so four are legible; parapet-hidden shed roofs sunk and in tile (roof) material instead of a pale slab. Merged-campus footprint cap unchanged/honest. Plain sash materials, openings seated/proud, no floating geometry. `sculpt.py` no-args writes candidate = `rounds/stage-6.gltf`, verified run. Footprint/anchor/FOOTPRINTS unchanged; no new judge scores claimed.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3.5/2.5/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: Historic clubhouse is inset at documented scale in a 7,702 m2 merged campus polygon, and the east four-window facade/battered arched portico are weak or not legible in the four views; shed roof behind parapet reads as a two-tone slab.
footprintProblem: merged

## Independent re-judge — stage-5 (final)

Method: rendered `rounds/stage-5.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-3 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 4/3.5/3.5/3.5/2 = 3.30
Verdict: HELD
Largest discrepancy: Documented-scale clubhouse is inset in a 7,702 m2 merged campus polygon, capping footprint fit; only three east arched windows are legible versus four in the text, and the parapet-hidden shed roof reads as a pale flat slab.
footprintProblem: merged
Regression: No regression vs stage-3: east arched windows, battered arched portico with tile gable, medallions and end chimney are now legible; footprint cap unchanged.

## Independent re-judge — stage-6 (final)

Method: rendered `rounds/stage-6.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-5 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 4/4/3.5/3.5/2 = 3.40
Verdict: HELD
Largest discrepancy: Documented-scale clubhouse remains inset in the 7,702 m2 merged campus polygon, capping footprint fit below PASS; parapet-hidden shed roof still reads as a broad saturated tile slab from above.
footprintProblem: merged
Regression: No regression vs stage-5: all four east arched windows now legible clear of the battered arched portico, medallions/chimney/kitchen ell retained; footprint cap unchanged.
