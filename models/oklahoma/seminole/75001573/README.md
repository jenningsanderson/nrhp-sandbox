---
nrhp_ref: '75001573'
name: Grisso, W. E., Mansion
state: oklahoma
county: seminole
city: Seminole
address: 612 Hwy. 9E
gers_id: e4bebe61-7223-4e90-b344-d8cde1ae856f
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 22.6m score 17.4; awaiting judge'
lon: -96.66357041
lat: 35.24722473
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001573.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001573.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001573
sculpt: sculpt.py
anchor:
  lon: -96.66357041
  lat: 35.24722473
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000063c4f473792a58c0412f3773a39f4140c8ba1347792a58c018b08971a39f41402df64d50792a58c08ae76c01a19f414023e1d638762a58c0073763e2a09f4140cfcb7223762a58c075ac527aa69f41405e6cb5e2762a58c0b168df81a69f41409a1139d8762a58c03283424ea99f41407aefb95d792a58c0a3f66c67a99f414063c4f473792a58c0412f3773a39f4140
  bbox:
  - -96.663663
  - 35.247097
  - -96.663461
  - 35.247357
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 22.6m score 17.4; awaiting
    judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001573 — Grisso, W. E., Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1926 Spanish-tradition golden-beige brick mansion, bright earth-color tile roof, two-story arched living-room windows, Moorish scalloped arches, portico arches on Corinthian capitals/spiral columns, baroque door moulding, attached garage wing in photo. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `e4bebe61-7223-4e90-b344-d8cde1ae856f` v4, score 17.4, dist 22.6 m,
area 466.5 m², sources Microsoft ML Buildings, evidence ['dist 22.6m'].
identity_held: nearest 22.6m score 17.4; awaiting judge. Anchor = footprint ring vertex-mean (-96.66357041, 35.24722473), never the NRHP point [-96.66370790099995, 35.246901560000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.5×19.1 m block on footprint PCA axes (u at 76.4°,
   bbox scaled to footprint area), hip roof, 2 storey(s).
2. Openings: 6 front bays, 4 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 7.0 m / total 9.4 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): two-story arched windows + portico arch band/spiral columns (thickened) + garage-wing door made readable; golden-beige brick deepened. Identity_held unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 75001573 Grisso, W. E., Mansion
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/4/2 = 2.6
Verdict: HELD
Largest discrepancy: identity_held nearest (score 17.4, 22.6m); Moorish scalloped arches, portico spiral columns/Corinthian capitals, two-story arched windows and garage wing barely read
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Spanish-tradition mansion with bright tile hip roof and golden-beige brick present in form. Identity risk dominates.
Regression/detail check: Windows regular, tile roof correct, no spurious dormers/chimney; arch detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/4/2 = 2.90
Verdict: HELD
Largest discrepancy: identity_held nearest (score 17.4, 22.6m); Moorish scalloped arches, portico spiral columns/Corinthian capitals, two-story arched windows and garage wing barely read
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (two-story arched windows + portico arch band/spiral columns (thickened) + garage-wing door made readable; golden-beige brick deepened). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
