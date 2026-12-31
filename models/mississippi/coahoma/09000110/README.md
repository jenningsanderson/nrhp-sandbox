---
nrhp_ref: 09000110
name: Woolworth Building
state: mississippi
county: coahoma
city: Clarksdale
address: 207 Yazoo Ave.
gers_id: 854362b7-6f11-4369-9996-9472d6472e5d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.57428018
lat: 34.20373703
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000110
sculpt: sculpt.py
anchor:
  lon: -90.57428018
  lat: 34.20373703
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000808ea042bfa456c0bbe12d46131a4140b0ca85cabfa456c04e1fcbcc161a41407ac8940fc1a456c048629346161a4140f7178bf0c0a456c0d7080e79151a414025db0aabc2a456c0aea305c3141a4140d252793bc2a456c0bb1578dd111a41404a5b012ac1a456c0381db74e121a4140e564e256c1a456c00809ac77131a4140b53f06e1c0a456c0c07053a8131a4140c132dbbac0a456c02c6ffdaa121a4140808ea042bfa456c0bbe12d46131a4140
  bbox:
  - -90.5743816
  - 34.2036702
  - -90.5741736
  - 34.2038208
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000110 — Woolworth Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1955 two-story buff/blond brick International Style store, flat composition roof, precast coping, 75-ft glass/aluminum storefront on east-facing front facade, red brick accents, terrazzo entrances, two aluminum columns, cantilevered metal canopy, second-story horizontal steel window band front/side, north side three steel windows, alley elevation red brick, second-floor rear stockroom 40x140 ft; plan dimension 140 ft deep.

## Match decision

Chosen GERS `854362b7-6f11-4369-9996-9472d6472e5d` v4, score 33.3, dist 6.7 m,
area 180.2 m², sources OpenStreetMap, Microsoft ML Buildings. Primary fragment score 33.3, dist 6.7m, only 180.2m2: far too small alone for 75-ft front/140-ft-deep store. Footprint is fragmented/merged: east front fragment plus west block named 'Carnegie Public Library of Clarksdale' (1461.3m2) listed as secondary FOOTPRINT; documented 22.9x42.7m mass modelled extending west from the front fragment. Southern 307/250m2 fragments rejected as neighbouring storefronts.
Anchor = footprint ring vertex-mean (-90.57428018, 34.20373703), never the NRHP point
(-90.57442367699997, 34.203650362000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.9×42.7 m frame (u at -90°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.6 m / total 8.2 m from nomination/photo
proportion. Held/identity flags: fragmented/merged footprint; secondary GERS is library-named merged block. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

East front rebuilt: full-height dark storefront glazing between two aluminum columns, deeper sloped cantilevered canopy with its posts removed, continuous dark second-story steel band with mullions on front and north side (three steel windows read on it), precast coping band. Regression/detail: plain International Style surfaces kept, no invented ornament. Fragmented/merged footprint still flagged, documented 75x140 ft mass retained, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Woolworth Building (09000110)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 2
- Features: 2
- Materials/colour: 3
- Footprint fit: 2

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
footprintProblem: merged

Largest discrepancy: The 75-ft glass/aluminum storefront and second-story horizontal steel window band barely read; the model is a plain flat slab with a thin canopy strip.

## Evidence comparison

1955 two-story buff brick International Style, 75x140 ft, cantilevered canopy, red brick accents/alley; plan dimensions and buff/red palette are plausible, but footprint is fragmented/merged with the library-named block.

## Specific fix instructions

1. Rebuild east front as full-height storefront glazing between two aluminum columns under a deeper canopy.
2. Add continuous second-story window band front/side and three north steel windows; precast coping.

## Regression / detail pass

No invented ornament, appropriate; detail omission is the defect.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Full-height storefront glazing between two aluminum columns, deeper cantilevered canopy without posts, continuous second-story steel band with mullions and precast coping now read as documented International Style. Plain surfaces kept, no invented ornament; buff/red brick palette plausible. Footprint problem unresolved.

Scores (footprint/massing/openings/materials/detail): 2/3/4/3/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/3/4/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Fragmented/merged footprint: primary fragment is far too small and the west block is the library-named merged outline.
footprintProblem: merged
