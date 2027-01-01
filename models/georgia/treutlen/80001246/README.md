---
nrhp_ref: '80001246'
name: Treutlen County Courthouse
state: georgia
county: treutlen
city: Soperton
address: Courthouse Sq.
gers_id: 86ea064a-7824-444f-b752-0622a8f98432
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.59330907
lat: 32.377164
eave_height_m: 8.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001246
sculpt: sculpt.py
anchor:
  lon: -82.59330907
  lat: 32.377164
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f28414f2f7a554c03b84961a463040402e8cf4a2f6a554c0934d5e09493040403315e291f8a554c0c81231804b3040404b3d0b42f9a554c0f29716f5493040409eae939ff9a554c0ec1c5e6b4a30404061bb20c7fba554c0f405e3964530404003eacda8f9a554c00dde57e542304040da6dbce0f8a554c0847e4ba544304040c9337914f8a554c0dd3f16a243304040a5d35f54f7a554c0b3e8425145304040f28414f2f7a554c03b84961a46304040
  bbox:
  - -82.5934923
  - 32.3770415
  - -82.5931785
  - 32.3773041
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: ee1e1ab6-433a-4b17-be90-514a73be551a
  judge_agent: bc2448d5-6475-4305-80ff-5a687b6cd1ac
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001246 — Treutlen County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

1920 J.J. Baldwin, Neo-Classical, brick/stone trim, Doric amphiprostyle tetrastyle porticos projecting from main mass, entries with bracketed one-story pedimented doorway with cartouche in centre, cross plan all entrances open. Photos PDF 1-page not-digitized placeholder; Mapillary 300m returned 0. TEXT-ONLY: roof form, window arch rhythm and quoins inferred from Baldwin courthouse type and flagged; footprint stepped north strip only partly modelled as portico.

## Match decision

Chosen GERS `86ea064a-7824-444f-b752-0622a8f98432` v2, score 37.9, dist 2.1 m,
area 449.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 37.9, dist 2.1m, margin 20.6 over Treutlen County Library candidate (68m, rejected by name/distance); main mass 27.0x12.5m in footprint frame with portico projections both long sides.
Anchor = footprint ring vertex-mean (-82.59330907, 32.377164), never the NRHP point (-82.59349320399997, 32.37715382500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, quoins/pilasters, chimneys, porch/balcony/steps, clock/oculus/disc details as documented; lettering not modelled.
5. Fix (stage-5, f-ga3): amphiprostyle tetrastyle porticos re-centred on central doorways/building centre (u=-0.4, was -2.85), pyramid caps replaced with pediments, bracketed pedimented doorway + centred cartouche added front/back, steps re-centred, inferred corner quoins removed. Text-only roof/window-rhythm inference and stepped-footprint simplification remain flagged; bay rhythm unchanged.

Heights eave 8.0 m / total 10.5 m. Eave 8.0m/total 10.5m from two-story Baldwin form + footprint scale; Overture height 6.87m noted.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
Mapillary: searched only where NPS photos were not digitized (see evidence); no usable pano coverage found there, otherwise not needed.

## Judge reviews

# Judge review — 80001246 Treutlen County Courthouse

Independent judge (separate from sculptor, j-ga3, cache-ga3), stage-3 candidate render vs nomination Section 7/photos in cache. LOCAL ONLY.
Scores: 3/3/2/3/3 = 2.8
Verdict: HELD
Largest discrepancy: tetrastyle porticos are off-centre from the central doorways/cartouche and capped with pyramid roofs instead of pediments, breaking the cross-plan symmetry
footprintProblem: wrong-shape

Text-only (Photos not digitized, no Mapillary); judged vs Section 7. Amphiprostyle Doric porticos front/back, brick/stone palette and two-story mass are the right idea, but portico centre (-2.85) does not align with door centre, entablature+pyramid is not a pediment, bracketed pedimented doorway is reduced to an arch+disc cartouche, and arched ground windows/quoins/hip roof are inferred without evidence. Stepped footprint strip is simplified, hence wrong-shape. Regression/detail: bays regular; cartouche is a disc, no chimneys/signage documented.
Pass bar: mean>=3.5, none<3, footprint>=3 (massing/roof, openings/bays, features, materials/color, footprint fit).

## Independent re-judge rj-ga8b-ga1 (stage-5)

Re-judge separate from sculptor/fixer. Section 7 + tranche-cache photos read
(text-only where Photos not digitized, as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and rendered with
pipeline/render_gltf_png.py, compared against evidence and stage-3 render.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit (pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/2/3/3/3 = 2.8
Verdict: HELD
Largest discrepancy: half of each long facade is completely blank, breaking the cross-plan bay rhythm; roof form and window rhythm remain inferred from text-only evidence
footprintProblem: wrong-shape

Text-only (Photos not digitized, no Mapillary). Stage-5 verified: amphiprostyle tetrastyle Doric porticos re-centred on central doorways, pyramid caps replaced with pediments, bracketed pedimented doorway with centred cartouche front/back, steps re-centred, unevidenced corner quoins removed. Held: blank facade half is the dominant defect, stepped footprint strip only partly modelled as portico (wrong-shape), brick pale with weak stone trim, all-entrances cross plan not legible. Regression vs stage-3: portico symmetry improved with no added complexity; windows regular where present, no chimneys/dormers/signage invented.
