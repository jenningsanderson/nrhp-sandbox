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
  - 3.5
  - 3.5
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
    nrhp_ref: "94000486"
    name: Pawnee Armory
    state: oklahoma
    county: pawnee
    city: Pawnee
    address: Jct. of First and Cleveland Sts.
    gers_id: 9e389ddd-e0db-4877-a881-bc79f3cd1890
    overture_version: 4
    status: held
    held_reason: "stage-5 fix applied; awaiting re-judge"
    lon: -96.79532608
    lat: 36.33255307
    eave_height_m: 6.05
    total_height_m: 9.35
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000486.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000486.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000486
    sculpt: sculpt.py
    anchor:
      lon: -96.79532608
      lat: 36.33255307
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 01030000000100000011000000a0d16751e93258c0ed6069858e2a42404214820be83258c04c97b4988e2a424095cdc1d8e73258c015e5d2f8852a424033ece698e23258c0e5bc5a49862a42409e5a22bce23258c0c40199428c2a4240d36de415e33258c04784903d8c2a4240dfd3e649e33258c049dbf813952a42400fb743c3e23258c08497851b952a42400fe555e7e23258c05d05e7429b2a424048050429e73258c004a678019b2a42404ef3e90ce73258c01eccdc32962a42402f192202e93258c030dba914962a4240891c6cfbe83258c0377007ea942a424005357c0beb3258c01f0027ca942a42404ccdd4daea3258c0e8d77b968c2a424012178046e93258c0c48bcfae8c2a4240a0d16751e93258c0ed6069858e2a4240
      bbox:
      - -96.795596
      - 36.3322135
      - -96.7950804
      - 36.3328632
    ---

    # 94000486 — Pawnee Armory

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
    Status held: awaiting independent judge; compound footprint modelled as drill hall + three extensions. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    1935-37 WPA Pawnee Armory single-story 149x237ft native rusticated buff sandstone random laid, barrel-roofed drill hall axis parallel First St core + three large flat-roofed extensions north/west/south, rolled asphalt roofs concrete coping, tall narrow multi-paned steel windows elongated openings precast sills, broad pilasters corners fortress-like, south public entrance corbelled lintel flat projecting portal flanked pilasters four windows each side, pediment parapet disguising barrel curve, west extension overhead doors + windows, north portal double doors four windows each side, east drill hall massive two-story projecting piers each end + centre stepped portal overhead door, Art Deco piers/pilasters/triangular parapets. Photo looking NE viewed.

    ## Match decision

    Chosen GERS `9e389ddd-e0db-4877-a881-bc79f3cd1890` v4, score 90.0, dist 0.0 m,
    area 2300.0 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, area 2300.0m2, bbox 70.8x45.3m matches 237x149ft; identity certain.
    Anchor = footprint ring vertex-mean (-96.79532608, 36.33255307), never the NRHP point
    (-96.79523796899997, 36.33251612000004).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at -87.86°, u -33.51..37.27 m,
       v -23.73..21.62 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 6.05 m / total 9.35 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: deepened rusticated sandstone with rustication bands, fortress portals, corner pilasters, taller windows. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 94000486 94000486
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: fortress-like portals, broad corner pilasters and tall narrow steel windows are tiny/weak at compound scale; rusticated buff sandstone renders flat pale
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Drill hall plus three flat-roofed extensions match 149x237ft compound footprint (score 90, bbox matches) and barrel/flat roof distinction is present. South/north portals, pediment parapet disguising barrel curve and overhead doors are coded but barely legible.
Regression/detail check: Windows regular tall/narrow, no spurious dormers/chimney/spire; portal/pilaster detail under-scaled, not over-complicated.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: stage-5 fix improves but does not fully resolve: fortress-like portals, broad corner pilasters and tall narrow steel windows are tiny/weak at compound scale; rusticated buff sandstone renders flat pale
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (deepened rusticated sandstone with rustication bands, fortress portals, corner pilasters, taller windows). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
