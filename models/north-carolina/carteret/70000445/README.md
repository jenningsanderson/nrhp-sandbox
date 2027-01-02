---
nrhp_ref: '70000445'
name: Fort Macon
state: north-carolina
county: carteret
city: Atlantic Beach
address: Bogue Point, on Fort Macon Rd., 4 mi. E of Atlantic Beach
gers_id: 64c4a622-55c8-4e1e-a062-327a436b9764
overture_version: 2
status: held
held_reason: complex fort citadel; footprint is whole pentagon, parade modelled open,
  ditch/earthwork excluded
lon: -76.67881868
lat: 34.69620597
eave_height_m: 7.3
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000445
  sah_archipedia: https://sah-archipedia.org/buildings/NC-01-031-0044
  ncpedia: https://www.ncpedia.org/fort-macon-state-park
sculpt: sculpt.py
anchor:
  lon: -76.67881868
  lat: 34.69620597
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000200000010000000dfae4d196e2b53c0f4a8f8bf235941408c5132946e2b53c0173724a424594140aef02e17712b53c0285426eb26594140e9a91fe5712b53c05762f94e275941403da87ae8712b53c0813dcb982759414048c08d39742b53c06e84ea8b29594140b6aee29e782b53c08725d4c21b594140398dfee1782b53c01d339aa61959414093ef085d782b53c07784d38217594140195cce00722b53c0b7369e190e59414061fa5e43702b53c04bea0434115941401460b3b76f2b53c086e8103812594140330c699e6d2b53c01eb5d320165941405d46fb696d2b53c0233ec10f185941402d358ccc6d2b53c0f46679c322594140dfae4d196e2b53c0f4a8f8bf2359414009000000d39e37ba6f2b53c0717fe48c17594140610b30e2712b53c0676d09af13594140174dc2e0752b53c0a6ba8097195941401d80c3fa752b53c075d487e41a5941405a5fc9fa722b53c053697a3f2459414002c41330702b53c0d70b4ff921594140d3cc49de6f2b53c031cd19f620594140205388916f2b53c0118b187618594140d39e37ba6f2b53c0717fe48c17594140
  bbox:
  - -76.6792531
  - 34.6957428
  - -76.6785531
  - 34.6965804
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: complex fort citadel; footprint is whole pentagon, parade modelled
    open, ditch/earthwork excluded
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: f822895a-9030-4139-b882-fcada65fef88 F2
  rejudge_agent: 8773f098-1db1-4d51-a71b-31ec149111a8 RJ2 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000445 — Fort Macon

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

1834 Third System coastal fort: irregular pentagon of locally manufactured brick/stone, 26 vaulted casemates around central parade ground, outer walls average 4.5 ft thick and ~24 ft (7.3 m) high, perimeter ditch/moat with bridges NE/SE, terreplein/roof over casemates reached by two stone stairways, designed for 51 seacoast cannon, sunken profile. NPS PDFs not digitized; SAH Archipedia + NCpedia/state-park text extracts used (cited); no photos viewed. COMPLEX: footprint is the whole fort citadel (2,556 m2), modelled as outer+inner casemate ring with open parade; ditch/covertway/earthwork outside footprint not modelled.
Evidence quality: web text extracts SAH Archipedia/NCpedia (NPS not digitized); no photos viewed. Mapillary not used.

## Match decision

Chosen GERS `64c4a622-55c8-4e1e-a062-327a436b9764` v2, score 61.2, dist 3.8 m,
area 2556.3 m², sources OpenStreetMap.
score 61.2, dist 3.8 m, name-sim 1.00 'Fort Macon', area 2556.3 m2 irregular pentagon; Coastal Education Center (2167 m2, 140 m) rejected by name. Identity certain; complexity flagged.
Anchor = footprint ring vertex-mean (-76.67881868, 34.69620597), never the NRHP point
(-76.67873361199997, 34.69604665500003).
Identity held: complex fort citadel; footprint is whole pentagon, parade modelled open, ditch/earthwork excluded.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 0°, 64.1×92.6 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.
5. Fix round (stage-5, judge HELD 3.3): inner casemate ring is now the footprint's actual courtyard hole (both WKB rings parsed), exactly 26 casemate arches over the five long hole edges (4/6/7/3/6), terreplein cap resampled between outer wall and hole at 7.3 m; invented gun blocks, parade flagpole/box removed -- nothing above the 7.3 m parapet/total height.

Heights eave 7.3 m / total 7.3 m inferred from documented storey
count and form (Overture height: None). Palette WALL [0.55, 0.36, 0.3, 1],
ROOF [0.45, 0.42, 0.38, 1], ACCENT [0.3, 0.28, 0.26, 1], texture brick.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — carteret/70000445 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3.5/2.5/2.5/3.5/4.5 = 3.3
Verdict: HELD
Largest discrepancy: Casemate arches number 33 by the counts list, not the documented 26, on an inner ring scaled 0.60 rather than the footprint's actual courtyard hole; invented gun blocks and a 13.5 m flagpole (above the 7.3 m total) distort the silhouette.
footprintProblem: none

## Critique
Massing/roof: irregular-pentagon outer wall at documented ~24 ft with open parade and flat terreplein cap captures the sunken Third System form; ring thickness/parade proportions unverified against the hole ring. Openings: inner arches present but over-counted and arbitrarily distributed; outer wall has no entrance/embrasures. Features: no ditch/moat, bridges, or two stone stairways; gun emplacement blocks every other edge and parade flagpole/box are inference presented as form. Materials: brick walls and muted terreplein plausible. Footprint: name-sim 1.00, 2,556 m2 pentagon — identity certain, complexity is the issue, not the match.

## Regression / detail check
Regression/detail: stage-3 gun blocks/flagpole are complexity without cited evidence and break the low silhouette — remove or document. Arch regularity within edges is fine; count is not. Fix: 26 arches, inner ring from hole geometry, drop flagpole above parapet.

## Independent re-judge RJ2 (stage-5; did not sculpt or fix)

Evidence basis: README evidence (SAH/NCpedia extracts, NPS not digitized, no photos), sculpt.py inspection incl. both WKB rings (inner edge lengths 17.7/29.9/4.4/35.7/17.4/3.9/28.7/3.2 m), candidate.gltf identical to rounds/stage-5.gltf, render via pipeline/render_gltf_png.py. Scores: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3.5/3/3.5/4.5 = 3.6
Verdict: PASS
Largest discrepancy: Outer pentagon wall is completely blank -- no sally-port/entrance, embrasures, ditch/moat, bridges or two stone stairways -- and the terreplein is a featureless flat ring, so the fort reads as a walled parade rather than a defended citadel.
footprintProblem: none

Critique: Stage-5 fix verified: exactly 26 casemate arches (4/6/0/7/3/0/6/0, proportional to the long hole edges), inner ring is the footprint's actual courtyard hole, invented gun blocks and 13.5 m flagpole removed, nothing above the documented 7.3 m parapet. Massing: irregular pentagon, open parade and low sunken profile correct; ring cap resampling is uniform/featureless. Openings: arch count/rhythm now documented, outer openings absent. Features: parade/terreplein present, defensive/stair features omitted (ditch outside footprint, flagged). Materials: brick walls, muted terreplein plausible. Footprint: name-sim 1.00, 2,556 m2 pentagon with hole, identity certain.
Regression check: No regression vs stage-3 -- removal of undocumented gun blocks/flagpole and hole-rooted inner ring are strict improvements; arches regular within each edge, no complexity added without evidence; silhouette now correctly low/flat, no statue/spire/signage issue.
