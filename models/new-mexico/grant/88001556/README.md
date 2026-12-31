---
nrhp_ref: '88001556'
name: Light Hall
state: new-mexico
county: grant
city: Silver City
address: N side of College Ave. at B St., WNMU
gers_id: caa8c2a1-dd22-4a1b-8dee-02c023bc447c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.2828987
lat: 32.77553081
eave_height_m: 7.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001556.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001556.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001556
sculpt: sculpt.py
anchor:
  lon: -108.2828987
  lat: 32.77553081
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000a480fe8c1c125bc090189870436340405006a2821e125bc07e65efd643634040d800b6cd1e125bc04a16e6f3406340403260240f1f125bc0d48f977f3e634040c2ca57b81b125bc034e087de3d634040d0f7ae9c18125bc06ab1ca3b3d63404088d51f6118125bc0749bcb683f634040e881340818125bc073bd6da6426340409f11b6e919125bc0784c930843634040b1378cdd19125bc0434d3e874363404011cd977219125bc035a781d5476340403b7df3d118125bc0db7525b8476340405fc99fb918125bc0d584a39a486340406441bc0919125bc0e1bc93aa48634040704b9af518125bc0511619784963404028db1bd71a125bc063af1cc6496340402ddad2591c125bc0100de60a4a634040800640811c125bc07c53477d486340402762b6091c125bc07620466348634040862238891c125bc02506819543634040a480fe8c1c125bc09018987043634040
  bbox:
  - -108.2831457
  - 32.7753062
  - -108.2827168
  - 32.7756971
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001556 — Light Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1928 two-story painted brick Renaissance Revival library/auditorium, T-shaped, truncated hipped asphalt roof gabled dormer louvers exposed rafters, 6/6 double-hung brick/continuous sills, double entry arched 8-lite transom cast-concrete entablature round pilasters keystone arch, auditorium triple double doors brick pilasters, round recessed panel north end. Photo south facade viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `caa8c2a1-dd22-4a1b-8dee-02c023bc447c` v4, score 25.0, dist 121.0 m,
area 1031.1 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name Light Hall.
Top candidate named Fleming Hall (duplicate/wrong) rejected; reassigned to exact-name Light Hall footprint 121m from NRHP point (campus point offset).
Anchor = footprint ring vertex-mean (-108.2828987, 32.77553081), never the NRHP point
(-108.28273115999997, 32.77689011100006).
Footprint problem: NRHP point offset; T-plan approximated, footprint 1031m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted 36×18 m main block on footprint axes
   (u at 180°, front at +v), roof hip, plus documented wings where present.
2. Openings/features: 11 front bays, 5 side bays, 2 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 7.8 m / total 10.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Front windows regrouped as dense tall grouped 6/6 pairs on both floors with continuous sills; entry pilasters + full entablature enlarged; dormer louvers, auditorium triple doors and north round panel added.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Grouped 6/6 windows enlarged both floors, dormers enlarged, rear auditorium wing given tall windows both floors/sides, entry transom added.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
