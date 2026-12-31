---
nrhp_ref: '01000414'
name: Sully County Courthouse
state: south-dakota
county: Sully
city: Onida
address: Main and Ash Sts.
gers_id: ef812c78-c010-4bed-becf-ceafde045851
status: held
held_reason: candidate #2 chosen (top too small) - identity/footprint unverified
footprint_problem: wrong-shape
lon: -100.06654906666667
lat: 44.70592005
eave_height_m: 11.0
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000414
sculpt: sculpt.py
anchor:
  lon: -100.06654906666667
  lat: 44.70592005
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate #{'gers': 'ef812c78-c010-4bed-becf-ceafde045851', 'version': 4, 'score': 14.1, 'distM': 25.9, 'areaM2': 330.7, 'height': 3.170597791671753, 'floors': None, 'name': None, 'sources': ['Microsoft ML Buildings'], 'evidence': [], 'outline': [[-100.0666489, 44.7059907], [-100.0666492, 44.7059194], [-100.0666277, 44.7059193], [-100.0666281, 44.7058507], [-100.0663706, 44.7058501], [-100.0663699, 44.7059901], [-100.0666489, 44.7059907]], 'wkb_hex': '010300000001000000070000001f74bff9430459c0dce33be75d5a46407e9301fb430459c0544e20915b5a46407e20d4a0430459c0bf8e49905b5a4640a89f81a2430459c0ea2dd450595a46409e1a796a3f0459c06db0cb4b595a4640157c89673f0459c05f6633e25d5a46401f74bff9430459c0dce33be75d5a4640', 'centroid': [-100.0665047, 44.7059218]})
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000001f74bff9430459c0dce33be75d5a46407e9301fb430459c0544e20915b5a46407e20d4a0430459c0bf8e49905b5a4640a89f81a2430459c0ea2dd450595a46409e1a796a3f0459c06db0cb4b595a4640157c89673f0459c05f6633e25d5a46401f74bff9430459c0dce33be75d5a4640
  bbox: [-100.0666492, 44.7058501, -100.0663699, 44.7059907]
quality:
  verdict: HELD
  score: 3.60
  footprint_fit: 2.5
  massing_roof: 4.0
  openings_bays: 3.5
  features: 4.0
  materials: 4.0
  held_reason: candidate #2 chosen (top too small) - identity/footprint unverified
  note: ship everything, quality noted; iterate up to 10 while improving
  review_status: independent re-judge 81a3f36f-e636-4b00-9e32-1efbeb6546a0 2026-12-31 (stage 5, see JUDGE.md)
publishable: false
---

# 01000414 - Sully County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate = stage 5, sha256 57294453fc7309d9af3e0f6970552b1fd0ae743e27d04a6bbc39d9470bb52ef1, hash-verified equal to `rounds/stage-5.gltf`). Rounds 1-3 and 5 saved in `rounds/`. Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary imagery used (nomination evidence sufficient; no attribution owed). Status: **held** (HELD, mean 3.60, independent re-judge 2026-12-31 stage 5, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first 2026-12-31 to the shared South Dakota NPS cache (`01000414-Text.pdf`, `01000414-Photos.pdf`; extracted text read, photo pages rendered and viewed). 1912 Neo-Classical Revival 3-story stone courthouse, facade north: rusticated stone 1st story, Bedford stone facing, flat roof, central cupola/clock tower with belfry and dome, portico with pediment (Sully County 1911) on 2 Ionic + 2 Tuscan columns, Palladian window above entry, projecting central bays all elevations, belt course, dentil entablature. MATCH: top candidate 44942f2f (81m2, 12.4x6.6m) rejected - far too small for 3-story courthouse in photos; candidate #2 ef812c78 (331m2, 22x15.5m, 25.9m) chosen as size/orientation-convergent, identity unverified, held. No Mapillary used.

## Match decision / footprint evidence

Chosen candidate #{'gers': 'ef812c78-c010-4bed-becf-ceafde045851', 'version': 4, 'score': 14.1, 'distM': 25.9, 'areaM2': 330.7, 'height': 3.170597791671753, 'floors': None, 'name': None, 'sources': ['Microsoft ML Buildings'], 'evidence': [], 'outline': [[-100.0666489, 44.7059907], [-100.0666492, 44.7059194], [-100.0666277, 44.7059193], [-100.0666281, 44.7058507], [-100.0663706, 44.7058501], [-100.0663699, 44.7059901], [-100.0666489, 44.7059907]], 'wkb_hex': '010300000001000000070000001f74bff9430459c0dce33be75d5a46407e9301fb430459c0544e20915b5a46407e20d4a0430459c0bf8e49905b5a4640a89f81a2430459c0ea2dd450595a46409e1a796a3f0459c06db0cb4b595a4640157c89673f0459c05f6633e25d5a46401f74bff9430459c0dce33be75d5a4640', 'centroid': [-100.0665047, 44.7059218]} `ef812c78-c010-4bed-becf-ceafde045851` v4, area 331 m2, distance 25.9 m from NRHP point, Overture release 2026-12-16.0. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point; anchor unverified. footprintProblem: `wrong-shape`.

## Stages

1 Massing: 3-story block + projecting central bays, flat roof, cupola/belfry/dome. 2 Openings: north portico columns/pediment, entry, Palladian window, 3-floor window rhythm, belfry/clock. 3 Materials: rusticated base bands, belt course, dentil entablature, pilasters, steps.

## Palette / heights

Heights photo-estimated from nomination photos (no reliable Overture height used): eave 11.0 m, total 17.2 m. Colours from nomination materials/photos as recorded in `sculpt.py`.

## Gaps / unmodelled

Interior out of scope. Exact dimensions, window counts where photos are obscured, and any footprint split/identity inference noted above are unverified; judge should weigh the match evidence and footprintProblem. Iteration continues after judging (up to 10 rounds while improving).

## Judge reviews

Independent judge fdd7e071-00f7-48af-84b5-2bcd44a896ca 2026-12-31 (did not sculpt), stage 3: massing/roof 3.5, openings/bays 3.5, features 3.0, materials 4.0, footprint fit 2.5; mean 3.30; verdict **HELD** (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Cupola silhouette wrong: render pointed cone spire with side clock disc vs Section 7/photos belfry below clock cupola with dome (clock all 4 sides) + parapet balustrade; footprint is candidate #2 (top rejected too small), identity unverified. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, fix agent — not judge)

Pointed cone replaced by a domed clock cupola over the belfry: square clock stage with clock discs on all four sides, cornice, sphere dome and ball finial; parapet balustrade added around the flat roof; Palladian window enlarged with surround and keystone arch, legible behind/above the portico; belt/entablature/rustication continued across projecting bay faces and rear/side window patterns completed per Section 7. Candidate #2 identity/size remains unverified. Regression/detail: az -45/135 checked, dome-vs-spire defect fixed, inscription still not modelled (noted).

Clean final `sculpt.py` (no stage parameter) builds stage 5: `candidate.gltf` sha256 `57294453fc7309d9af3e0f6970552b1fd0ae743e27d04a6bbc39d9470bb52ef1` = `rounds/stage-5.gltf` (hash-verified). `render.png` re-rendered and viewed. Quality scores above are the stage-5 independent re-judge scores (mean 3.60, HELD); stage-3 mean was 3.30. No index edits in this round.
