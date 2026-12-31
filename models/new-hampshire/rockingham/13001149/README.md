---
nrhp_ref: 13001149
name: North Hampton Library
state: new-hampshire
county: rockingham
city: North Hampton
address: 237 Atlantic Ave.
gers_id: 1e3ca6d9-aabf-4f58-b0c4-5f2ac89b7e53
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-1): reassigned 186m2 merged original+rear
  bay+1955 addition footprint, identity_held; entry fieldstone/Tudor-arch and leaded
  casements token (JUDGE, mean 3.00 HELD)'
lon: -70.83040101
lat: 42.97339469
eave_height_m: 4.6
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001149
sculpt: sculpt.py
anchor:
  lon: -70.83040101
  lat: 42.97339469
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000d4f9a69f26b551c0e736e15e997c45407b3b78dc26b551c0adc8433a977c454022f312ad26b551c0894e852e977c45406fec7eba26b551c0124c35b3967c454010b9cfe025b551c09ba50980967c454022f6aee625b551c024ffdd4c967c45404c33ddeb24b551c0dddc4e11967c4540055669e624b551c054837a44967c454029a5b10724b551c01e9eca0e967c4540dcab45fa23b551c02a60f18a967c4540ca575de223b551c018231285967c454023168ca523b551c05391afa9987c4540766d6fb724b551c0173147ea987c45408e9834a124b551c0e18d16b1997c454047e9d2bf24b551c01d4aa3b8997c4540f9ef66b224b551c0934cf3339a7c45409a71642f25b551c0813d26529a7c454011bc6b1a25b551c0fea0890b9b7c45403aabaa3c26b551c03fbe29519b7c45402ecfde7426b551c0ed3bd054997c4540d4f9a69f26b551c0e736e15e997c4540
  bbox:
  - -70.8304969
  - 42.9733294
  - -70.8303007
  - 42.9734899
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-1): reassigned 186m2 merged
    original+rear bay+1955 addition footprint, identity_held; entry fieldstone/Tudor-arch
    and leaded casements token (JUDGE, mean 3.00 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13001149 — North Hampton Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Text+photos in Text PDF: 1907 library 44x24ft, fieldstone endwalls/foundation, south facade high fieldstone entry surround Tudor-arch double doors under projecting gable heavy timber brackets/vergeboards/beam lettering, stucco half-timber walls, leaded casement pairs, eyebrow dormers, stone corner buttresses through roof granite coins/caps, half-timber E/W gables vergeboards triple casements + square window above, rear shingle wall central gabled bay, 1955 gabled stucco addition NW, asphalt roof, brick chimney rear slope.

Mapillary: see evidence above; imagery CC BY-SA 4.0 with creator named where used, otherwise not used / none found.

## Match decision

REJECTED nearest 392415fd dist11.4m from offset NPS point: 10.7x21.3m transposed vs 44x24ft and 177m north of town hall, no convergence. Reassigned 1e3ca6d9 from state file (also town-hall tranche candidate): anchor = nomination Bing pin 42.973394,-70.830387, area186 merged original+rear bay+1955 addition, E-W extent fits 44ft facade. identity_held.
Chosen GERS `1e3ca6d9-aabf-4f58-b0c4-5f2ac89b7e53` v4, identity: assumptive identity_held: reassigned by nomination/Bing pin, additions merged.
Anchor = footprint ring vertex-mean (-70.830401010, 42.973394690), never the NRHP point [-70.82994219599993, 42.975087046000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis 0° from east, roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, dormers/pinnacles as documented; lettering not modelled.

5. Fix: fieldstone endwalls thinned to skins and corner buttresses slimmed/stepped in fieldstone tone (were oversize dark-brown slabs); half-timber rails/studs added on stucco front/rear; eyebrow dormers lowered/widened; 1955 addition shifted west of rear bay and lowered so roofs no longer tangle.

Heights eave 4.6 m / total 7.3 m from nomination/web form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 13001149 North Hampton Library
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Fieldstone endwalls/buttresses are oversize dark-brown slabs; shrink to stone buttresses/endwalls and add half-timbering.
footprintProblem: merged
Main 13.4x7.3m block matches 44x24ft, projecting entry gable, rear bay and 1955 addition present but addition roof mass tangles render.
Casement rhythm regular; eyebrow dormers modelled as conventional dormers, leaded/Tudor-arch detail token.
Stucco tone plausible, but dark-brown accent endwalls/buttress boxes overwhelm fieldstone/stucco/half-timber palette.
Assumptive reassignment by nomination pin; footprint merges original+additions (186 m2), fit fair only.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Entry fieldstone surround/Tudor-arch detail and leaded casements remain token; chimney is stone-toned, not brick.
footprintProblem: merged
Improvement vs prior 2.80: endwall skins and slim stepped buttresses no longer overwhelm stucco, half-timbering is present, eyebrow dormers are lower/wider, and addition roofs are disentangled.
No material regression vs stage 3; half-timber rails are regular and documented, though dark. Merged original/additions footprint and held identity keep it below pass.
