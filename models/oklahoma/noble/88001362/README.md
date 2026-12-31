---
nrhp_ref: '88001362'
name: Perry Armory
state: oklahoma
county: noble
city: Perry
address: Delaware and Fourteenth Sts.
gers_id: 1019d5a8-b6d8-4a2a-88af-5f9784f03db2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.29954552
lat: 36.2872166
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001362
sculpt: sculpt.py
anchor:
  lon: -97.29954552
  lat: 36.2872166
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000df42684e285358c05ccf6b47cc2442404d56fb2a2f5358c0af71a202cc2442404d56fb2a2f5358c077c47cd4ba2442404b9a9a5f285358c011b754efba244240df42684e285358c05ccf6b47cc244240
  bbox:
  - -97.2997539
  - 36.2869516
  - -97.2993351
  - 36.2874841
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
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

# 88001362 — Perry Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936 Perry Armory rectangular 210x120 ft rusticated/cut multicolor native stone random coursed ashlar, arched roof over central drill floor, flat wings, parapets all segments, nine garage doors east side plus two entries in stone piers, pilasters/vertical insets/stepped cornices, elongated fixed metal windows stone lintels/concrete sills. Photos garages/front viewed.

## Match decision

Chosen GERS `1019d5a8-b6d8-4a2a-88af-5f9784f03db2` v2, score 90.0, dist 0.0 m,
area 2177.5 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in area2178m2 59.1x37.6 fits 210x120ft; margin large. Front modelled +v (east garages).
Anchor = footprint ring vertex-mean (-97.29954552, 36.2872166), never the NRHP point
(-97.29943278299999, 36.28706329200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.6×59 m block on footprint axes
   (u at 90°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): replaced roof with segmented arched drill-floor roof, taller nine garage doors, stronger pilasters, elongated windows and stepped cornice bands.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 5.6 m / total 8.8 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 88001362 Perry Armory
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/4 = 2.8
Verdict: HELD
Largest discrepancy: arched drill-floor roof, nine east garage doors, pilasters/stepped cornices and elongated windows are tiny under a low flat slab roof
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Rectangular 210x120ft armory footprint fits (score 90) and multicolor stone suggested, but parapets, stone-pier entries and garage rhythm do not read at render scale.
Regression/detail check: Windows/garages regular where visible, no spurious dormers/chimney; arched roof silhouette flattened.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/2.5/3/4 = 3.10
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: arched drill-floor roof, nine east garage doors, pilasters/stepped cornices and elongated windows are tiny under a low flat slab roof
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (replaced roof with segmented arched drill-floor roof, taller nine garage doors, stronger pilasters, elongated windows and stepped cornice bands). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
