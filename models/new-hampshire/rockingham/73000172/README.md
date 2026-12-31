---
nrhp_ref: 73000172
name: Portsmouth Public Library
state: new-hampshire
county: rockingham
city: Portsmouth
address: 8 Islington St.
gers_id: 14e36d4b-c9f6-4ee4-9da6-e451be03e480
overture_version: 2
status: held
lon: -70.76083949166666
lat: 43.07538734166667
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000172
sculpt: sculpt.py
anchor:
  lon: -70.76083949166666
  lat: 43.07538734166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006433d131b1b051c00db55cecac894540d929b1c6b4b051c06d814e52aa894540aad95e66b3b051c069465046a689454009241752b4b051c03adc589aa589454087c1fc15b2b051c08b636e089f8945405815866db0b051c07ec9213da089454034812216b1b051c083520f2ca2894540c444decdaeb051c0b2fe85d4a3894540a6f7e868b0b051c0e5a37b8ca88945402e7c3320b1b051c00966f107a88945407cbaba63b1b051c0aa4313cda8894540f37d271cb0b051c0c7cc4fbba98945406433d131b1b051c00db55cecac894540
  bbox:
  - -70.7610337
  - 43.0751658
  - -70.7606692
  - 43.0755897
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; shared merged complex with 73000168 Benedict House modelled
  once here
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; shared merged complex with 73000168 Benedict House modelled
    once here
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving; host ref
    for shared 73000168, README finalized manually after finalize_county grouping
    skip
---

# 73000172 — Portsmouth Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Evidence: NPS Text Section 7 + Photos viewed for Library/Academy; Benedict House (73000168, 30 Middle St) Text read, Photos NOT digitized. Academy: 2-story brick, granite foundation, rectangular + narrow rear ell, 7-bay Islington front, marble stringcourse, central 3-bay pavilion projecting 4in with low pediment + small arched tympanum window, arched north/east doorways flat entablatures engaged Ionic columns, low-pitched hip roof, 2 chimneys north elevation, 2 ridge skylights, marble lintels/sills. Benedict (connected 1954, west/south part of same merged footprint): 3-story Flemish-bond brick, low hip, 2 chimneys north/rear, 5-bay facade, arched door sidelights elliptical fanlight, semicircular Ionic portico, Palladian window above in arched recess, wooden cornice, large brick west wing added pre-1850/1860s-70s. Model = whole merged complex, Academy host ref.

## Match decision

MATCH confident shared/merged: point-in-footprint score90 dist0 area721.9m2 for BOTH 73000172 and 73000168 (joined complex); sculpted once here, 73000168 reported shared. Identity of sub-blocks by facade width/orientation: Academy 19.9m 7-bay north front, Benedict 12.6m 5-bay south front. Chosen GERS `14e36d4b-c9f6-4ee4-9da6-e451be03e480` v2, score 90.0, dist 0.0 m, area 721.9 m².
Anchor = footprint ring vertex-mean (-70.76083949166666, 43.07538734166667), never the NRHP point [-70.76079070999998, 43.07550415600008].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination and photo.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, portico/steps/pilasters as documented; lettering not modelled.
5. Fix round addressing judge's largest discrepancy: Benedict/Penhallow west wing fenestrated on west/south/north faces (was blank 24.8m block), Benedict east face and Academy rear/connector openings added, Academy pediment rebuilt as low triangular tympanum with small arched window on 3-bay pavilion, Palladian sidelights and fuller semicircular portico, chimneys brick. Shared complex with 73000168 as before. Awaiting re-judge.

Academy eave 7.4/total 9.6m, Benedict eave 9.6/total 11.2m (model max) from story counts + photo proportion; Overture height 7.41m corroborates Academy eave. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient for the Academy; Benedict photos not digitized, its form from Text Section 7.

## Judge reviews

# Judge review — 73000172 Portsmouth Public Library
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Benedict/Penhallow west wing is a large blank block and Academy pediment is a roof-slice pyramid; fenestrate wing, rebuild pediment as low triangular tympanum on the 3-bay pavilion
footprintProblem: complex
Shared merged complex judged once here for 73000172+73000168: both point-in-footprint, Academy 7-bay/2-story and Benedict 5-bay/3-story sub-blocks, low hips, chimneys and skylights are present.
Academy arched centre door, stringcourse/cornice bands and east openings follow Section 7/photos; Benedict Palladian arch and semicircular portico are only crudely suggested.
West wing (24.8 m deep) has no openings at all and connector/rear ell is generic, so the complex reads as three blank-roofed slabs from most angles.
Brick/marble palette is right; footprint fit is inherently complex/merged, not wrong-building.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Benedict west-wing fenestration is an invented regular 6-bay rhythm with no Benedict photos digitized; complex still reads as joined slabs with a generic connector
footprintProblem: complex
Fenestrating the blank 24.8 m west wing on three faces, adding Benedict-east and Academy-rear/connector openings, rebuilding the Academy pediment as a low tympanum with arched window, Palladian sidelights, fuller semicircular portico and brick chimneys all address the prior review.
Improvement vs prior mean 3.20; regression check: openings are regular, but the wing rhythm is complexity without direct evidence — better than blank, still unverified.
Held below the bar on massing/features: shared merged complex (73000172+73000168) with crude portico disc and slab connector.
