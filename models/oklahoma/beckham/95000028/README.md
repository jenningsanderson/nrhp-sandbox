---
status: finished
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
---
    nrhp_ref: "95000028"
    name: Magnolia Service Station
    state: oklahoma
    county: beckham
    city: Texola
    address: Jct. of Elm St. and US 66, SW corner
    gers_id: bca4540c-758f-48c5-a753-370888d05303
    overture_version: 1
    status: held
    held_reason: "awaiting independent judge"
    lon: -99.99184915
    lat: 35.2189492
    eave_height_m: 3.55
    total_height_m: 4.45
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000028.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000028.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000028
    sculpt: sculpt.py
    anchor:
      lon: -99.99184915
      lat: 35.2189492
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 010300000001000000050000004b26023079ff58c0208ab8ef079c414014c2b4b97bff58c0208ab8ef079c414014c2b4b97bff58c021f24c1e059c41404b26023079ff58c021f24c1e059c41404b26023079ff58c0208ab8ef079c4140
      bbox:
      - -99.9919266
      - 35.2189062
      - -99.9917717
      - 35.2189922
    ---

    # 95000028 — Magnolia Service Station

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
    Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    c.1930 Magnolia Service Station, vernacular house-style, small rectangular box ornamental cast-stone concrete block rock-faced pattern, front centred paneled wood door flanked by double-hung wood windows (right boarded), large plywood canopy over office and pump island supported by two round metal pipes, west side single window+door, attached east one-story single-bay clapboard garage wood garage door + fixed window east elevation, asphalt roof. Photo looking SE viewed: deep flat canopy with sign parapet band.

    ## Match decision

    Chosen GERS `bca4540c-758f-48c5-a753-370888d05303` v1, score 35.1, dist 4.9 m,
    area 133.9 m², sources OpenStreetMap. score 35.1, dist 4.9m, area 133.9m2, 14.1x9.5m incl. garage/canopy; identity confident.
    Anchor = footprint ring vertex-mean (-99.99184915, 35.2189492), never the NRHP point
    (-99.99179840599999, 35.21903670000006).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at 0.0°, u -7.04..7.04 m,
       v -4.75..4.75 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 3.55 m / total 4.45 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

## Judge reviews

# Judge — 95000028 95000028
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: canopy sign lettering absent and cast-stone block texture/boarded window are only suggested by flat tan walls
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Small house-style station box with deep flat canopy on two pipe supports, attached east garage, centred door flanked by windows and west door/window all match photo/Section 7. Footprint 14.1x9.5m incl garage/canopy, score 35.1, identity confident. Asphalt roof and pale block palette close.
Regression/detail check: Openings regular, canopy posts correct, no spurious dormers/chimney; signage blank band only.
