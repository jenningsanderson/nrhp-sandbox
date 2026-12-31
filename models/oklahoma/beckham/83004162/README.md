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
  - 3.5
  - 2.5
  - 2.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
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
    nrhp_ref: "83004162"
    name: Storm House
    state: oklahoma
    county: beckham
    city: Elk City
    address: 721 W. Broadway
    gers_id: bbf7141a-5f31-4194-90e2-e6b2f72cd0ae
    overture_version: 4
    status: held
    held_reason: "stage-5 fix applied; awaiting re-judge"
    lon: -99.4126931
    lat: 35.41099745
    eave_height_m: 6.4
    total_height_m: 9.1
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004162.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004162.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004162
    sculpt: sculpt.py
    anchor:
      lon: -99.4126931
      lat: 35.41099745
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 01030000000100000005000000355df4ba6ada58c0cadbb69498b4414000af2a5668da58c06ad37da598b441404287af6568da58c07fa1478c9eb44140763579ca6ada58c0dfa9807b9eb44140355df4ba6ada58c0cadbb69498b44140
      bbox:
      - -99.412768
      - 35.4109064
      - -99.4126182
      - 35.4110885
    ---

    # 83004162 — Storm House

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
    Status held: awaiting independent judge; exterior photos not digitized in Photos PDF (interior only), text-only exterior; maid quarters/guest house unmodelled. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    1930 two-story Spanish Colonial Revival Storm House, tan stucco, red clay tile roof, arcaded porch, decorative wood brackets/balusters, garden walls, unusual oriel window: second-floor library in protrusion resembling stern of Spanish sailing vessel with round porthole windows (interior photos), eight bedrooms, five fireplaces, Philippine mahogany main entrance wrought iron hardware, maid quarters same style now guest house. Photos PDF viewed: interior ship-dormer/fireplace only, no exterior photo - exterior text-only.

    ## Match decision

    Chosen GERS `bbf7141a-5f31-4194-90e2-e6b2f72cd0ae` v4, score 33.7, dist 6.3 m,
    area 264.0 m², sources Microsoft ML Buildings. nearest candidate 48.5m2 rejected as maid quarters/guest house; chosen score 33.7, dist 6.3m, area 264.0m2, 19.9x13.3m two-story house footprint; size convergence, identity confident, orientation of porch/oriel inferred (flagged).
    Anchor = footprint ring vertex-mean (-99.4126931, 35.41099745), never the NRHP point
    (-99.41283615599997, 35.41102949300006).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at -89.03°, u -9.96..9.96 m,
       v -6.63..6.63 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 6.4 m / total 9.1 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: enlarged ship-stern oriel with three portholes, arcaded porch arches, windows on blank walls. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 83004162 83004162
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/4/3 = 2.8
Verdict: HELD
Largest discrepancy: exterior is text-only (Photos PDF interior only) and the signature ship-stern oriel with portholes and arcaded porch do not read; walls are largely blank
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story tan stucco mass with red clay tile roof and chimneys matches text, but openings are sparse, brackets/balusters/garden walls and mahogany entry are not legible, and porch/oriel orientation is inferred. Maid quarters/guest house unmodelled; match score 33.7 by size convergence.
Regression/detail check: Windows regular, chimneys present, no spurious dormers/spire; porthole/oriel silhouette detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/2.5/4/3 = 3.10
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: exterior is text-only (Photos PDF interior only) and the signature ship-stern oriel with portholes and arcaded porch do not read; walls are largely blank
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged ship-stern oriel with three portholes, arcaded porch arches, windows on blank walls). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
