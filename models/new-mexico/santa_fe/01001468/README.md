---
nrhp_ref: 01001468
name: New Mexico Supreme Court Building
state: new-mexico
county: santa_fe
city: Santa Fe
address: 237 Don Gaspar Ave.
gers_id: 97ab6418-7397-4415-b503-5c5cfb788acb
overture_version: 2
status: finished
held_reason: null
lon: -105.93981310294117
lat: 35.684533367647056
eave_height_m: 10.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001468.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001468.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001468
sculpt: sculpt.py
anchor:
  lon: -105.93981310294117
  lat: 35.684533367647056
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000023000000a99c9bdb297c5ac0d73cfd56a1d74140677627e92b7c5ac0957549e6a2d741406c1c565d2c7c5ac06cba545ba0d741401966b2c92b7c5ac0672b2ff99fd7414072970ee72b7c5ac0ea23f0879fd741400785f70b2c7c5ac055acd0f69ed74140d185a28a2c7c5ac0bc630c079dd741404f7fac962a7c5ac021d390a79bd7414073b44f6c2a7c5ac0e6ce4c309cd74140047ba75d277c5ac0edf318e599d7414016736b2d277c5ac052b9895a9ad741403a35e1a8267c5ac0bd83e9c59ad741407065e487257c5ac08f53742497d74140ca9c7818247c5ac0772b4b7496d74140127d8857237c5ac0301d291197d74140245e4315237c5ac0b89ed78e98d741408f45e405227c5ac03592a92798d74140d81423a61f7c5ac0e884d04197d74140ccf6d7e11e7c5ac0862238899cd7414032d989dc1d7c5ac09a609390a3d74140a288fb7e207c5ac01d531caca4d74140a243e048207c5ac0abd9b91fa6d74140d798219f217c5ac0ab07cc43a6d7414036e675c4217c5ac01d397760a5d7414094ced1f4237c5ac0e7954627a6d74140cab3812a247c5ac01d531caca4d74140cf59b09e247c5ac023861dc6a4d74140e120c610257c5ac013279c82a1d74140f3b9c95e257c5ac01904b1c79fd741401d0b653c257c5ac03df438679fd74140cf0e5df5257c5ac0af8108cc9ed7414069465046267c5ac06d6468869ed7414028e1f890267c5ac08b7d13549ed74140f6c3190d2a7c5ac0194630c4a0d74140a99c9bdb297c5ac0d73cfd56a1d74140
  bbox:
  - -105.9402186
  - 35.684279
  - -105.9393226
  - 35.6847615
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001468 — New Mexico Supreme Court Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1935-37 PWA Territorial Revival, Y-plan: three-story stepped core flanked by two-story stepped wings at oblique angles, brick faced cream stucco, brick coping/sills, brass Zia-symbol double doors under columned portale facing west to Don Gaspar Ave, steel casement windows single/paired, balconies, three-story 1964 east addition, law-library rear wing with ribbon casements. Photos 1-3,5 viewed (front, entry, Zia window).

Nomination availability: Text digitized and read (Section 7); Photos digitized and viewed. Mapillary not used.

## Match decision

Chosen GERS `97ab6418-7397-4415-b503-5c5cfb788acb` v2, score 111.1, dist 0.0 m,
area 2406 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen top GERS, score 111.1 point-in-footprint, name-sim 0.84 'New Mexico Supreme Court', area 2406m2; Y-plan plus east addition fills footprint. No reassignment.
Anchor = footprint ring vertex-mean (-105.93981310294117, 35.684533367647056), never the NRHP point
(-105.93968754199994, 35.684427164000056).

## Model / stages / palette / heights

1. Massing: Y-plan stepped core and wings plus east addition massing. Envelope 49.1×74.5 m at 90° in footprint frame, centre offset (-1.5,-3.8) from anchor.
2. Openings/features: Casement rows on three floors, brass entry.
3. Refinement: Brick coping band, portale columns, inscription band.

Heights eave 10.5 m / total 11.0 m: Three-story core / two-story wings from Section 7; Overture height 7.30m is wing-scale and not used for core.
Gaps/inference: Oblique Y wings approximated as stepped rectangular wings in footprint frame; Zia door/window ornament not modelled beyond inscription band.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Enlarged columned west portale (6 massive columns, beam), Zia disc window and larger brass doors, wing balconies with rails, brick coping + stepped parapet tiers on core/wings, brick sills; roof caps lightened to pale flat roofs. East addition left plain/demoted relative to stepped core.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 01001468 New Mexico Supreme Court Building (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`01001468-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3/2.5/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Columned west portale/Zia doors and balconies are token; stepped Territorial massing reads as plain slabs
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Y-plan stepped core/wings and east addition fill the named point-in-footprint trace (2406 m2, score 111.1). Flat caps are correct in form but dark roof material dominates; steel casements are sparse small punches, brick coping/sills and Zia entry barely read in any azimuth.

## Re-judge (stage 5)
Candidate hash-identical to rounds/stage-5.gltf; 4-azimuth render (judge-nm11-re) vs cache-nm11 contact photos. Columned west portale, Zia disc/brass doors, balconies, brick coping/stepped parapets now read (az215); pale flat roofs and explicit wall baseColorFactor x texture. East slab elevations still sparse/blank.
Re-judge scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: East-addition elevations remain near-blank slabs with sparse small casements
footprintProblem: none
