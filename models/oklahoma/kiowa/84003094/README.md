---
nrhp_ref: '84003094'
name: Kiowa County Courthouse
state: oklahoma
county: kiowa
city: Hobart
address: Courthouse Sq.
gers_id: d4a710b5-5ab7-445a-bdf8-10a6919d5fd8
overture_version: 4
status: finished
held_reason: null
lon: -99.09235286
lat: 35.02520746
eave_height_m: 12.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003094
sculpt: sculpt.py
anchor:
  lon: -99.09235286
  lat: 35.02520746
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d56828a4ebc558c01891cdfa398341404cca38a1ebc558c03846578e3583414031e076b2e5c558c0324168983583414085ded1b5e5c558c05994c8f43a8341405fe57569e8c558c0dc16c0ef3a834140bf04b86ae8c558c0404cc2853c834140acad3319e9c558c017cd14843c8341404d8ef117e9c558c04152faf83a83414064e190b2eac558c0ee539ff53a8341409a8125b2eac558c042107bfc39834140d56828a4ebc558c01891cdfa39834140
  bbox:
  - -99.0925074
  - 35.0250719
  - -99.0921446
  - 35.0252845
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

# 84003094 — Kiowa County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1905 three-story red brick courthouse, basement, rusticated ground floor, large central arched window approx 20 ft high each side with stone eyebrow heading, small round window either side, green wooden sashes, four brick pilasters stone-capped 2nd floor to cornice each side, white stone detailing, dentilled stone cornice, brick parapet with ornamented stone plaque, east section added shortly after; photo viewed.

## Match decision

Chosen GERS `d4a710b5-5ab7-445a-bdf8-10a6919d5fd8` v4, score 90.0, dist 0.0 m,
area 601.7 m², sources Microsoft ML Buildings.
score 90 point-in-footprint, area 601.7, bbox 33.1x23.5 incl east addition, margin over sheriff office candidate; identity confident.
Anchor = footprint ring vertex-mean (-99.09235286, 35.02520746), never the NRHP point
(-99.09232325599999, 35.02508635100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.0×21.0 m block (centre offset 2.4,-3.2 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/towers/steps as documented; lettering not modelled.
5. Judge fix (stage 5): Stage 5 fix: four stone-capped brick pilasters added per elevation with fuller bay rhythm; rusticated ground-floor string courses; main block refitted to footprint (33.0x18.2 m) with north central projection; undocumented chimneys and side steps (no side doors) removed.

Heights eave 12.0 m / total 13.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84003094 Kiowa County Courthouse
Independent judge (separate from sculptor, tranche ok1-2). Evidence: cache-ok1-2 nomination Text Section 7 + Photos; candidate.gltf rendered with pipeline/render_gltf_png.py (painter-sort occlusion discounted where sculpt.py coding was checked).
Scores: 3/2/2/4/4 = 3.0
Verdict: HELD
Largest discrepancy: four stone-capped brick pilasters per elevation and the fuller bay rhythm are absent, leaving only a central arch, discs and corner windows on otherwise blank brick walls.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-storey red-brick block with parapet, central ~20 ft arched window and flanking round windows on each side, green sash accent, cornice/belt bands and plaque panel matches the nomination outline and footprint size well. Rusticated ground floor, white stone window/door detailing, pilasters and the east addition are not differentiated; steps are added to all sides while doors are coded only front/back.
Regression/detail check: Central arch/disc silhouette correct, windows regular; undocumented chimneys and sparse openings are the detail failures, no spurious spire/dormers.
