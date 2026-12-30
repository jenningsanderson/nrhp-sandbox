---
nrhp_ref: 08001306
name: 130 E Flaming Gorge Way (Sweetwater Auto Company, Green River Downtown Historic
  District Building No. 3)
state: wyoming
county: Sweetwater
city: Green River
address: 130 E. Flaming Gorge Way
gers_id: d0420a21-4fa2-459c-b4fd-279bcd0301ea
status: held
lon: -109.46664061999999
lat: 41.52765256
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001306
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; district component only: 11 other contributing resources
    + overpass unmodelled; split footprint'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.46664061999999
  lat: 41.52765256
  method: footprint-ring-vertex-mean (primary footprint)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000b350210ddd5d5bc0eedc6a8c8cc344403acf3351df5d5bc07fa9faf087c344407df20b0ade5d5bc074a5547886c3444024f895bddb5d5bc0a11749168bc34440b350210ddd5d5bc0eedc6a8c8cc34440
  bbox:
  - -109.4667552
  - 41.5275412
  - -109.4665369
  - 41.5277267
publishable: false
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; district component only: 11 other contributing resources +
  overpass unmodelled; split footprint'
gers_ids:
- d0420a21-4fa2-459c-b4fd-279bcd0301ea
- 0703f873-1e5d-4c63-8eaa-9f09b37234f7
---

# 08001306 - 130 E Flaming Gorge Way (Sweetwater Auto Company, Green River Downtown Historic District Building No. 3)

Bespoke sculpt.py, no arguments, final = stage 5 exactly (clean standalone, no args). rounds/stage-1/2/3/5.gltf,
candidate = stage 5 (hash-identical to rounds/stage-5.gltf), render.png photo viewpoint. No generator/textures.
Index/county README/JUDGE not touched.

## Evidence

1919 one-story rectilinear concrete/brick auto garage, curved barrel roof, raised concrete basement, square brick corner piers corbelled above roofline, 3-bay NE facade central recessed driveway/garage, flanking elevated recessed entrances/display windows, brick-red stucco tympanum; 9-bay sides pilasters/9-light windows/paired basement windows; rear 3 bays. Photos in Text PDF viewed (Collier 2008, SW view of NNE front, barrel arch). Photos PDF not digitized.

## Match decision / footprintProblem

DISTRICT/COMPLEX-PARTIAL + SPLIT FOOTPRINT: ref is Green River Downtown Historic District (12 contributing); principal assigned building No.3 Sweetwater Auto only, other members+overpass unmodelled. Overture splits it d0420a21 161m2 5.1m + adjacent 0703f873 194m2 sharing edge; combined 17.6m width x ~20m depth converges with 3-bay/9-bay description and boundary (~60ft row). Both FOOTPRINTS modelled as one. footprintProblem: split, neither half alone is building; anchor primary ring mean unverified.
Chosen GERS: d0420a21-4fa2-459c-b4fd-279bcd0301ea v1, 0703f873-1e5d-4c63-8eaa-9f09b37234f7 v1.

## Stages

1 massing in footprint; 2 openings/features; 3 materials/refinement (=candidate).

## Palette / heights

Wall [0.52, 0.30, 0.22, 1] roof/glazing [0.20, 0.21, 0.24, 1] accent brick-red [0.58, 0.26, 0.18, 1] texture brick;
eave 4.6m total 7.2m (documented where stated, else photo estimate).

## Gaps / unmodelled

Other district members unmodelled; barrel radius/heights photo-estimated. Anchor unverified, never NRHP point.

## Stage 5 fix round (HELD stage3 mean 2.20, PENDING-REJUDGE)

Judge largest discrepancy: district scope — 11 other contributing resources +
overpass unmodelled; this model is explicitly Building No. 3 only, a district
component, not the district (complex-partial flag permanent; modelling the rest
is outside this assigned dir/footprint). Fixes: smooth 25-facet barrel roof and
smooth arch-polygon brick-red tympanums (was stepped boxes); dark recessed
central driveway/garage with 4 small lights; glazed display windows (west
central entrance, east offset entrance per Section 7); square brick corner
piers with concrete bases and corbel caps above eave; saturated brick wall
palette (wall texture now carries colour, white baseColorFactor, so render and
glTF agree); 9-bay side pilasters with regular 9-light + paired basement
windows; modest documented concrete steps. Regression/detail check: openings
regular, no signage/chimney/dormer invented, silhouette = shallow barrel arch
per Collier 2008 photo. footprintProblem: one-of-several + split footprint
(both GERS halves modelled as one, FOOTPRINTS unchanged, anchor unverified
primary-ring mean). Gaps: other district members unmodelled, barrel
radius/heights photo-estimated.

## Judge reviews

# 08001306 — 130 E Flaming Gorge Way / Green River Downtown Historic District Building No. 3 (Sweetwater Auto Company) — Stage 3 Judge Review

Independent judge: this review was written by a separate critical judge who did not sculpt this model, scoring stage 3 unchanged against the cached nomination Section 7 text and photos (or labelled substitute evidence where noted). `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (md5 match) before scoring. Ship-everything / honest-quality rules apply: a HELD verdict records quality, it does not withhold the model.

## Evidence summary

Cached Text PDF Section 7 + Collier 2008 photos in the Text PDF (Photos PDF not digitized). The ref is the Green River Downtown Historic District (12 contributing resources plus the pedestrian overpass); only Building No. 3, the 1919 one-story rectilinear concrete/brick Sweetwater Auto garage with curved barrel roof, raised basement, square brick corner piers corbelled above the roofline, 3-bay NNE facade with central recessed driveway and flanking recessed entrances/display windows, and 9-bay pilastered sides, is modelled. Overture splits the building into two adjacent footprints (161 m2 + 194 m2) modelled together; neither half alone is the building, and the anchor is the unverified primary-ring mean.

Identity flag: complex-partial

footprintProblem: one-of-several

## Scores

| Category | Score |
|---|---|
| Massing | 3.0 |
| Openings | 2.0 |
| Features | 2.0 |
| Materials | 2.0 |
| Footprint | 2.0 |
| Mean | 2.20 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.20 is below the 3.5 pass bar; categories below 3 and/or footprint fit below 3 are noted in the table above (pass bar requires mean >= 3.5, no category < 3, footprint >= 3).

## Largest discrepancy

The district/complex scope itself: eleven other contributing district resources and the overpass are unmodelled, and the one modelled building sits on a split footprint — a component appearance cannot pass for the listed district, however the garage itself reads.

## Other discrepancies

- The smooth curved barrel-arch front in the Collier photo is rendered as a stepped, blocky brick-red tympanum; the arch profile that defines this building is lost.
- Central recessed driveway and flanking display windows/entrances read as solid brick-red doors and panels, not dark recessed openings/glazing; flanking entrances are given prominent entry steps the photo does not show at that scale.
- Corner piers render pale grey, not square brick piers corbelled above the roofline; walls render pale grey rather than concrete/brick.
- 9-bay side pilasters, 9-light windows and paired basement windows are not legible at render scale; barrel radius and heights are photo-estimated only.

## Fixes

1. Record this explicitly as a district component, not the district: either model the remaining contributing resources or keep the complex-partial flag permanently attached to the shipped model.
2. Rebuild the front tympanum as a smooth continuous barrel arch matching the photo profile, with a genuinely recessed dark central driveway opening and glazed flanking storefronts.
3. Make corner piers brick-red, square, and corbelled above the roofline; warm the wall palette to concrete/brick.
4. Resolve the split footprint in the index (both GERS IDs, combined outline) and verify the anchor against the combined ring, not one half.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer), scoring stage 5 unchanged against cached Section 7 and the Collier 2008 Sweetwater Auto photo. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (md5 a7dbdc2e83a3716338cdca2f58930d67).

Identity flag: complex-partial — district component only (Building No. 3 of 12 contributing resources plus overpass), on a split footprint modelled from both GERS halves.

footprintProblem: one-of-several

| Category | Score |
|---|---|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.90 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.90 < 3.5 and footprint 2.0 < 3 (bar: mean ≥3.5, no category <3, footprint ≥3). A much-improved component appearance cannot pass for the listed district.

## Largest remaining discrepancy

District scope, unchanged by stage 5: eleven other contributing resources and the pedestrian overpass are unmodelled, and the anchor remains the unverified primary-ring mean of a split footprint. Within the component, the central bay reads as a closed dark garage door with four small lights, whereas the photo shows a genuinely open, recessed driveway void; the solid brick-red tympanum also dominates more than the thin curved arch edge in the photo.

Improved/regressed vs stage 3 (2.20 → 2.90, improved, no regression): smooth barrel roof and arch tympanum — real fix, silhouette now matches the Collier arch; dark recessed driveway/display glazing — improved but central bay still closed-door-like, not an open void; brick corner piers with corbel caps and saturated brick palette — improved, though rear pier tops poke above the barrel as unexplained red bumps in the front render; 9-bay side pilasters/windows and modest steps — claimed in sculpt.py, not legible in the front render, so credited only partially. District/footprint fix — none possible in this dir; flag correctly retained.

Regression/detail check: openings regular, no invented signage/chimney/dormer; silhouette is the documented shallow barrel arch. The two red pier-top bumps behind the arch are the only silhouette-detail concern.

Next fixes if HELD: (1) keep complex-partial/one-of-several permanently attached or model remaining district resources under a district-scoped assignment; (2) open the central driveway as a true recessed void; (3) verify anchor against the combined split ring and resolve both GERS IDs in the index; (4) confirm rear pier height against photos so pier tops do not read as chimneys.
