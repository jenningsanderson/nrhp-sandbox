---
nrhp_ref: '79000776'
name: Idaho Republican Building
state: idaho
county: bingham
city: Blackfoot
address: 167 W. Bridge St.
gers_id: 284c2b05-e013-4380-b143-21fc71df5cdb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.346623033
lat: 43.18995935
eave_height_m: 4.6
total_height_m: 6.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000776.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000776.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000776
sculpt: sculpt.py
anchor:
  lon: -112.346623033
  lat: 43.18995935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003fb03e7933165cc0d7570d784f984540e3edf77a2d165cc0e1bc93aa489845408625790929165cc036882018519845408341e3d32d165cc0808351a4569845405e8da2bd30165cc07d7c9d2f51984540f2bc0adf31165cc065d87278529845403fb03e7933165cc0d7570d784f984540
  bbox:
  - -112.3468917
  - 43.1897176
  - -112.3462547
  - 43.1901441
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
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

# 79000776 — Idaho Republican Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Idaho Republican Building: one-story red brick, 50ft frontage x 35ft depth on W Bridge, recessed central entry flanked by pairs of large round-arched windows with triple-row brick voussoirs/pilasters and pebbled concrete sills/springers, metal marquee, cartouche in bracketed metal cornice, shallow arch over tiled pent roof between corner brick piers, nearly flat roof behind false front. Photo from southwest confirms arched pairs, pent tile roof, central arch/cartouche (lettering not modelled). Modelled at documented scale inset in merged footprint.

## Match decision

Top candidate score 90 point-in-footprint but 1186.2m2 merged block vs documented 162.6m2 — footprint_problem merged, historic portion inset at documented scale near point. Second candidate 735.2m2 also merged; rejected as equally oversize and not containing point.
Match confidence: medium (point-in merged block). Chosen GERS 284c2b05-e013-4380-b143-21fc71df5cdb v1, score 90.0, dist 0.0m, area 1186.2m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.346623033, 43.189959350), never the NRHP point [-112.34637803599998, 43.19002410100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2x10.7 m model on footprint axes (u at 142.3°, centre offset -11.4,-17.8 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.6 m / total 5.9 m from nomination form, documented dimensions and photo proportion.
Wall [0.55, 0.28, 0.2, 1], roof [0.45, 0.3, 0.24, 1], accent [0.85, 0.78, 0.64, 1], texture brick.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. red brick, arched window pairs with keystones, recessed entry/marquee, shallow tiled pent strip only (no pent slab), central arch/cartouche, bracketed cornice; merged inset cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Merged-inset arched window pairs complete and even (two pairs flanking entry, pair mullions, keystones, trim voussoir frames); recessed entry given cheeks, larger door and marquee on columns; cartouche/cornice enlarged. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 79000776 Idaho Republican Building

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 2/2/2/2/2 = 2.0
Verdict: HELD
Largest discrepancy: Round-arched window pairs rendered as X/teepee shapes under an overscaled brown pent-roof slab; recessed entry, cartouche cornice and red brick missing
footprintProblem: merged

Documented 50x35ft one-story building inset in merged 1186.2m2 footprint caps footprint fit. Photo arches with triple-row voussoirs and shallow central arch are not reproduced; beige walls contradict red brick.

Final scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Red brick, pent strip, cartouche arch and one arched pair improved vs stage-3, but arched window pairs incomplete/uneven across facade and recessed entry weak; merged footprint inset
footprintProblem: merged

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Arched pairs more even and recessed entry/marquee improved vs stage-5, but cartouche/cornice/pent arch weak, red roof slab dominates, documented building inset in merged footprint
footprintProblem: merged
