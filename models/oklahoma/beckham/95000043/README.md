---
status: held
publishable: false
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
---
    nrhp_ref: "95000043"
    name: Casa Grande Hotel
    state: oklahoma
    county: beckham
    city: Elk City
    address: 103 E. Third St.
    gers_id: 83fc422a-59f4-423f-9673-29386e9fecea
    overture_version: 2
    status: held
    held_reason: "stage-5 fix applied; awaiting re-judge"
    lon: -99.40451355
    lat: 35.41203745
    eave_height_m: 13.6
    total_height_m: 14.7
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000043.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000043.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000043
    sculpt: sculpt.py
    anchor:
      lon: -99.40451355
      lat: 35.41203745
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 01030000000100000007000000bfc2386ee7d958c0145333b5b6b4414005b9d5bddfd958c067237c94b6b44140821fd5b0dfd958c09fef0280beb4414020f1868fe3d958c0d4a6a091beb4414050752387e3d958c0c61451b8c3b44140360d4059e7d958c0d14c41c8c3b44140bfc2386ee7d958c0145333b5b6b44140
      bbox:
      - -99.4047504
      - 35.4118219
      - -99.404278
      - 35.4122248
    ---

    # 95000043 — Casa Grande Hotel

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
    Status held: awaiting independent judge; L-shaped footprint incl. one-story north section modelled as two masses. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    1928 four-story Spanish Eclectic Casa Grande Hotel 100x140ft buff brick, corner Third St/Route 66, arched windows, double-door arched side entry south with Bedford stone surround carved shields rope design, arched metal canopy on chains, small central window segmental arch + wrought iron balconet above, 50ft one-story buff brick section adjacent north with storefronts, front ground storefronts + flat metal awning + clerestory, basket-weave brick panel above clerestory, upper zone three bays two windows each (centre small, outer large) limestone sills soldier lintels, plain cornice recessed patterned brick, stepped parapet centre cast concrete coping, south row five arched casements limestone rope surrounds carved urn/floral, row 6/6 double-hung above. Photo looking E viewed.

    ## Match decision

    Chosen GERS `83fc422a-59f4-423f-9673-29386e9fecea` v2, score 90.0, dist 0.0 m,
    area 1505.9 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, area 1505.9m2, L-shaped 44.1x42.6m incl. one-story north section; identity confident, merged L flagged in massing.
    Anchor = footprint ring vertex-mean (-99.40451355, 35.41203745), never the NRHP point
    (-99.40446971099999, 35.41186929700007).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at 89.41°, u -23.62..20.5 m,
       v -21.34..21.25 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 13.6 m / total 14.7 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: three-bay pilaster articulation, enlarged upper windows, cornices, differentiated north storefront canopy/sign. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 95000043 95000043
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: L-shaped footprint including the one-story north storefront section is rendered as one huge blank four-story slab (44x42m extents), swallowing the 100x140ft hotel and its three-bay upper zone
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Buff brick palette is right but arched windows, storefronts/clerestory, basket-weave panel, stepped parapet, arched south entry with canopy/balconet barely read; windows are tiny on one face. Point-in-footprint identity is confident, yet complex footprint handling destroys proportions.
Regression/detail check: No spurious dormers/chimney; window regularity cannot be verified at this scale, parapet/signage detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2.5/2.5/3.5/2 = 2.50
Verdict: HELD
Largest discrepancy: L-shaped footprint including the one-story north storefront section is rendered as one huge blank four-story slab (44x42m extents), swallowing the 100x140ft hotel and its three-bay upper zone
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (three-bay pilaster articulation, enlarged upper windows, cornices, differentiated north storefront canopy/sign). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
