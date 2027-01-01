---
status: held
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
---
    nrhp_ref: "84003406"
    name: Pawnee County Courthouse
    state: oklahoma
    county: pawnee
    city: Pawnee
    address: Courthouse Sq.
    gers_id: aebcba46-f50c-4baf-a509-9d02a09e0a6a
    overture_version: 2
    status: held
    held_reason: "stage-5 fix applied; awaiting re-judge"
    lon: -96.80284287
    lat: 36.33852805
    eave_height_m: 10.85
    total_height_m: 11.65
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003406.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003406.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003406
    sculpt: sculpt.py
    anchor:
      lon: -96.80284287
      lat: 36.33852805
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 010300000001000000050000007c1d82f45e3358c02cadd051582b4240612294ad643358c05c035b25582b4240388cdd99643358c02ada6674512b4240882760e05e3358c0fa83dca0512b42407c1d82f45e3358c02cadd051582b4240
      bbox:
      - -96.8030199
      - 36.3384233
      - -96.8026658
      - 36.3386328
    ---

    # 84003406 — Pawnee County Courthouse

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
    Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    1932 Pawnee County Courthouse, three-story buff brick simple vertical lines, rectangular, concrete foundation flat roof, carved stone details, four bas-relief panels either side front entrance Indians/pioneers, four rear, doorways wide smooth stone posts/lintels, pedimental frontispiece cow skull/owl/eagle/open book, cornice inscribed PAWNEE COUNTY COURTHOUSE carved Indian heads feathered warbonnets, original wood doors paired 1/1 sash windows, grooved stone pilasters. Photo south front viewed: seven paired bays, centre door, parapet, rooftop penthouse.

    ## Match decision

    Chosen GERS `aebcba46-f50c-4baf-a509-9d02a09e0a6a` v2, score 130.0, dist 0.0 m,
    area 707.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 130.0 point-in-footprint + name-sim 1.00, area 707.4m2, 31.3x22.6m; identity certain. Sheriff footprint north rejected (separate building).
    Anchor = footprint ring vertex-mean (-96.80284287, 36.33852805), never the NRHP point
    (-96.80286602899997, 36.33856015300006).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at 1.07°, u -15.67..15.67 m,
       v -11.29..11.29 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 10.85 m / total 11.65 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: light flat roof + parapet, enlarged penthouse, bas-relief medallions, pedimental frontispieces, inscribed cornice. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 84003406 84003406
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/3/2/3/4 = 2.8
Verdict: HELD
Largest discrepancy: flat roof with parapet and rooftop penthouse renders as a dark pitched slab; carved bas-relief panels, pedimental frontispiece and inscribed cornice are absent
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story buff brick rectangular block, seven paired bays and centre door are coded and identity is certain (score 130, name match), but grooved pilasters, stone posts/lintels and carved details do not read and roof form is wrong in render.
Regression/detail check: Paired windows regular, no spurious dormers/chimney; parapet/penthouse silhouette missing, inscription blank.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/3/2.5/3/4 = 3.00
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: flat roof with parapet and rooftop penthouse renders as a dark pitched slab; carved bas-relief panels, pedimental frontispiece and inscribed cornice are absent
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (light flat roof + parapet, enlarged penthouse, bas-relief medallions, pedimental frontispieces, inscribed cornice). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
