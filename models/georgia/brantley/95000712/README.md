---
nrhp_ref: '95000712'
name: Brantley County Courthouse
state: georgia
county: brantley
city: Nahunta
address: 117 Brantley St.
gers_id: e7f8aea9-8b2f-4d76-aa2e-9e5afcaadb42
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.98155314
lat: 31.20300895
eave_height_m: 7.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000712.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000712.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000712
sculpt: sculpt.py
anchor:
  lon: -81.98155314
  lat: 31.20300895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b4983336cf7e54c05e6f511cf6333f40269f6868cd7e54c09f724c16f7333f409d73a6bfcd7e54c042c7b370fe333f4054ec1e8fcf7e54c0d8440b75fd333f40c5484096cf7e54c0d1f7640ffe333f40e7f5717ed47e54c091cc8f64fb333f40229bf573d47e54c0ebbb6c85fa333f40102accd6d57e54c0339c7cc4f9333f40c2d43b81d57e54c07e384888f2333f406a053c1fd47e54c00cd98a47f3333f40c3088618d47e54c0e3a194b5f2333f4019bd642dcf7e54c023cd6960f5333f40b4983336cf7e54c05e6f511cf6333f40
  bbox:
  - -81.9818017
  - 31.2029195
  - -81.9812871
  - 31.2031012
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: ee1e1ab6-433a-4b17-be90-514a73be551a
  judge_agent: bc2448d5-6475-4305-80ff-5a687b6cd1ac
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000712 — Brantley County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

1930 T.J. Darling, two-story brick Colonial Revival, hipped asphalt-shingled roof, brick foundation, front/rear central entrance bay projected with recessed adjacent bays and outer bays flush; front bay gable-front roof, clock, small tower, second-story arched french doors + balcony, recessed arched entrance double doors semi-elliptical fanlight; rear identical minus clock/tower; paired 1/1 windows stone lintels/stools; 1978 one-story east/west wings hipped roofs. Photos 1-6 viewed (front with cupola/clock, rear parking elevation). Front assumed south (-v).

## Match decision

Chosen GERS `e7f8aea9-8b2f-4d76-aa2e-9e5afcaadb42` v2, score 56.8, dist 8.2 m,
area 662.9 m², sources OpenStreetMap, Microsoft ML Buildings. score 56.8, dist 8.2m, name-sim 1.00 exact, margin 49.2; footprint decomposes cleanly main 29.0x14.9m + wings to 47.7m total.
Anchor = footprint ring vertex-mean (-81.98155314, 31.20300895), never the NRHP point (-81.98159632499994, 31.202860092000037).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, quoins/pilasters, chimneys, porch/balcony/steps, clock/oculus/disc details as documented; lettering not modelled.
5. Fix (stage-5, f-ga3): recessed adjacent bays / outer bays flush with projected centre modelled front+rear; paired 1/1 windows split into pairs on correct faces; clock tower/cupola enlarged (square louvered stage, pyramidal cap, finial, total 11.8->12.6m) per photo 1. Front-inferred-south caveat unchanged; wing/bay rhythm unchanged.

Heights eave 7.6 m / total 11.8 m. Eave 7.6m, main ridge 10.0m, cupola total 12.6m (stage-5) from form + photo proportion; Overture height 6.69m noted.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
Mapillary: searched only where NPS photos were not digitized (see evidence); no usable pano coverage found there, otherwise not needed.

## Judge reviews

# Judge review — 95000712 Brantley County Courthouse

Independent judge (separate from sculptor, j-ga3, cache-ga3), stage-3 candidate render vs nomination Section 7/photos in cache. LOCAL ONLY.
Scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: recessed adjacent bays are not modelled (flat facade behind projected centre) and the clock tower/cupola is far too small and squat vs photo 1
footprintProblem: none

Section 7 + photos 1-2 viewed. Two-story brick Colonial Revival mass, hipped roof, projected central bays front/rear, arched entry/French doors, balcony, clock disc and 1978 one-story hipped wings all present and footprint decomposition is convincing. But outer bays should project flush with centre with recessed bays between; paired 1/1 windows render as single wide units with weak stone lintels/stools; cupola/tower silhouette is token-sized. Front orientation inferred south. Regression/detail: bay rhythm regular, clock present (not a spire), no chimneys documented.
Pass bar: mean>=3.5, none<3, footprint>=3 (massing/roof, openings/bays, features, materials/color, footprint fit).

## Independent re-judge rj-ga8b-ga1 (stage-5)

Re-judge separate from sculptor/fixer. Section 7 + tranche-cache photos read
(text-only where Photos not digitized, as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and rendered with
pipeline/render_gltf_png.py, compared against evidence and stage-3 render.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit (pass mean>=3.5, none<3, footprint>=3).

Final scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: one outer front bay is a blank wall and the clock tower/cupola remains small and weakly legible versus Photo 1, with front orientation still inferred south
footprintProblem: none

Stage-5 verified: recessed adjacent bays with outer bays flush front+rear, paired 1/1 windows split into pairs, enlarged louvered clock tower/cupola with pyramidal cap/finial. Massing (hipped main block + 1978 one-story hipped wings, projected centre) and footprint (score 56.8, name-sim 1.00, clean main+wings decomposition) are strong. Held just below bar: blank outer bay breaks paired-window rhythm, arched French doors/balcony and fanlight entrance weakly legible in render, brick pale tan vs dark brick photo, asphalt roof ok. Regression vs stage-3: no irregular windows; cupola is a small tower not a spire/statue, no chimneys/signage invented.
