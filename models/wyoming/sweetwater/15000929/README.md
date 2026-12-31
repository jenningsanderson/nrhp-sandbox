---
nrhp_ref: '15000929'
name: Saints Cyril and Methodius Catholic Church and Rectory
state: wyoming
county: Sweetwater
city: Rock Springs
address: 633 Bridger Ave.
gers_id: 88dd87ac-6402-42a5-84f9-94df35fbf2a0
status: finished
lon: -109.219831525
lat: 41.59147345
eave_height_m: 11.0
total_height_m: 38.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000929.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000929.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000929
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
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.219831525
  lat: 41.59147345
  method: footprint-ring-vertex-mean (primary footprint)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000c00000086c03687104e5bc090f8156bb8cb4440a8fdd64e144e5bc0b3fc0ae3b8cb44406d6f5c6b144e5bc0baab0d04b7cb44408558a258134e5bc0e4fca8e1b6cb444061681ab9134e5bc029f0a9f7afcb4440eb515d65124e5bc01785b8cdafcb44409e8c3bef104e5bc0889cbe9eafcb444039f5dc9d104e5bc091048651b5cb444039ca66b30f4e5bc038d32934b5cb44402e7b6d910f4e5bc04f232d95b7cb444080bb4791104e5bc066930db5b7cb444086c03687104e5bc090f8156bb8cb4440
  bbox:
  - -109.2199963
  - 41.591297
  - -109.2197002
  - 41.5915798
publishable: true
held_reason: null
gers_ids:
- 88dd87ac-6402-42a5-84f9-94df35fbf2a0
- 6d2712d6-1cf6-4459-bd9b-e978d9288f01
---

# 15000929 - Saints Cyril and Methodius Catholic Church and Rectory

Bespoke sculpt.py, no arguments, final = stage 5 (clean standalone).
rounds/stage-1/2/3/5.gltf, candidate = stage 5 (hash-identical), render.png
photo viewpoint. No generator/textures. Index/county README/JUDGE not touched.

## Judge / stage 5

Stage 3 HELD mean 2.90 (Massing 3.5 / Openings 3.0 / Features 2.5 / Materials 2.5 / Footprint 3.0). Stage 5 fix,
PENDING-REJUDGE: Floating chimney moved to documented NW corner, base seated in nave roof slope (10.4-16.9 m). Belfry rebuilt as paired arched louvred openings per face; corner finial turrets enlarged (r0.72 shafts, r0.88 caps); spire cone trim/white. Wall brightened to creamy-yellow so brick renders creamy not grey; stained glass muted teal glazing. Rectory re-sculpted at bungalow scale inside 163 m2 footprint with 1950s lighter-brick front addition delineated from 1920 red-brick original, arched entry, regular windows. FOOTPRINTS/anchor unchanged.

Regression/detail check: Tower 3+3 and side stained-glass/buttress rhythm regular; belfry pairs aligned; chimney/finials/spire seated, no floating geometry; apse/wings retained, no unevidenced complexity.

## Evidence

1925 Romanesque creamy-yellow brick, gable green-metal roof, raised basement, 125ft tower south facade buttresses, arch entry/dentils, 3+3 tower windows, belfry arches, corner finial turrets, steep white cone+16ft cross, 6 buttresses/arched stained glass per side, semi-octagon apse, rear wings, NW chimney. Rectory 1920 red-brick bungalow west, 1950s lighter front, arched entry. Text photos viewed; Photos PDF not digitized.

## Match decision / footprintProblem

Church 88dd87ac v2 named, point-in 499m2; rectory 6d2712d6 v2 163m2 immediately west front aligned, defensible by position/plan/photo; both modelled. footprintProblem: outline incl buttresses/wings, height 6.55 vs 38.1 tower; anchor church ring mean unverified.
Chosen GERS: 88dd87ac-6402-42a5-84f9-94df35fbf2a0 v2, 6d2712d6-1cf6-4459-bd9b-e978d9288f01 v2.

## Stages

1 massing in footprint; 2 openings/features; 3 materials/refinement
(judged HELD, see above); 5 fix round addressing judge largest discrepancy
+ fixes (=candidate, pending re-judge).

## Palette / heights

Wall [0.90, 0.73, 0.46, 1] roof [0.25, 0.45, 0.42, 1] accent [0.55, 0.34, 0.24, 1] texture brick;
eave 11.0m total 38.1m (documented where stated, else photo estimate).

## Gaps / unmodelled

Stained glass plain teal (no figural detail); spire white limited to cream trim palette; rectory interior plan not expressed; anchor unverified, footprintProblem wrong-shape remains (outline incl. buttresses/wings).

## Judge reviews

# 15000929 — Saints Cyril and Methodius Catholic Church and Rectory — Stage 3 Judge Review

Independent judge: this review was written by a separate critical judge who did not sculpt this model, scoring stage 3 unchanged against the cached nomination Section 7 text and photos (or labelled substitute evidence where noted). `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (md5 match) before scoring. Ship-everything / honest-quality rules apply: a HELD verdict records quality, it does not withhold the model.

## Evidence summary

Cached Text PDF Section 7, plans and colour photos. 1925 Romanesque Revival church in creamy-yellow brick: gabled green-metal roof, raised basement, 125 ft tower on the south facade with buttresses, arched entry with dentils, 3+3 tower windows, belfry arches, corner finial turrets, steep white cone spire with 16 ft cross, six buttresses with arched stained-glass windows per side, semi-octagonal apse, rear wings, NW chimney. Rectory west of the church: 1920 red-brick bungalow with a clearly delineated 1950s lighter-brick front addition and arched entry. Both footprints are modelled (church named/point-in 499 m2; rectory 163 m2 immediately west, front-aligned).

Identity flag: correct

footprintProblem: wrong-shape

## Scores

| Category | Score |
|---|---|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 2.5 |
| Footprint | 3.0 |
| Mean | 2.90 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.90 is below the 3.5 pass bar; categories below 3 and/or footprint fit below 3 are noted in the table above (pass bar requires mean >= 3.5, no category < 3, footprint >= 3).

## Largest discrepancy

A detached chimney floats in mid-air beside the tower in the render; sculpt.py places it at z=13-19 m near the rear wing, well above the 5 m wing walls and clear of the nave roof — invented/floating geometry on the principal facade view, not a shading artifact.

## Other discrepancies

- Belfry reads as one huge solid brown arch per face instead of paired arched louvred openings; corner finial turrets shrink to tiny green cones on thin cylinders.
- Church walls render flat grey, not creamy-yellow brick (palette is warm, so this is a material-assignment/rendering failure to fix in the model, not judge leniency); spire cone renders tan-grey rather than white.
- Rectory is a dark-brown two-story box under an oversize green gable roof: no bungalow scale, no lighter 1950s front addition, sparse white-outlined windows, and its plan depth is exaggerated.
- Buttresses render as plain grey slabs; stained glass is solid brown; dentil/archivolts at the entry are barely legible; apse and rear wings are not readable from the judged view.

## Fixes

1. Move the chimney onto the NW nave/apse roof slope with its base seated in the roof, or remove it if its documented position cannot be verified from the photos.
2. Rebuild the belfry with paired arched louvred openings per face and properly scaled corner finial turrets; make the spire cone white.
3. Fix wall material so creamy-yellow brick actually renders (check material assignment, not just palette values); give stained glass a muted coloured glazing material.
4. Re-sculpt the rectory at bungalow scale with the 1950s lighter-brick front addition delineated, correct window rhythm and arched entry, within its 163 m2 footprint.

## Re-judge (stage 5)

Independent critical re-judge by a separate judge who did not sculpt or fix this model. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (md5 `0d4b367f33372797e91b310d0d0e32cf`) and scored it against the cached nomination Section 7 text, plans and colour photos, README, sculpt.py and render.png.

Identity flag: correct

footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 3.0 |
| Mean | 3.50 |

Verdict: PASS

Pass-bar assessment: PASS, at the bar — mean 3.50 >= 3.5, no category < 3, footprint fit 3.0 >= 3. This is a borderline pass, not a strong one: the wrong-shape outline (buttresses/wings absorbed, rectory separately matched, anchor unverified) caps footprint at 3.0.

## Largest remaining discrepancy

Tower-top and facade articulation are simplified past the photographs: the belfry's paired arches read as solid brown panels rather than open louvred openings, the narrow parapet and steep gabled peak with five-pointed star above each belfry opening are missing (the cream cone sits directly on the belfry and slightly overhangs the shaft), and the diagonal tower/front-corner buttress pairs, dentil courses and entry archivolts are reduced to plain bands/boxes. The rectory front addition is delineated but boxy, with a generic hip roof and simplified arched entry.

Improved vs stage 3 (2.90 HELD): yes, across every stage-3 fix; no regression. Per-fix assessment: (1) Floating chimney moved to the documented NW corner with base seated in the nave roof slope as a tall slender stack: fixed. (2) Belfry rebuilt as paired arched openings per face, corner finial turrets enlarged to readable brick shafts with green caps, spire cone cream/white with cross: largely fixed, louvres/parapet/star still missing. (3) Walls now render creamy-yellow brick, stained glass muted teal: fixed in colour reading, still flat/no brick coursing or figural glass. (4) Rectory re-sculpted at bungalow scale inside its footprint with lighter 1950s front addition delineated from the red-brick original, arched entry and regular windows: largely fixed.

Regression/detail check: tower 3 rectangular + 3 arched windows, six side stained-glass/buttress bays and belfry pairs are regular and aligned; chimney, finials, spire and cross are seated with no floating geometry; apse and rear wings retained; no unevidenced complexity or silhouette substitution (cross is a cross, finials are turrets, not spires). Remaining detail debt is the belfry parapet/star, dentils, diagonal buttresses and entry archivolt/dentil cornice noted above.
