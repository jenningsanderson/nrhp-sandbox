---
status: held
publishable: false
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
---
    nrhp_ref: "76001554"
    name: Whited Grist Mill
    state: oklahoma
    county: beckham
    city: Elk City
    address: 306 E. 7th St.
    gers_id: d315eee6-f919-4e7d-8476-517105d5ad83
    overture_version: 4
    status: held
    held_reason: "stage-5 fix applied; awaiting re-judge"
    lon: -99.40408845
    lat: 35.40534255
    eave_height_m: 2.8
    total_height_m: 4.7
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001554.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001554.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001554
    sculpt: sculpt.py
    anchor:
      lon: -99.40408845
      lat: 35.40534255
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 0103000000010000000500000047c8409eddd958c0f743c769e3b34140d66b1f97ddd958c0c8b1f50ce1b3414036f0598ddbd958c069a9bc1de1b34140a74c7b94dbd958c0983b8e7ae3b3414047c8409eddd958c0f743c769e3b34140
      bbox:
      - -99.4041515
      - 35.4053055
      - -99.4040254
      - 35.4053796
    ---

    # 76001554 — Whited Grist Mill

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
    Status held: identity_held awaiting judge; nearest footprint 29.9m from NRHP point, size convergence only. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    1903-04 Whited Grist Mill, wooden building, mill room roughly 17x32ft, sheller room attached east under lean-to roof, lean-to over wagon scales beyond, south hammermill addition, separate 1928 storage building west (not modelled), painted sign across front 'CORN GROUND INTO MEAL OR CHOPS AT ANY TIME 1903', small square window in gable front. Photos 1-2 viewed (front from NW, east side lean-to).

    ## Match decision

    Chosen GERS `d315eee6-f919-4e7d-8476-517105d5ad83` v4, score 10.1, dist 29.9 m,
    area 90.0 m², sources Microsoft ML Buildings. score 10.1, dist 29.9m, area 90.0m2, 11.3x8.0m; no candidate meets score/distance bar, this nearest rectangle matches mill+lean-to size and sits south toward Elk Creek as described; assumptive identity_held, wrong-building risk flagged for judge/coordinator.
    Anchor = footprint ring vertex-mean (-99.40408845, 35.40534255), never the NRHP point
    (-99.40399794499996, 35.40564920400004).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at 1.12°, u -5.65..5.65 m,
       v -3.99..3.99 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 2.8 m / total 4.7 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: painted sign panel with letter blocks both faces, mill wheel disc and chute. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 76001554 76001554
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/2/2 = 2.2
Verdict: HELD
Largest discrepancy: identity is assumptive and weak (score 10.1, 29.9m from NRHP point, no candidate meets bar) so this 11.3x8.0m rectangle may be the wrong building; painted front sign lettering also absent
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Gabled wooden mill massing with east lean-to/sheller room is plausible vs photos, but walls render pale/blank vs weathered wood, small gable window and sign band do not read, and south hammermill/wagon-scale lean-to are unclear. Wrong-building risk dominates any form credit.
Regression/detail check: No spurious dormers/chimney/spire; openings sparse and regular, signage is blank/missing rather than over-complicated.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2/2.5/2/2 = 2.30
Verdict: HELD
Largest discrepancy: identity is assumptive and weak (score 10.1, 29.9m from NRHP point, no candidate meets bar) so this 11.3x8.0m rectangle may be the wrong building; painted front sign lettering also absent
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (painted sign panel with letter blocks both faces, mill wheel disc and chute). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
