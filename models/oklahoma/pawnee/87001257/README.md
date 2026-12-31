---
status: held
publishable: false
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.5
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
    nrhp_ref: "87001257"
    name: Ralston Opera House
    state: oklahoma
    county: pawnee
    city: Ralston
    address: 501--503 Main St.
    gers_id: 9b612bca-cc99-4582-a2b0-82dd863b1702
    overture_version: 2
    status: held
    held_reason: "stage-5 fix applied; awaiting re-judge"
    lon: -96.73183634
    lat: 36.50424476
    eave_height_m: 8.65
    total_height_m: 9.85
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001257.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001257.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001257
    sculpt: sculpt.py
    anchor:
      lon: -96.73183634
      lat: 36.50424476
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 010300000001000000090000008a671a5eda2e58c039317fe085404240dc3c1fafd12e58c033d06ba2854042408f71c5c5d12e58c04eebdbee8a4042403ff38304d62e58c01e673ff78a40424081cb0814d62e58c0d54cadad8e404240031ab677d72e58c010093ab58e404240b537537cd72e58c0aca525fb8c40424013060a61da2e58c02f281df68c4042408a671a5eda2e58c039317fe085404240
      bbox:
      - -96.7320788
      - 36.5040782
      - -96.7315481
      - 36.5043551
    ---

    # 87001257 — Ralston Opera House

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
    Status held: awaiting independent judge; footprint merged block, opera house 50x80ft segment modelled only, footprintProblem merged/too-big. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    1902 Ralston Opera House 50x80ft two-story native sienna sandstone, six bays wide, two commercial spaces ground + theatre upper, front rusticated stone, rear/side flat rough, Metzger cast-iron storefront wood windows two doors entresole centre opening to upper floor, canopy below entresole, upper six stilted arch-head 1/1 windows symmetrical, parapet rusticated/smooth stone battlement impression pinnacles each end cartouche top centre. Photo front facing north viewed, adjacent building east.

    ## Match decision

    Chosen GERS `9b612bca-cc99-4582-a2b0-82dd863b1702` v2, score 90.0, dist 0.0 m,
    area 1033.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint but area 1033.5m2 / 47.9x30.1m merged block vs documented 15.2x24.4m; segment aligned to NRHP point + north stage bump modelled, merged flagged, identity confident for segment.
    Anchor = footprint ring vertex-mean (-96.73183634, 36.50424476), never the NRHP point
    (-96.73187795599995, 36.50415744700007).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at -0.99°, u -21.8..26.11 m,
       v -17.96..12.13 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 8.65 m / total 9.85 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: deepened brick, enlarged arched windows/storefront, pilasters, cornice and sign parapet. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 87001257 87001257
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: merged block footprint 1033m2/47.9x30.1m vs documented 50x80ft opera house; only segment modelled and six arched upper windows/storefront barely read on the edge face
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story sienna sandstone mass and canopy are suggested, but rusticated parapet battlements, pinnacles, cartouche, cast-iron storefront and entresole do not read. Identity confident for segment, footprint merged/too-big.
Regression/detail check: Arched windows regular where visible, no spurious dormers/chimney; parapet silhouette detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/2.5/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: merged block footprint 1033m2/47.9x30.1m vs documented 50x80ft opera house; only segment modelled and six arched upper windows/storefront barely read on the edge face
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (deepened brick, enlarged arched windows/storefront, pilasters, cornice and sign parapet). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
