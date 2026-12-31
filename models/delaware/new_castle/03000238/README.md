---
nrhp_ref: 03000238
name: Delaware Trust Building
state: delaware
county: new_castle
city: Wilmington
address: 900-912 N. Market St.
gers_id: bc5e2019-6663-4816-9e2e-44107665a786
overture_version: 1
status: held
lon: -75.5467627
lat: 39.7428601375
eave_height_m: 50.0
total_height_m: 76.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000238.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000238.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000238
anchor:
  lon: -75.5467627
  lat: 39.7428601375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000871cb68803e352c04ccba3761adf4340bb54b65906e352c09de227c412df4340ba5faa3efce252c06c9159620adf4340ce1b2785f9e252c0505f854a12df434050c6f830fbe252c043215dc713df43402d27fcadf8e252c0b1ec38341bdf43407e86dcb1fde252c0a84b6b781fdf4340a1f7c61000e352c0dc4944f817df4340871cb68803e352c04ccba3761adf4340
  bbox:
  - -75.5472626
  - 39.7425044
  - -75.5464282
  - 39.7431479
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000238 — Delaware Trust Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: 13-storey U + 22-storey centre tower, 15/15/14 registers, limestone 2-storey+mezzanine base, buff brick shaft, arched top tripartite windows, 3 monumental arched Market entrances. Photos: Market/9th/north elevations viewed.

Identity confidence: medium-high (identity by corner/address/form; Overture name conflicts, footprint incomplete). Chosen GERS bc5e2019-6663-4816-9e2e-44107665a786 v1,
score 41.2, dist 13.3 m, area 2682.7 m2,
Overture height 54.0, sources ['OpenStreetMap'], name "Louis A. Redding City/County Building",
evidence ['dist 13.3m', "name-sim 0.58 'Louis A. Redding City/County Building'"]. NRHP point [-75.54725437299999, 39.743012477000036] (never the anchor).
Match decision: Top candidate kept, score 41.2, dist 13.3 m, area 2682.7 m2, despite Overture name 'Louis A. Redding City/County Building' — corner (NE 9th/Market), address and register lengths converge; name conflict flagged. Footprint T-shaped, missing NW/NE U arms vs nomination/photos; arms restored within footprint bbox, footprint_problem flagged.
Anchor = footprint ring vertex-mean (-75.5467627, 39.7428601375), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/parapets/chimneys/porches as documented; lettering not modelled.

Heights: eave 50.0 m, total 76.0 m. 13-storey main block cornice 50 m (2-storey+mezzanine limestone base ~9.5 m + shaft), 22-storey centre tower 76 m, from Sec.7 storey counts + Photos; Overture height 54 m/floors 11 not used as total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 (fix round)
Judge HELD (3.0): centre tower oversize plain slab, no mullions/stepped
crown, north arm-end slot windows. Fix: tower plan reduced 25x30 m to
19x22 m (light courts to U arms/north alley, Photos #7-8), curtain-wall
vertical mullions + floor bands on all tower faces, stepped crown
(setback tier 70.4-73.6 m + penthouse to 76 m); north arm ends now
regular 3 registers x 9 shaft floors + base + arched top storey (slot
windows removed); courtyard arm faces given regular 8-register shaft
windows. Regression check: 15/15/14 primary registers, arches, cornices
and silhouette heights unchanged; added complexity only where
nomination/photos show regular fenestration/multi-light tower.
candidate.gltf rebuilt no-args, copied byte-identical to
rounds/stage-5.gltf; render checked vs Photos #7-8.

## Judge reviews

# Judge — 03000238 (New Castle tranche NJ1, independent judge, did not sculpt)

Final scores: 3/3/3/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Centre tower is an oversize plain dark slab filling the U courtyard, with no curtain-wall mullions or stepped crown, and north arm ends have single 27 m slot windows instead of regular registers.
footprintProblem: too-small

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC1) and candidate.gltf render in judge-scratch-NJ1/03000238.png. Note: flat renderer shows textured walls as tan and painter-sort artifacts on large roof triangles; materials judged from sculpt.py palette/texture, geometry from render + code.

Justification: Massing: 13-storey U + 22-storey centre tower and limestone base/buff shaft are present, but tower plan (25x30 m) fills courtyard and reads as a slab vs the narrower multi-light tower in Photos #7-8. Openings: 15/15/14 primary registers, arched top storey and three arched Market entrances are regular and correct in count; north three-register arm ends are single tall slots (regression) and tower has only floor bands, no lights. Features: dentilled/belt/crowning cornices and granite watertable present; tower crown/setbacks absent. Materials: buff brick, limestone trim, dark glass tower match text/photos (wall texture not visible in flat render). Footprint: chosen polygon is T-shaped, missing NW/NE U arms, so restored arms extend beyond the footprint within its bbox; Overture name conflicts ('Louis A. Redding City/County Building').

Identity confidence: medium-high — NE 9th/Market corner, address, square 15-register extent and U+tower form converge; name conflict and incomplete footprint prevent high confidence.

## Re-judge — stage 5 (NR9, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: The chosen footprint is T-shaped and missing the NW/NE 13-storey U arms, so the restored arms extend beyond the footprint (within its bbox) and the Overture name conflicts ("Louis A. Redding City/County Building").
footprintProblem: too-small

Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass requires mean >=3.5 and footprint >=3, so HELD on footprint despite stage-5 improvements. Candidate (= stage-5, byte-identical) rendered to judge-scratch-NR9/03000238.png (trim primitive omitted in scratch render after full-renderer timeouts under parallel load; trim mullions/cornices/base verified in sculpt.py) and compared with cache-NC1 Text/Photos sheet and prior JUDGE.md. Stage-5 fix verified: centre tower reduced 25x30 m to 19x22 m with light courts to the U arms, curtain-wall vertical mullions and floor bands on all tower faces, stepped crown (setback tier + penthouse to 76 m); north arm ends now regular 3 registers x 9 shaft floors + base + arched top storey, slot windows gone; courtyard arm faces regular 8-register shaft windows. Regression check: 15/15/14 primary registers, arched top tripartite storey, three monumental arched Market entrances, cornices and 50/76 m silhouette heights unchanged; tower still reads as a dark slab with trim mullion lines rather than punched multi-light masonry, and courtyard/east-base fenestration is partly inferred. Materials judged from palette/baseColor, not flat-render tan wall: WALL buff [0.72,0.62,0.48] brick texture, trim limestone [0.88,0.83,0.72] base/cornices/mullions, roof/granite [0.30,0.32,0.36], accent dark glass [0.16,0.20,0.26] tower.
Identity confidence: medium-high — NE 9th/Market corner, address, square 15-register extent and U+tower form converge; name conflict and incomplete footprint prevent high confidence.
