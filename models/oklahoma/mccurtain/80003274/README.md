---
nrhp_ref: '80003274'
name: Tiner School
state: oklahoma
county: mccurtain
city: Broken Bow
address: E of Broken Bow
gers_id: 67dc8d5e-fcfa-44ba-85bc-1777bf6821a1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.63453173
lat: 34.0399742
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003274
sculpt: sculpt.py
anchor:
  lon: -94.63453173
  lat: 34.0399742
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e02582829ca857c03171f5ad200541400389377c9ca857c05b6ca4b61e054140390f27309da857c04a2fc5b01e05414021b64f229da857c0b7afa82d1a0541408dff4cce9aa857c016e6f3401a05414081f56ee29aa857c07e6a61bb20054140e02582829ca857c03171f5ad20054140
  bbox:
  - -94.634594
  - 34.0398614
  - -94.6344486
  - 34.0400614
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003274 — Tiner School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1921 Tiner School one-room frame clapboard, recessed porch, hip roof now sheet metal, double-hung sash along each side, approx 27x35 ft, wood stove chimney. Photos: front recessed entry with sign, 7 tall side windows.

## Match decision

Chosen GERS `67dc8d5e-fcfa-44ba-85bc-1777bf6821a1` v4, score 35.6, dist 4.4 m,
area 260.3 m², sources Microsoft ML Buildings. score35.6 dist4.4m but footprint 260m2 21.9x13.1 oversize vs 88m2 school; model nomination block offset within footprint, identity_held oversize/merged.
Anchor = footprint ring vertex-mean (-94.63453173, 34.0399742), never the NRHP point
(-94.63446611099994, 34.04010106100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.2×10.7 m block on footprint axes
   (u at 0°, front at +v, centre offset 0,2 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): added recessed entry porch roof/posts, enlarged entry sign panel (lettering not modelled), taller side sash and foundation band; oversize footprint remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 3.6 m / total 6.0 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 80003274 Tiner School
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: footprint 260m2/21.9x13.1m is oversize vs approx 27x35ft (88m2) school; nomination block offset within footprint, identity_held oversize/merged
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): One-room clapboard school with sheet-metal hip roof, wood-stove chimney and tall side sash windows matches photos; recessed porch/entry sign not visible in render. Form good, footprint fit poor.
Regression/detail check: Side windows regular tall sash, chimney correct, no spurious dormers/spire; entry sign missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint 260m2/21.9x13.1m is oversize vs approx 27x35ft (88m2) school; nomination block offset within footprint, identity_held oversize/merged
footprintProblem: too-big
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (added recessed entry porch roof/posts, enlarged entry sign panel (lettering not modelled), taller side sash and foundation band; oversize footprint remains held). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
