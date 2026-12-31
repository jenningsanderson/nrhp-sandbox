---
nrhp_ref: '80000770'
name: Snowflake Stake Academy Building
state: arizona
county: navajo
city: Snowflake
address: Ballard and Hulet Aves.
gers_id: c0d9ca49-8750-47ac-a08c-b7bd75da1318
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned: nearest rejected one-story, 2nd candidate
  by height/depth'
lon: -110.0828085
lat: 34.5072628
eave_height_m: 10.2
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000770.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000770.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000770
sculpt: sculpt.py
anchor:
  lon: -110.0828085
  lat: 34.5072628
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004593d5be4a855bc08b485ee7f0404140131736b94e855bc08b485ee7f0404140131736b94e855bc0ab313212eb4041404593d5be4a855bc0ab313212eb4041404593d5be4a855bc08b485ee7f0404140
  bbox:
  - -110.0829299
  - 34.5071738
  - -110.0826871
  - 34.5073518
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity reassigned: nearest rejected one-story, 2nd
    candidate by height/depth'
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000770 — Snowflake Stake Academy Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

3.5-story random-ashlar rusticated sandstone academy 45x60ft, low hip roof bellcast eaves, central gabled dormer east slope, east front entry at 2nd level via portico (stone piers+Ionic columns, entablature, steps), round-arch windows flanking entry, 3-bay rectangular 3rd-level windows, N/S 3 windows/level, rear chimney + 1-story shed addition. Photo east viewed.

## Match decision

Chosen GERS `c0d9ca49-8750-47ac-a08c-b7bd75da1318` v2, score 24.8, dist 15.2 m,
area 438.2 m², sources OpenStreetMap, Microsoft ML Buildings. Nearest candidate rejected: 186m2 h3.5 one-story. Chosen 2nd score24.8 dist15.2m area438.2 h10.1, depth19.7m fits 60ft, height fits 3.5 stories; width22.3m oversize/merged west, main 45ft block modelled as subset, identity_held.
Anchor = footprint ring vertex-mean (-110.0828085, 34.5072628), never the NRHP point
(-110.08279231399996, 34.50748955100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.3×19.7 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): east portico scaled up (stone piers, four columns, deep entablature, wide steps), central gabled dormer enlarged to 2.6 m wide at the east wall plane, fenestration completed to three windows per level on N/S plus ground level, bellcast eave band widened. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 10.2 m / total 12.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000770 Snowflake Stake Academy Building

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: oversize/merged second-candidate footprint with identity held; east portico undersized and central gabled dormer buried in the hip roof
footprintProblem: merged

## Critique
3.5-story rusticated sandstone block with low hip roof, round-arch windows flanking a raised east entry, portico, steps, dormer and rear chimney/shed are attempted as a subset of a 438.2 m2 merged footprint (nomination 45x60 ft). Fenestration is sparse — no ground-level windows, two rather than three windows per level on N/S — and the Ionic portico/bellcast eaves do not read at photo scale. Nearest candidate was rejected; identity unverified.

## Regression / detail check
Windows regular but under-counted; silhouette hip correct, dormer/portico underscaled; chimney present.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: oversize/merged second-candidate footprint with identity held; east Ionic portico still undersized versus photo despite scaling
footprintProblem: merged

### Critique
3.5-story sandstone block, low hip/bellcast eave, enlarged central dormer, completed 3-per-level N/S fenestration, portico/steps and rear chimney/shed attempted.

### Regression / detail check
Fenestration/dormer regression improved, openings on walls; portico silhouette still small, dormer now visible, chimney present.
