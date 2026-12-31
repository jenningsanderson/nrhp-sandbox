---
status: held
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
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
---
    nrhp_ref: "84002968"
    name: Beckham County Courthouse
    state: oklahoma
    county: beckham
    city: Sayre
    address: Courthouse Sq.
    gers_id: 65ae5457-b5da-40c7-8f98-a65e8a646432
    overture_version: 4
    status: held
    held_reason: "stage-5 fix applied; awaiting re-judge"
    lon: -99.6367071
    lat: 35.29129345
    eave_height_m: 11.9
    total_height_m: 19.6
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002968.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002968.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002968
    sculpt: sculpt.py
    anchor:
      lon: -99.6367071
      lat: 35.29129345
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 01030000000100000005000000c79052bfc1e858c026fb8cb04da541400852cebcc1e858c01810108244a54140fe3ff3debde858c0d74e948444a54140bd7e77e1bde858c0e43911b34da54140c79052bfc1e858c026fb8cb04da54140
      bbox:
      - -99.6368254
      - 35.2911532
      - -99.6365888
      - 35.2914337
    ---

    # 84002968 — Beckham County Courthouse

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
    Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    1911 Beckham County Courthouse, three-story 65ft E-W x 99ft N-S tan brick and stone, first floor alternating raised/recessed brick horizontal lines, stone water table above first floor, wide stone jamb doorways north/east/west, no south entrance, east/west two massive Tuscan columns above entrances water table to cornice, north/south four stone pilasters flanked by wider brick pilasters, dentil/pearl cornice tan-painted copper, brick parapet stone edge, clock dome on octagonal base flat roof, flat clock panels four directions no faces, twelve Doric columns support copper dome roof painted brown, miniature dome also twelve Doric columns, modern metal fixed windows. Photo west view viewed.

    ## Match decision

    Chosen GERS `65ae5457-b5da-40c7-8f98-a65e8a646432` v4, score 34.2, dist 5.8 m,
    area 664.2 m², sources Microsoft ML Buildings. score 34.2, dist 5.8m, area 664.2m2; 31.0x21.4m footprint matches 99x65ft; identity confident.
    Anchor = footprint ring vertex-mean (-99.6367071, 35.29129345), never the NRHP point
    (-99.63658053099994, 35.291485875000035).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at -89.9°, u -15.49..15.49 m,
       v -10.72..10.72 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 11.9 m / total 19.6 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: enlarged octagonal clock dome drum/12 Doric columns/miniature dome, massive Tuscan entrance columns, pilasters. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 84002968 84002968
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/3/2/3/4 = 2.8
Verdict: HELD
Largest discrepancy: clock dome is tiny and sunk into a broad brown flat roof instead of rising on an octagonal base with twelve Doric columns and miniature dome; massive Tuscan entrance columns and pilasters are absent
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story tan brick block footprint matches 99x65ft (score 34.2) and window grid is coded, but render massing reads as a plain slab: water table, dentil cornice, parapet and entrance columns do not read, dome proportion is far too small vs photo.
Regression/detail check: Window grid regular, no spurious dormers/chimney; dome is present but underscaled, not a spire/statue confusion.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/4 = 3.10
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: clock dome is tiny and sunk into a broad brown flat roof instead of rising on an octagonal base with twelve Doric columns and miniature dome; massive Tuscan entrance columns and pilasters are absent
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged octagonal clock dome drum/12 Doric columns/miniature dome, massive Tuscan entrance columns, pilasters). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
