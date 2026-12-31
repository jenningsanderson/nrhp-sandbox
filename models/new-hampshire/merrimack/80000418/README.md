---
nrhp_ref: 80000418
name: Upham--Walker House
state: new-hampshire
county: merrimack
city: Concord
address: 18 Park St.
gers_id: 628ba7ca-ffc5-4c5f-b570-2dd2a3da7162
overture_version: 2
status: finished
lon: -71.538300525
lat: 43.207555649999996
eave_height_m: 7.4
total_height_m: 11.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000418
sculpt: sculpt.py
anchor:
  lon: -71.538300525
  lat: 43.207555649999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000cbe660ec73e251c03065e080969a45405956f54d75e251c01e70b8ea959a45407d49192774e251c00ad00028909a45405354a29174e251c0a466b4fa8f9a4540183cf14174e251c0e72d686b8e9a45402a1dacff73e251c0ab9fed878e9a45408fb7a68a73e251c071033e3f8c9a4540d8e5a5ac70e251c0b8674c778d9a45406181f97571e251c08cf09b67919a4540ddf8c90773e251c0f1457bbc909a4540ee1b04c273e251c0b435c75e949a45407d7ac78473e251c0ba68c878949a4540cbe660ec73e251c03065e080969a4540
  bbox:
  - -71.5384097
  - 43.207405
  - -71.5381271
  - 43.207718
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c2fc7c91-0eed-4a44-ac20-2f3e8b979c73
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000418 — Upham--Walker House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1831 2.5-storey brick late-Federal dwelling, five-bay facade, gable roof with gables front/rear forming full pediment over principal (south) elevation, blind semicircular arch in tympanum enclosing sash+louvered fan, three chimneys, granite lintels/lug sills, granite portico (two tapered monolithic columns, single granite slab roof, wooden balustrade), arched doorway with sidelights/semi-elliptical fan, stone foundation/granite plinth, projecting cornice returning as pediment, wooden 2.5-storey wing + attached stable behind, shallow brick west bay. Photo 1 (south front) viewed: dark shutters.

## Match decision

confident: score 38.7, dist 1.3m, area 335m2; REJECTED near-tied 3934d9ff 1280m2 'New Hampshire State Library' at 2.8m by name/size, and State House/church candidates by name. Outline = main house (south, v -16..-2) + wing/stable (north, narrower); modelled as such. Chosen GERS `628ba7ca-ffc5-4c5f-b570-2dd2a3da7162` v2, score 38.7,
dist 1.3 m, area 335 m². Anchor = footprint ring
vertex-mean (-71.538300525, 43.207555649999996), never the NRHP point [-71.53836242399996, 43.20747219100008].
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination.
2. Openings/features: bay rhythm, doors, windows, dormers/towers/bays per Section 7/photos.
3. Refinement: cornices/bands, porches, chimneys, steps, documented ornament.

Eave 7.4m/total 11.1m: 2.5 storeys + tall pediment gable from Photo 1; Overture height 8.92m corroborates. Unseen elevations follow the documented rhythm; inferences are
flagged in the match decision / height note above.

## Judge reviews

# Judge review — 80000418 Upham--Walker House
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 4/4/4/3/4 = 3.80
Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Differentiate wooden wing/stable material from brick main house, add dark shutters and windows to blank west bay.
footprintProblem: none
Five-bay 2.5-storey brick late-Federal house with front/rear gables forming full pediment, tympanum arched sash/fan, granite portico slab on two columns with balustrade, cornice and granite plinth: matches text/photo.
Three chimneys in plausible side/rear positions; wing and stable behind and shallow west bay included in plan.
Wing/stable modelled in same brick material as main house (text: wooden wing/stable) and west bay is blank; dark shutters and door sidelights/fan absent.
Confident 1.3 m match, plan area ~ footprint 335 m2.
