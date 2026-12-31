---
status: finished
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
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
    nrhp_ref: "84003398"
    name: Blackburn Methodist Church
    state: oklahoma
    county: pawnee
    city: Blackburn
    address: D St. and 4th Ave.
    gers_id: f0357b14-746e-452f-aca6-d0090bf6fe06
    overture_version: 4
    status: held
    held_reason: "awaiting independent judge; nomination dimensions OCR-garbled, footprint governs size"
    lon: -96.59485337
    lat: 36.3719669
    eave_height_m: 4.35
    total_height_m: 10.6
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003398.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003398.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003398
    sculpt: sculpt.py
    anchor:
      lon: -96.59485337
      lat: 36.3719669
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 0103000000010000000500000008f2a265132658c0c1d88c1d9e2f42401a187959132658c06fe6a1009b2f42403923efc1102658c00ad9791b9b2f4240f15c84ce102658c05ccb64389e2f424008f2a265132658c0c1d88c1d9e2f4240
      bbox:
      - -96.5949339
      - 36.3719178
      - -96.5947728
      - 36.372016
    ---

    # 84003398 — Blackburn Methodist Church

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
    Status held: awaiting independent judge; nomination dimensions OCR-garbled, footprint governs size. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    1904 Blackburn Methodist Church, one-story clapboard Carpenter Gothic, gabled roof, facade north two 1/1 windows, east side same + round window in gable end, south rear three-sided bay shed roof with 1/1 in outer bays + flanking windows + rear door east of bay, brick end chimney, triangular arches above windows, decorative wood trim, round gable windows, bell tower double wood paneled entry stoop iron railings Gothic arch transom, 1/1 window in tower, square belfry original bell, octagonal tent roof steep fish-scale shingles urn finial, native sandstone foundation. Photo viewed: white church, tower projecting on long side near gable end, steep tent spire.

    ## Match decision

    Chosen GERS `f0357b14-746e-452f-aca6-d0090bf6fe06` v4, score 39.9, dist 0.1 m,
    area 149.0 m², sources Microsoft ML Buildings. score 39.9, dist 0.1m, area 149.0m2, 14.2x10.5m; identity confident.
    Anchor = footprint ring vertex-mean (-96.59485337, 36.3719669), never the NRHP point
    (-96.59484773799994, 36.37191854100007).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at 1.43°, u -7.09..7.09 m,
       v -5.25..5.25 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 4.35 m / total 10.6 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

## Judge reviews

# Judge — 84003398 84003398
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/4/4 = 3.8
Verdict: PASS
Largest discrepancy: triangular window arches/trim and rear three-sided bay are only suggested; render painter-sorting makes some 1/1 windows read as triangles
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): White clapboard Carpenter Gothic church with steep gable, projecting bell tower, square belfry, octagonal tent spire with finial, brick end chimney and round gable window matches photo/Section 7. Footprint 14.2x10.5m, score 39.9, identity confident.
Regression/detail check: Windows regular 1/1, spire is correct tent roof (not statue), chimney present, no spurious dormers/signage.
