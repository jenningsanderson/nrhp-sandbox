---
nrhp_ref: 83001122
name: Twaddle Mansion
state: nevada
county: washoe
city: Reno
address: 485 W. Fifth St.
gers_id: 4e7b8240-ab46-4d1d-b0b5-a3f41e101869
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.82094895
lat: 39.530295325000004
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001122
anchor:
  lon: -119.82094895
  lat: 39.530295325000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009c5dadc989f45dc01d88765fdfc343404979f71189f45dc05ea516a5dfc34340ef75ad1889f45dc0db5031cedfc34340dd0720b589f45dc02c29779fe3c3434025fc9ccc89f45dc05cad1397e3c34340f58e09e789f45dc026dcd039e4c343409a99f4528cf45dc0c791184ee3c34340060bccaf8bf45dc03acf3351dfc34340835ac2908bf45dc07c348b06dfc3434018d57d5b8bf45dc04d54cac6dec3434083b982128bf45dc0ac5c03b6dec34340f560f7c289f45dc00b1d8535dfc343409c5dadc989f45dc01d88765fdfc34340
  bbox:
  - -119.8210647
  - 39.5302341
  - -119.8208661
  - 39.5304024
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001122 — Twaddle Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1905 two-story wood-frame Colonial Revival mansion, narrow clapboard, river-rock foundation, hipped roof small dormers diamond panes, projecting bracketed eaves, curved/wrap porch fluted Ionic posts, pedimented entry cluster, decorative arched parlor window hood, corner pilasters (Section 7; photo southwest elevation).

Cache: `cache-tranche2-5b/83001122-Text.pdf`, `83001122-Photos.pdf`, `83001122-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 64.9, 0.1 m, name match, 221 m2. Anchor = footprint ring vertex-mean (-119.8209490, 39.5302953),
never the NRHP point. Footprint 221 m2, score 64.9, dist 0.1 m,
Overture name 'Twaddle Mansion', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 4 front bays, 3 side/rear bays, 2 floor(s),
   rect openings, features ['porch_wrap', 'dormers3', 'steps', 'bands'].
3. Materials/refinement: palette/texture (clapboard), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.6 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 6.971795082092285 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/3/3/2.5/2.5 = 2.80 HELD. Largest discrepancy: 18x18.4m block in 221m2 fp; arched parlor hood/pilasters/entry pediment absent, taupe wall.
Fix: Shrunk 14x15.5m, wrap porch curved corner + entry pediment cluster, arched parlor hood, corner pilasters, river-rock foundation, pale clapboard/dark glass.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
