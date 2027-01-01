---
nrhp_ref: 83001318
name: Canon City Municipal Building
state: colorado
county: fremont
city: Canon City
address: 612 Royal Gorge Blvd.
gers_id: cb6fba43-e89b-424b-99de-1ebee6c02fad
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.23853452
lat: 38.44925128
eave_height_m: 3.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001318
sculpt: sculpt.py
anchor:
  lon: -105.23853452
  lat: 38.44925128
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bf9360bb454f5ac0c368b16f823943403c1169c0454f5ac0b90e1f227f394340b94cf2c8444f5ac06610c41e7f394340248d1bc8444f5ac012cab1ab7f3943402be0f9a0424f5ac0d70d25a47f3943403701e19e424f5ac071ccb227813943406c87d052434f5ac02f0b372a81394340e4e8e04f434f5ac09fa63bf48239434066ad5747444f5ac0f3a496f782394340fb6c2e48444f5ac046eba86a82394340bf9360bb454f5ac0c368b16f82394340
  bbox:
  - -105.2386323
  - 38.4491919
  - -105.2384412
  - 38.4493093
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001318 — Canon City Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; weak/assumptive match identity; municipal building columned entry. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The building is somewhat severe in appearance and given a formality by a twostory terra cotta portico supported by four reeded piers enclosing the recessed entrance area.The cornice of the entablature (with dentils in the center section) extends around the advanced pavilions, giving the building a classical feeling. The brick surface of the pavilions is relieved by three ornamental terra-cotta rectangular blocks placed just under the cornice and set on a terra cotta band which extends across the slightly raised center section. The slightly sloping hipped roofs of the projecting pavilions relieve the flatness of the roofline. Original lighting fixtures, wrought iron work and arched passages still remain in these public spaces. Designed by Eugene Groves (listed in the Denver business directories for the period 1914-1940s) and erected in 1927, the low brick building is classical in composition, but Moderne in its plain surfaces and two dimensional detailing. The flanking pavilions are cubic units punctuated by a single bay.

## Match decision

Chosen GERS `cb6fba43-e89b-424b-99de-1ebee6c02fad` v2, score 30.9, dist 9.1 m,
area 158 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT 56m2 top slice (too small for municipal building in photo); chosen largest near footprint, footprint fragmented.
Anchor = footprint ring vertex-mean (-105.23853452, 38.44925128), never the NRHP point [-105.23833685699998, 38.449227921000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.1×14.2 m block on footprint axes
   (u at 89.5°, front at +v), flat roof per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch; municipal building columned entry.

Heights eave 3.6 m / total 4.3 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick/stone walls [0.62, 0.5, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 83001318 Canon City Municipal Building

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2/1.5/3/2.5 = 2.20 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: two-story terra-cotta portico and flanking pavilions missing; fragmented footprint too small
footprintProblem: too-small
