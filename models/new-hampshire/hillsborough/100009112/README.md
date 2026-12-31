---
nrhp_ref: 100009112
name: Sullivan House
state: new-hampshire
county: hillsborough
city: Manchester
address: 1330 Union St.
gers_id: 35b9954e-4601-4f24-8bf4-b70be7a4b2c2
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-1): assumptive nearest footprint
  score 32.8 dist 7.2m, merged 17x36m outline; exterior form still style inference
  with no nomination/photo evidence, footprint fit 3 (JUDGE stage-5 re-judge)'
lon: -71.463449615
lat: 43.021023865000004
eave_height_m: 5.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009112
sculpt: sculpt.py
anchor:
  lon: -71.463449615
  lat: 43.021023865000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000fd868906a9dd51c046e97706b28245403e761728a9dd51c08143a852b38245407abf76d5a8dd51c0b6fa4564b38245403e5f0e16a9dd51c0cd785be9b5824540c7b2aa6faadd51c0a39d899fb582454097d2e92faadd51c01bda5b25b3824540c7702b73a9dd51c004c69f4db3824540df9bf05ca9dd51c087342a70b28245408567f805aadd51c0f246414bb28245402c4da5faa9dd51c09fbeafdbb1824540fcae63b7aadd51c0b7d26bb3b182454008a23891aadd51c0c4109436b0824540d9092fc1a9dd51c094ba0963b0824540928b7b3da9dd51c0b4893842ab8245407af02433a8dd51c03d6d437bab8245408c440d4ba8dd51c03177d267ac8245408099efe0a7dd51c0e3ab787eac8245405143650da8dd51c0064e113bae82454093077d44a7dd51c0ad78d965ae8245408c75bba8a7dd51c004842051b2824540fd868906a9dd51c046e97706b2824540
  bbox:
  - -71.4635447
  - 43.0208514
  - -71.4633342
  - 43.0211765
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-1): assumptive nearest
    footprint score 32.8 dist 7.2m, merged 17x36m outline; exterior form still style
    inference with no nomination/photo evidence, footprint fit 3 (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009112 — Sullivan House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Not digitized at NPS (placeholder PNG); no Mapillary pano. Web/NH DHR summary: 1932-33 Colonial Revival 'Little House' (House & Garden/W&J Sloane), high integrity, original plan/finishes. Exterior detail beyond style not in sources read; 2-story clapboard gable form, dormers, chimney are style-consistent inference flagged held.

## Match decision

assumptive: score32.8 dist7.2 area296.7, nearest by far (next 224m); footprint 17x36m includes main house north block + narrow south tail (garage/wing modelled low), identity_held for form detail. Anchor = footprint ring vertex-mean (-71.463449615, 43.021023865000004), never the NRHP point [-71.46354615999996, 43.02085492700007].
Primary GERS `35b9954e-4601-4f24-8bf4-b70be7a4b2c2` v2, score 32.8, dist 7.2 m, area 296.7 m².

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/tower/roof form per evidence (u at 0°).
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/spire detail as documented; lettering not modelled.

Heights eave 5.8 m / total 8.4 m from story count and photo proportion.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
5. Stage-5 fix (judge HELD 2.80, merged/no evidence): web check 2026-12-30 found no exterior-form evidence beyond Colonial Revival 'Little House', so invented dormers were removed, the house re-proportioned smaller within the merged footprint with a regular 3-bay front and small pedimented entry portico (style inference, flagged), side wing added, and the south tail lowered/narrowed with a garage door so it no longer dominates. Eave 5.8m/total 8.4m. Regression/detail check: render viewed, windows regular. Form evidence gap remains; awaiting re-judge.

## Judge reviews

# Judge review — 100009112 Sullivan House
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Exterior form is style inference with no nomination/photo evidence; obtain DHR/photo evidence and remodel dormers, porch, chimney and bay rhythm from it.
footprintProblem: merged
Footprint is assumptive (nearest by far) and merged: 17x36m outline includes main house plus narrow south tail modelled low as garage/wing.
Two-storey clapboard gable massing is plausible Colonial Revival but dormers, porch, chimney position and five-bay sides are invented.
Render shows a plain large block with X-artifact windows and a long low tail dominating the plan.
Palette (pale clapboard, dark roof) is generic, not documented for this house.
Held for identity/form evidence, not merely detail polish.

## Re-judge after stage 5
Re-judge scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Exterior form is still style inference with no nomination/photo evidence; obtain DHR/photo evidence and remodel porch, chimney and bay rhythm from it.
footprintProblem: merged
No score change vs prior 2.80: invented dormers removed and house re-proportioned smaller with a regular 3-bay front, which is more honest, but the pedimented entry portico and side wing are new flagged inference.
Regression check vs stage 3: windows regular and south tail lowered/narrowed with garage door, yet the low tail still dominates the plan in render within the merged 17x36 m footprint.
Held for identity/form evidence (assumptive nearest footprint), not detail polish.
