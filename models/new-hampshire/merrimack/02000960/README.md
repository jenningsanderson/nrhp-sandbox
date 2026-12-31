---
nrhp_ref: 02000960
name: Bennett Farm
state: new-hampshire
county: merrimack
city: Henniker
address: 11 Bennett Rd.
gers_id: a4354f56-74a3-4b82-a32b-85ad27309160
overture_version: 4
status: finished
lon: -71.7913382
lat: 43.1699926
eave_height_m: 5.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000960.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000960.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000960
sculpt: sculpt.py
anchor:
  lon: -71.7913382
  lat: 43.1699926
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005232946ea6f251c096067e54c39545407b551d28a6f251c00e993cafc2954540109c8e5ba7f251c0dea40e97c19545407bdf5394a6f251c0334d7dc5bf954540c999dcdea4f251c0c7061c53c1954540a0ec1cb9a4f251c026b330fac095454095eb127aa2f251c0f0ada305c3954540bef15aaea3f251c0598638d6c59545405232946ea6f251c096067e54c3954540
  bbox:
  - -71.7914647
  - 43.1699149
  - -71.7911668
  - 43.1701
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 82f003b5-58c0-47ff-8a6a-9da2d04a24b0
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000960 — Bennett Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.
Identity: assumptive (polygon-overlap; barn eliminated by exact 40x50ft area).

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Bennett Farm main house c.1780: southeast-facing 2.5-story side-gable five-bay front, granite foundation, metal gable roof centre chimney, wood shingle first story/clapboard above, Italianate centre entry round-arched glazed panels, 2/2 windows, NE side two windows/story + gable window, SW side gable+two second-story windows and four first-story windows under open porch spanning SW elevation, 1.5-story ell/summer kitchen offset rear with perpendicular gable, dormer, cross gable, sweet room/woodshed shed roofs beyond. Barn 40x50ft is separate candidate b17ed28f (186.4m2 exact) not modelled. Photo viewed (front + SW porch/ell left).

## Match decision

Chosen GERS `a4354f56-74a3-4b82-a32b-85ad27309160` v4, score 30.0, dist 104.4 m,
area 224.6 m², sources Microsoft ML Buildings.
Polygon-overlap farm complex: chosen a4354f56 224.6m2 east block as main house+ell (irregular merged plan 23.1x11.2m in uv). REJECTED b17ed28f 186.4m2 = 40x50ft barn exactly; 1eba8f0a/50b98a74/066a9817 outbuildings/yellow house west/north. identity_held: assumptive within polygon-overlap set, all score30.
Anchor = footprint ring vertex-mean (-71.7913382, 43.1699926), never the NRHP point
(-71.79210777215076, 43.17081867849968).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 31.8°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/sign/semaphore as documented; lettering not modelled.

Heights eave 5.8 m / total 8.6 m. Eave 5.8m/ridge 8.6m from 2.5-story form and photo proportion; Overture height 6.39m not used as total.
Unseen elevations follow the documented rhythm; merged-footprint subdivisions
and assumptive identity are flagged above. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 02000960 Bennett Farm
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 4/4/3/4/3 = 3.60
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Ell cross-gable/dormer and sweet-room/woodshed shed roofs are simplified; add documented rear shed-roof sequence.
footprintProblem: merged
2.5-story five-bay main block, centre chimney, Italianate centre entry position and SW porch posts match front photo.
Main/ell subdivision of irregular merged footprint is plausible; barn correctly excluded by exact 40x50ft area, identity still assumptive in polygon set.
Regular 2/2 rhythm and storey-break band present; wood-shingle vs clapboard contrast only hinted by band/color.
