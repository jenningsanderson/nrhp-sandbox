---
nrhp_ref: '100000908'
name: Adams, Abram A., House
state: idaho
county: latah
city: Juliaetta
address: 191 State St.
gers_id: a771c6c0-90f1-46d4-a98a-89bf1ef73cb2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.709743575
lat: 46.57680125
eave_height_m: 7.3
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000908.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000908.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000908
sculpt: sculpt.py
anchor:
  lon: -116.709743575
  lat: 46.57680125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bcadf4da6c2d5dc06281afe8d64947405d154d0c6e2d5dc0f94cf6cfd3494740463877056c2d5dc059897956d249474070308ad46a2d5dc0c2bd326fd5494740bcadf4da6c2d5dc06281afe8d6494740
  bbox:
  - -116.7098418
  - 46.5767315
  - -116.7096454
  - 46.576871
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000908 — Adams, Abram A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1906 castellated Gothic Revival, two-story rectangular 40x30ft, rusticated concrete block, square parapet profiles/merlons, smooth concrete quoins and string courses at window heads/sills, east facade centered recessed entry with covered porch on block posts + curved porch, full-light door, seven one-over-one sash on east (first floor 4x6ft), west kitchen entrance with flat rolled-asphalt porch roof, concrete basement. Photos show grey block, red porch roofs, crenellated parapet.

## Match decision

Nearest candidate 126m2 rotated rectangle matches documented 12.2x9.1m/111m2 plan; rejected 257m2 block S as neighbour. Frame along facade width, front SE. Chosen a771c6c0-90f1-46d4-a98a-89bf1ef73cb2 v4, score 13.6, dist 26.4 m,
area 126.5 m2. Anchor = footprint ring vertex-mean (-116.709743575, 46.57680125),
never the NRHP point (-116.70935821499995, 46.576690674000076).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 62 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 7.3 m / total 8.1 m from nomination form, documented
dimensions and photo proportion. Wall [0.58, 0.55, 0.5, 1], roof [0.55, 0.16, 0.12, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

Stage-5 fix (judge 3.00, largest discrepancy: recessed entry/setbacks lost, merlons over-regular, curved porch flattened, block too dark): frame corrected to footprint long edge (62deg, was 32deg diagonal); stepped plan with documented 30in north / 42in south setbacks and 3ft-deep, 8ft-wide recessed east entry bridged above the porch; seven east sash (2 first + 3 second + 2 basement), four sash per side elevation; curved porch as semicircular deck + shallow cone roof on block posts; irregular square merlons with taller corners over stepped parapet, flat roof inset; smooth quoins and string courses seated; block lightened to [0.58,0.55,0.5]; undocumented chimney removed. Seated proud plain-sash openings (dark glazing, no fan/X muntins); wall baseColorFactor over light ashlar texture. FOOTPRINTS/anchor unchanged, footprintProblem: none. Candidate = `rounds/stage-5.gltf`; held pending re-judge.

Stage-6 fix: oversized flat red oval porch replaced by shallow rectangular red slab on block posts with semicircular deck edge, proud cream recess surround and steps so the recessed entry reads; dark-navy accent flat roof replaced by panelized plain roof material lowered/inset behind the crenellated parapet; white baseColorFactor with texture carrying wall colour. Candidate = `rounds/stage-6.gltf` (byte-identical); no stage-4. Awaiting final re-judge.

## Judge reviews

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Plain rectangle loses recessed entry and 30/42in north/south setbacks; merlons over-regular, curved porch flattened to red slab, block too dark
footprintProblem: none

## Independent re-judge (stage-5 candidate)

Stage-5 setbacks, irregular merlons, quoins/string courses and lightened block are visible in four-azimuth z-buffered renders and glTF materials (wall factor 0.58/0.55/0.50 over ashlar), but the entry recess/door does not read and east sash rhythm is sparse; no footprint change.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Curved porch roof reads as an oversized flat red oval hiding the recessed entry, and the flat roof renders dark navy rather than behind the crenellated parapet
footprintProblem: none

## Stage-6 fix (fixer round, scores/verdict unchanged)

Oversized flat red oval porch replaced by shallow rectangular red slab on block posts with semicircular deck edge, proud cream recess surround and steps so the recessed entry reads; dark-navy accent flat roof replaced by panelized plain roof material lowered/inset behind the crenellated parapet; white baseColorFactor with texture carrying wall colour. Candidate = `rounds/stage-6.gltf` (byte-identical), built by clean standalone `sculpt.py` (FOOTPRINTS/anchor unchanged); render-verified front/ends/plan, z-buffered texture-aware. Awaiting final re-judge; ships either way.

## Independent final re-judge (stage-6 candidate)

Rectangular red porch slab on block posts with semicircular deck and proud cream recess surround now reads against the nomination photo, and the entry is legible; stepped plan, irregular merlons, quoins/string courses and grey rusticated block retained with no footprint change. But the main flat roof renders the same saturated red as the porch (roof material 0.55/0.16/0.12 in glTF), not a plain roof behind the parapet, cream quoins are far more prominent than the smooth same-tone concrete in photos, and east sash rhythm remains sparse against the documented seven.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Main flat roof is saturated red like the porch roofs rather than plain roofing behind the crenellated parapet, and cream quoins over-read against same-tone photo concrete
footprintProblem: none
