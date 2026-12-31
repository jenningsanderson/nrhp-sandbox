---
nrhp_ref: '78001072'
name: Administration Building, University of Idaho
state: idaho
county: latah
city: Moscow
address: University of Idaho campus
gers_id: 41f87108-c610-4ff5-b99b-233891d5488a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.01111094000001
lat: 46.72568964
eave_height_m: 13.5
total_height_m: 25.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001072
sculpt: sculpt.py
anchor:
  lon: -117.01111094000001
  lat: 46.72568964
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000001d14de2fb0405dc0b27ed877ea5c4740d0317b34b0405dc0b6d37bcfed5c4740b18e3e41bd405dc075e4edaded5c4740870f913fbd405dc0e0586144ec5c4740e03d5123be405dc0221add41ec5c47408d3ff61fbe405dc0b89d6cb9e95c474040602f5ebd405dc0e21c1abbe95c4740e140ed5cbd405dc089a93ea1e85c4740f73fc05ab5405dc0e8df89b4e85c4740f728b748b5405dc019dde632da5c4740ab894f4bbd405dc0baa69b1fda5c4740cfec0445bd405dc05d26d41dd55c4740bedd921cb0405dc0e0d6dd3cd55c4740a69bc420b0405dc020e80d9cd85c4740114f1b7ab0405dc08b28379bd85c474040eac083b0405dc09f6692a2df5c4740d6952aacaf405dc05ea516a5df5c47401d739eb1af405dc0e534fa87e35c47403be5d18db0405dc026f67585e35c4740a0200c97b0405dc01dbf0177ea5c47401d14de2fb0405dc0b27ed877ea5c4740
  bbox:
  - -117.0116051
  - 46.7252538
  - -117.0107222
  - 46.7260074
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001072 — Administration Building, University of Idaho

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1909/1912/1916 massive three-story red brick Tudor-Gothic, Y-shaped plan, outset central bay rising above structure with two-story corbelled cast-stone Tudor-arched entry, octagonal towers, decorated battlement, clock in bay (photo), three steep gabled dormers with finials either side of entry bay, wing gables with dormer motif, chimneys, north wing auditorium stained glass, metal roof replacing tile. Aerial photo: E facade center tower, N/S wings, west arm.

## Match decision

Point-in-footprint named Administration Building score107, 3232m2 Y outline; massing follows outline blocks, central tower dominant, west arm demoted. Chosen 41f87108-c610-4ff5-b99b-233891d5488a v2, score 107.4, dist 0.0 m,
area 3232.2 m2. Anchor = footprint ring vertex-mean (-117.01111094000001, 46.72568964),
never the NRHP point (-117.01094417199994, 46.725681585000075).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 13.5 m / total 25.0 m from nomination form, documented
dimensions and photo proportion. Wall [0.54, 0.25, 0.18, 1], roof [0.42, 0.44, 0.46, 1],
accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

Stage-5 fix (judge 3.00, largest discrepancy: outset clock/battlement bay and octagonal towers reduced to low block with disc clock, dormer gables and wing rhythm absent): massing re-rooted to footprint (east range u12..26.5, v-47..34.5; west arm); slender outset tower (14m wide, walls 21.5m, battlement/merlons to 23.15m) flanked by octagonal turrets to 25.0m total; clock as seated layered panel with hands (disc removed); stepped Tudor-arched entry with stone surround and steps; six steep gabled dormers with finials, three either side of entry bay; east wing window rhythm in ten bays x three floors. Seated proud openings; wall baseColorFactor over light brick texture. FOOTPRINTS/anchor unchanged, footprintProblem: none. Candidate = `rounds/stage-5.gltf`; held pending re-judge.

Stage-6 fix: blank west arm and rear wing given full window rhythm (west-arm north two floors, south upper row, west end; rear west face of east range three floors), stone string courses and six west-arm gabled dormers; clock panel enlarged; white baseColorFactor with texture carrying wall colour. Candidate = `rounds/stage-6.gltf` (byte-identical); no stage-4. Awaiting final re-judge.

## Judge reviews

Scores: 2/3/2/4/4 = 3.00
Verdict: HELD
Largest discrepancy: Central outset bay/clock tower with battlement and octagonal towers reduced to low block with disc clock; steep dormer gables and wing window rhythm largely absent
footprintProblem: none

## Independent re-judge (stage-5 candidate)

Outset tower with turrets, seated clock panel, Tudor entry, six dormers and east-wing rhythm are present in render/glTF, fixing the disc-clock low block, but wing openings/features remain too weak for the pass bar.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Central clock/battlement tower and dormers read only at small scale while the long west arm and rear wing walls are largely blank
footprintProblem: none

## Stage-6 fix (fixer round, scores/verdict unchanged)

Blank west arm and rear wing given full window rhythm (west-arm north two floors, south upper row, west end; rear west face of east range three floors), stone string courses and six west-arm gabled dormers; clock panel enlarged; white baseColorFactor with texture carrying wall colour. Candidate = `rounds/stage-6.gltf` (byte-identical), built by clean standalone `sculpt.py` (FOOTPRINTS/anchor unchanged); render-verified front/ends/plan, z-buffered texture-aware. Awaiting final re-judge; ships either way.

## Independent final re-judge (stage-6 candidate)

West arm and rear wing now carry full window rhythm, string courses and six west-arm dormers, and the enlarged clock panel reads on the east front; Y-plan, red brick and grey roofs match the aerial/front photos with no footprint change. The defining outset clock/battlement tower with octagonal turrets still rises only to about ridge height in render, far squatter than the tall tower dominating the 1975 front photo, and dormers remain small against the steep documented gables.

Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Central clock/battlement tower and turrets are squat, barely clearing the ridge, versus the tall outset tower dominating the nomination front photo
footprintProblem: none
