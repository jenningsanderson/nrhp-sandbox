---
nrhp_ref: 08001136
name: Roosevelt County Courthouse
state: new-mexico
county: roosevelt
city: Portales
address: 100 W. 2nd St.
gers_id: c2f7cb12-c146-492c-a4d6-1e3f6c6884e3
overture_version: 3
status: finished
held_reason: null
footprint_problem: none
lon: -103.33731961851852
lat: 34.18595654074074
eave_height_m: 8.2
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001136
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -103.33731961851852
  lat: 34.18595654074074
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001c000000f32c527298d559c049168b3ace17414011887c3c99d559c0ea9dc02acd17414017bb7d5699d559c06144ec5dcd17414004a9143b9ad559c08c25f61acc1741407c0dc17199d559c03328e494ca1741400b838d4699d559c00f0a4ad1ca17414071aa5a7798d559c09392793fc9174140a68f0aad98d559c04038faf3c817414023f9a5d997d559c0f344c659c717414071b092ea96d559c0ab1cffaac81741400082830797d559c09f4033e3c8174140a70ea8ed95d559c0c8b9a871ca17414061aa99b594d559c06ede3829cc1741404363dcc394d559c009d11044cc174140679b1bd393d559c07fe7cd97cd17414073a5f9be93d559c02cbb6070cd1741406d7594de92d559c0f09c77adce174140fc15d79d93d559c0e9633e20d0174140cca843b893d559c0547655fbcf174140a859fb9694d559c0bede58abd1174140676a6d7594d559c04dc752dad1174140fb26a83c95d559c0be06335cd3174140a753c32396d559c095e9e115d2174140248cb0f295d559c0a1979bb9d1174140bed474e297d559c0ccacef0dcf17414047e6913f98d559c0259694bbcf1741407c3e6fcf98d559c00d4059e7ce174140f32c527298d559c049168b3ace174140
  bbox:
  - -103.3375385
  - 34.1857712
  - -103.3370892
  - 34.1861377
publishable: true
---

# 08001136 — Roosevelt County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1938-39 Art Deco four-story reinforced-concrete/buff-brick courthouse, pyramid-like stepped upper floors (3rd jail, 4th medical ward set back), entries centered each facade, principal SE entry with curvilinear stairs, fluted pilaster frontispiece, thunderbird transom grille, Zia-motif spandrels, horsemen bas-relief + medallion cornice, grouped/paired windows in pilaster bays, molded concrete cornices. Photo 1 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `c2f7cb12-c146-492c-a4d6-1e3f6c6884e3` v3, score 109.4,
dist 0.0 m, area 726.0 m², Overture name
'Roosevelt County Clerk', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.78 'Roosevelt County Clerk'"]. Score 109.4 point-in-footprint, name-sim 0.78; 37.5x23.0m footprint. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-103.33731961851852, 34.18595654074074), never the
NRHP point (-103.33719011599999, 34.18594684300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   40.5°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 8.2 m / total 15.8 m from nomination form,
photo proportion and Overture height 9.383671760559082. Footprint problem:
none. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Windows widened and darkened, fluted pilaster strips defining bays on both long facades, frontispiece enlarged (9.7m wide, columns, stepped top, thunderbird disc, relief panels, wide curvilinear-cheek stairs), spandrel band and top parapet coping.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Judge reviews

# Judge — 08001136 Roosevelt County Courthouse (roosevelt)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/08001136-render2.jpg, sheet
08001136-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/1.5/1.5/3.5/4.5 = 2.9
Verdict: HELD
Largest discrepancy: Facades nearly blank: grouped/paired pilaster-bay windows and SE frontispiece entry absent
footprintProblem: none

## Critique

Pyramid-like stepped upper floors and buff-brick tone match, footprint exact. But only two narrow windows read on main elevations versus Photo 1, curvilinear stairs, fluted pilasters, thunderbird grille, Zia spandrels, horsemen relief and medallion cornice are missing/token. Massing passes, openings/features fail badly.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/08001136-s5a.jpg, 08001136-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 08001136-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/4.5 = 3.7
Verdict: PASS
Largest discrepancy: Rear/upper elevations remain comparatively blank and Zia/horsemen relief is token
footprintProblem: none

### Re-judge critique

Pyramid-like stepped massing, buff-brick tone and exact footprint remain strong; grouped dark pilaster-bay windows, enlarged SE frontispiece with columns/disc/relief panels and wide stairs now fix stage 3's blank facades versus Section 7/Photo 1. Regression: window/bay rhythm is regular, no floating detail; curvilinear stair and grille ornament are simplified.
