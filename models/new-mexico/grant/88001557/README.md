---
nrhp_ref: '88001557'
name: Ritch Hall
state: new-mexico
county: grant
city: Silver City
address: 10th St. SE of Fleming Hall, WNMU
gers_id: 987e0ca5-b34c-4294-a1bc-0f0a792fd2e4
overture_version: 3
status: finished
held_reason: null
lon: -108.28198296
lat: 32.77661851
eave_height_m: 7.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001557.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001557.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001557
sculpt: sculpt.py
anchor:
  lon: -108.28198296
  lat: 32.77661851
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000f2c17cc30e125bc0018750a566634040b7c0d4850e125bc03fdfbb72626340400bae5eea0c125bc02dfe00b56263404092efada305125bc07a67fee263634040eb200ac105125bc01fe8b2e265634040cdf055e105125bc03c0f9315686340402a9c93cd0b125bc0e3c9c91f6763404077c311ff0b125bc0a05802846a634040d02280400c125bc0e5deb2f96e6340402865adfc0d125bc0e5828eb16e634040b1170ad80e125bc07a14538e6e634040d535a49b0e125bc05864856c6a6340400a911d650e125bc078ff69b466634040f2c17cc30e125bc0018750a566634040
  bbox:
  - -108.282156
  - 32.7764419
  - -108.2815942
  - 32.7768242
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001557 — Ritch Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1906 masonry/stucco two-story California Mission Revival dormitory + basement, hipped asphalt roofs exposed rafters, Mission arch over entrance, double door sidelites large arched transom recessed arch, L plan with 1950 south addition terra-cotta coat-of-arms facade (simplified), remodelled 1925/1948. Photo west facade viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `987e0ca5-b34c-4294-a1bc-0f0a792fd2e4` v3, score 61.1, dist 3.9 m,
area 1106.6 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name Ritch Hall.
Exact name nearest 3.9m score 61.1; L plan approximated main + wing, footprint 1107m2 includes addition.
Anchor = footprint ring vertex-mean (-108.28198296, 32.77661851), never the NRHP point
(-108.28193807299999, 32.77664747800003).
Footprint problem: L-plan/addition approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted 38×20 m main block on footprint axes
   (u at 90°, front at +v), roof hip, plus documented wings where present.
2. Openings/features: 9 front bays, 5 side bays, 2 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 7.6 m / total 9.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Mission arch rebuilt as full-height entrance piers with stepped arch head above roofline, recessed arched entrance, sidelites and transom; 1950 south addition given two floors of windows and coat-of-arms disc.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Mission arch rebuilt tall/wide with recessed entrance, sidelites and large transom; windows enlarged, centre-bay windows removed, hip steepened with exposed rafter tails, 1950 addition demoted, coat-of-arms enlarged.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
