---
nrhp_ref: '84003361'
name: Noble County Courthouse
state: oklahoma
county: noble
city: Perry
address: Courthouse Sq.
gers_id: 2b87ca19-f229-4ef9-b171-b01d9b50b2f0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.28665441
lat: 36.28665122
eave_height_m: 11.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003361.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003361.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003361
sculpt: sculpt.py
anchor:
  lon: -97.28665441
  lat: 36.28665122
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000263218c8585258c0f66dd27eb5244240668e9bd05a5258c0e530f378b52442401fb127cb5a5258c0e13dacdcb0244240a2331fc65a5258c04eeca17dac244240201620c0585258c060298183ac244240cec47421565258c031a5e48bac2442404b427d26565258c08e6d63fdb0244240921ff12b565258c0c7e93587b5244240263218c8585258c0f66dd27eb5244240
  bbox:
  - -97.2867929
  - 36.286514
  - -97.286507
  - 36.2867898
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003361 — Noble County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1915 Noble County Courthouse three-story stone/brick square plan, all four facades similar Second Renaissance Revival, rusticated/incised first floor, Greek-fret string course, fluted Corinthian pilasters at four entries, broken pediments, dentiled cornice/plain roofline, flat pilasters between windows, all walls painted white. Photo west viewed.

## Match decision

Chosen GERS `2b87ca19-f229-4ef9-b171-b01d9b50b2f0` v2, score 130.0, dist 0.0 m,
area 770.6 m², sources OpenStreetMap. score130 name+point-in area771m2 30.3x25.4 square plan fits; exact name match.
Anchor = footprint ring vertex-mean (-97.28665441, 36.28665122), never the NRHP point
(-97.28663727699995, 36.28665545700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27×28 m block on footprint axes
   (u at 90°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): replaced dark roof slab with inset flat roof behind protruding dentiled cornice, whitened walls, added pilasters on all faces, broken-pediment caps over centre windows and Greek-fret string course.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 11.2 m / total 12.4 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84003361 Noble County Courthouse
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/3/2/3/4 = 2.8
Verdict: HELD
Largest discrepancy: plain roofline/dentiled cornice renders as a large dark pyramidal roof; fluted Corinthian pilasters, broken pediments and Greek-fret string course barely read, white walls render tan
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story square-plan courthouse footprint fits (score 130 name+point-in) and window grid/four entries coded, but Second Renaissance Revival facade hierarchy is lost under roof mass.
Regression/detail check: Windows regular, no spurious dormers/chimney; cornice/pediment silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/4 = 3.10
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: plain roofline/dentiled cornice renders as a large dark pyramidal roof; fluted Corinthian pilasters, broken pediments and Greek-fret string course barely read, white walls render tan
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (replaced dark roof slab with inset flat roof behind protruding dentiled cornice, whitened walls, added pilasters on all faces, broken-pediment caps over centre windows and Greek-fret string course). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
