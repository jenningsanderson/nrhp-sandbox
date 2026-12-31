---
status: held
publishable: false
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
---
    nrhp_ref: "83002072"
    name: Hedlund Motor Company Building
    state: oklahoma
    county: beckham
    city: Elk City
    address: 206 S. Main
    gers_id: 11d3fc3b-b448-473b-857b-746c4218fcb5
    overture_version: 1
    status: held
    held_reason: "stage-5 fix applied; awaiting re-judge"
    lon: -99.40446964
    lat: 35.40977816
    eave_height_m: 5.4
    total_height_m: 7.1
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002072.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002072.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002072
    sculpt: sculpt.py
    anchor:
      lon: -99.40446964
      lat: 35.40977816
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 010300000001000000060000006a3cc736dfd958c0ccbe863b72b441406a3cc736dfd958c030dae38574b44140099ee7f4e1d958c0c499ba8674b44140a8c821e2e6d958c0ee18688874b4414072288de2e6d958c0f53d343d72b441406a3cc736dfd958c0ccbe863b72b44140
      bbox:
      - -99.4047171
      - 35.4097361
      - -99.4042489
      - 35.4098063
    ---

    # 83002072 — Hedlund Motor Company Building

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
    Status held: awaiting independent judge; footprint split into parallel strips, model spans primary + middle strip width, 1950 addition unmodelled. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    1918 Mission Revival Hedlund Motor Co., 47ft N-S x 142ft E-W, one and two story, stucco with tile decoration. West facade two 10x10ft glass show windows, transoms stuccoed with decorative brows, curvilinear niche above each under bracketed red clay tile projection, centre arched entry with gable canopy (photo), pseudo-Indian tile horizontal line below second-floor brackets with vertical accents, curvilinear parapet emphasised at corners/centres. North facade similar show window + minor entrance west, long one-story element east with 9 metal hopper windows, tile spots between mullions and coping. Photo 1 front looking east viewed.

    ## Match decision

    Chosen GERS `11d3fc3b-b448-473b-857b-746c4218fcb5` v1, score 36.5, dist 3.5 m,
    area 328.4 m², sources OpenStreetMap. score 36.5, dist 3.5m, area 328.4m2; 42.5m length matches 142ft, but strip is only 7.7m wide vs documented 14.3m - footprint split, middle strip north is other half; model width spans both, split/merged flagged. 1950 south/east addition excluded.
    Anchor = footprint ring vertex-mean (-99.40446964, 35.40977816), never the NRHP point
    (-99.40456897999996, 35.40970490600006).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at -0.03°, u -22.45..20.03 m,
       v -4.64..3.1 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 5.4 m / total 7.1 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: stepped curvilinear Mission parapet with tile caps, enlarged arched entry/show windows. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 83002072 83002072
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: footprint is a split strip only 7.7m wide vs documented 47ft (14.3m) depth, so the model is an L-shaped pair of red-roofed masses instead of the Mission Revival block with curvilinear parapet
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Length matches 142ft and show windows/arched entry/nine hopper windows are coded, but render shows plain stucco masses with red roofs, no curvilinear parapet, tile niches/brows or pseudo-Indian tile line reading. Split footprint halves the building depth; 1950 addition unmodelled.
Regression/detail check: Hopper/show windows regular, no spurious dormers/chimney; parapet silhouette and tile signage details missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/2.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint is a split strip only 7.7m wide vs documented 47ft (14.3m) depth, so the model is an L-shaped pair of red-roofed masses instead of the Mission Revival block with curvilinear parapet
footprintProblem: too-small
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (stepped curvilinear Mission parapet with tile caps, enlarged arched entry/show windows). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
