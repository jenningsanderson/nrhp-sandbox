---
nrhp_ref: '85002983'
name: Golden Valley County Courthouse
state: north-dakota
county: Golden Valley
city: Beach
address: First Ave. SE
gers_id: 72a29425-1012-42a2-ad51-c10564e41d5d
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Historic composition
  now at documented 43x76ft inside merged 639m2 footprint, but broken-pediment/Palladian entry still not
  readable and brick renders pale beige vs dark brick/white bands.
lon: -104.00443505999999
lat: 46.91344058
eave_height_m: 10.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002983.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002983.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002983
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Historic composition
    now at documented 43x76ft inside merged 639m2 footprint, but broken-pediment/Palladian entry still
    not readable and brick renders pale beige vs dark brick/white bands.
  sculptor_agent: 3c4cc55c-7a75-4f12-bd25-0520e260e669
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 2.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -104.00443505999999
  lat: 46.91344058
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000e15dd32849005ac0187ecbf7e7744740cf3a996e48005ac01e83baede77447409983fb5c48005ac064575a46ea7447405e995c3148005ac0a618d643ea7447401821e12046005ac04de77926ea74474041727cfe45005ac03365f1acee7447403403a61d48005ac08c964dcaee7447406487421548005ac0a348ade6ef74474021b7baf74b005ac002ad0a1ef0744740fd9820344c005ac054686a23e8744740e15dd32849005ac0187ecbf7e7744740
  bbox:
  - -104.0046511
  - 46.9133279
  - -104.0042721
  - 46.9135778
publishable: false
---

# 85002983 — Golden Valley County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity),
`stage-3.gltf` (materials candidate; no stage-4, judge gate). Stage-3 is
hash-identical to a fresh no-arg run. Independent judge review pending —
no quality score is claimed by the sculptor.

## Evidence

Nomination description + Photos (from northwest, 1984) read/viewed. Nomination text/photos are canonical for form; Overture
footprint roots placement/scale. See `sculpt.py` header for the full
evidence summary actually read/viewed.

## Match decision

building certain by name-similarity (Golden Valley County Building) + 2.0m, score 56.3; footprint expanded/merged east lobe. Chosen GERS `72a29425-1012-42a2-ad51-c10564e41d5d` v1,
639.0 m², score 56.3, 2.0 m from NRHP point,
Overture 2026-12-16.0. Anchor = footprint ring vertex-mean
(-104.00443505999999, 46.91344058), never the NRHP point.
Held-candidate: footprint oversize/merged: 639m2 chosen footprint vs nomination 43x76ft plan (~320m2 with entry); historic east composition modelled inside footprint extent; pending independent judge

## Model / stages

1 main block + east projection, hipped roofs; 2 Palladian entry composition and window rhythm; 3 raised basement, white string courses/frieze, double pilasters/entablature, broken pediment, quoins, steps, chimney. Rendered vs 1984 photo.

## Stage-5 fix round (2026-12-30)

Historic composition rebuilt at documented size (43x76 ft main + 8x22 ft entry) inside the oversize/merged footprint instead of spreading over it; merged east lobe left unmodelled. Entry bay given a broken-pedimented gable over the Palladian window, brick darkened against white bands. Footprint-fit trap remains as judged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
