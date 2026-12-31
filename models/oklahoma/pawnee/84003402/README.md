---
status: held
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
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
---
    nrhp_ref: "84003402"
    name: Mullendore Mansion
    state: oklahoma
    county: pawnee
    city: Cleveland
    address: 910 N. Phillips St.
    gers_id: 2c6653ff-eeb8-4776-9895-c1fb57907b74
    overture_version: 4
    status: held
    held_reason: "stage-5 fix applied; awaiting re-judge"
    lon: -96.46143391
    lat: 36.31821076
    eave_height_m: 7.05
    total_height_m: 10.3
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003402.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003402.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003402
    sculpt: sculpt.py
    anchor:
      lon: -96.46143391
      lat: 36.31821076
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 0103000000010000000d00000085dcfb0a881d58c03c6a4c88b9284240f7860cf5851d58c08963b895b9284240c70270fd851d58c0ffcf61bebc2842403eeb1a2d871d58c0c313d5b6bc2842409d0a5d2e871d58c0fe87aa4ebd28424014f3075e881d58c0c3cb1d47bd284240ea735a5c881d58c064dd89a3bc28424036678ef6891d58c06ae27899bc2842405aca43f0891d58c04d5f741eba284240909b864d891d58c0361da622ba284240a8dd5449891d58c00d761e70b8284240fc3d0c08881d58c0ddf18178b828424085dcfb0a881d58c03c6a4c88b9284240
      bbox:
      - -96.4615456
      - 36.3181286
      - -96.4613011
      - 36.3182772
    ---

    # 84003402 — Mullendore Mansion

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
    Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    1910 Mullendore Mansion 2.5-story approx 35x55ft, hipped Spanish green tile roof, red brick running bond, east facade one-story red brick portico white masonry trim, three sets of four columns on square brick pedestals heavy entablature, first/second story three-sided bay 1/1 each side supporting pedimented gable fixed pane, main entrance wood paneled door light upper + fixed window left, hood-moulds lug sills, north two-story projecting bay pediment lunette, rear west two-story flat-roof projecting bay 9x15ft entrances all sides, south former porte-cochere enclosed 1934 bands of 1/1 windows, belt course, two end-wall pierced chimney stacks corbelled caps. Photo front+north viewed.

    ## Match decision

    Chosen GERS `2c6653ff-eeb8-4776-9895-c1fb57907b74` v4, score 90.0, dist 0.0 m,
    area 260.8 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, area 260.8m2, complex outline incl. portico/bays; identity confident.
    Anchor = footprint ring vertex-mean (-96.46143391, 36.31821076), never the NRHP point
    (-96.46140378999996, 36.31819498100003).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at 0.89°, u -9.94..11.83 m,
       v -8.98..7.26 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 7.05 m / total 10.3 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: saturated red brick, portico column sets doubled/enlarged, three-sided bay windows, pedimented gable. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 84003402 84003402
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/3/2/4 = 3.0
Verdict: HELD
Largest discrepancy: red brick walls render pale tan and the east portico with three sets of four columns, three-sided bay and pedimented gable barely read
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): 2.5-story mass, green Spanish tile hipped roof, chimneys and portico are present and footprint is point-in (score 90, complex outline incl portico/bays), but materials are wrong in render, hood-moulds/belt course/bays are weak, and some windows float off the side wall in painter render.
Regression/detail check: Windows regular 1/1, chimneys correct, no spurious dormers/spire; portico column rhythm under-modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: red brick walls render pale tan and the east portico with three sets of four columns, three-sided bay and pedimented gable barely read
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (saturated red brick, portico column sets doubled/enlarged, three-sided bay windows, pedimented gable). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
