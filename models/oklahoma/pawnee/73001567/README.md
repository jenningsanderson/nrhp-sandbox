---
status: held
publishable: false
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
---
    nrhp_ref: "73001567"
    name: Pawnee Indian Agency
    state: oklahoma
    county: pawnee
    city: Pawnee
    address: E edge of Pawnee
    gers_id: 4f52cf27-8dc2-4b89-b5ae-db0efed00e49
    overture_version: 4
    status: held
    held_reason: "stage-5 fix applied; awaiting re-judge"
    lon: -96.78934747
    lat: 36.33777435
    eave_height_m: 3.25
    total_height_m: 5.5
    materials:
      nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001567.pdf
      nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001567.pdf
      nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001567
    sculpt: sculpt.py
    anchor:
      lon: -96.78934747
      lat: 36.33777435
      method: footprint-ring-vertex-mean (sculpt origin)
      verified: false
      footprint_source: overture 2026-12-16.0
      footprint_wkb_hex: 01030000000100000005000000b7b75b92833258c000ab23473a2b4240c8c38c3a843258c0b676ecb13e2b424074bff9c3853258c07b02171a3e2b42402d13341c853258c0c5364eaf392b4240b7b75b92833258c000ab23473a2b4240
      bbox:
      - -96.7894144
      - 36.3376979
      - -96.7892805
      - 36.3378508
    ---

    # 73001567 — Pawnee Indian Agency

    Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
    Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
    Status held: identity_held awaiting judge; rematch footprint not in matches candidates, superintendent residence unmodelled. No judge scores claimed; awaiting independent judge.

    ## Evidence (Section 7 read; Photos PDF viewed unless noted)

    Late-1870s Pawnee Indian Agency, gray sandstone, rectangular agency building facing south with narrow porch full width, new roofing/minor additions, leased as pharmacy; two-story stone superintendent house separated by couple hundred feet of lawn at north edge of school grounds (unmodelled). Photo 1 agency viewed: one-story stone, hipped/gabled roof, full-width south porch on posts, paired windows, door at east end; photo 2 superintendent residence.

    ## Match decision

    Chosen GERS `4f52cf27-8dc2-4b89-b5ae-db0efed00e49` v4, score None, dist 62 m,
    area 133.0 m², sources Microsoft ML Buildings. matches candidates: named modern Pawnee Agency complex 240.8m S rejected (1549m2), nearest 11.3x10.8m h4.77 rejected as superintendent residence; rematch in latest Overture file: 15.4x8.7m rotated rectangle 62m E of point, h3.49, pair separation ~75m matches nomination; assumptive identity_held.
    Anchor = footprint ring vertex-mean (-96.78934747, 36.33777435), never the NRHP point
    (-96.79004155299998, 36.337828251000076).

    ## Model / stages / palette / heights

    1. Massing: footprint-rooted block on footprint axes (u at -76.43°, u -7.68..7.68 m,
       v -4.33..4.33 m), roof/massing per nomination.
    2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
    3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
       lettering not modelled.

    Heights eave 3.25 m / total 5.5 m from nomination form and
    photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
    held_reason and match decision above; unseen elevations follow the documented
    rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: porch posts/beam/deck enlarged, eave trim band breaks oversized roof, windows enlarged. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 73001567 73001567
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: rematch footprint is 62m from NRHP point and not in match candidates (identity_held); full-width south porch on posts barely reads under an oversized dark roof
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): One-story rectangular stone agency form and paired windows/ east door are coded, but gray sandstone renders pale blank, porch is a thin sliver, and superintendent residence is unmodelled. Assumptive identity plus weak porch keeps it held.
Regression/detail check: Openings regular, no spurious dormers/chimney/spire; porch silhouette under-modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: rematch footprint is 62m from NRHP point and not in match candidates (identity_held); full-width south porch on posts barely reads under an oversized dark roof
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (porch posts/beam/deck enlarged, eave trim band breaks oversized roof, windows enlarged). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
