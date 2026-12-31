---
nrhp_ref: '04000520'
name: West Winds Motel
state: oklahoma
county: beckham
city: Erick
address: 623 Roger Miller
gers_id: 3fe23086-4696-4f9b-bb7e-e0e7c4166405
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.873652
lat: 35.21540322
eave_height_m: 3.4
total_height_m: 4.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000520.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000520.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000520
sculpt: sculpt.py
anchor:
  lon: -99.873652
  lat: 35.21540322
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005125146cedf758c05006fd3b919b414096010c70e6f758c0df64c0fe909b414090e51368e6f758c06d2ddd6e939b41404b091c64edf758c0490f43ab939b41405125146cedf758c05006fd3b919b4140
  bbox:
  - -99.8738661
  - 35.2153624
  - -99.8734379
  - 35.215444
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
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

# 04000520 — West Winds Motel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; complex of two buildings + sign, north building modelled only, east building/sign unmodelled; identity_held (score<34). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1948 Mission Revival West Winds Motel, white stucco, red tile-shaped metal mansard parapet with low stepped flat peaks above each unit and red vertical diamond at peak centre, flat decorative stone wainscoting below windows rising around garage bays. North building: four motel units separated by four open garage bays, gently arched garage entrances, no south doorways (access via garages), two double-hung windows with shutters/awnings centred in each unit. East building (4 units, canopy) and neon bronco sign not modelled. Photos 1-3 viewed.

## Match decision

Chosen GERS `3fe23086-4696-4f9b-bb7e-e0e7c4166405` v2, score 29.2, dist 10.8 m,
area 318.8 m², sources OpenStreetMap, Microsoft ML Buildings. north building candidate score 29.2, dist 10.8m, area 318.8m2, 38.8x8.2m E-W rectangle north of courtyard; nearer fragments/east building rejected for this model as east wing/canopy pieces; nearest <=25m on Roger Miller/Route 66 frontage, assumptive, identity_held, complex flagged.
Anchor = footprint ring vertex-mean (-99.873652, 35.21540322), never the NRHP point
(-99.87340976099995, 35.21526802100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -1.19°, u -19.39..19.39 m,
   v -4.11..4.12 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
   lettering not modelled.

Heights eave 3.4 m / total 4.65 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: flat roof inset so red tile reads as mansard parapet only; pole sign panel added (east building absent from footprint). Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 04000520 West Winds Motel
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: only the north building of a two-building motel complex is modelled (east building and neon bronco sign absent), identity_held at score 29.2, and the red tile mansard parapet reads as a full red roof
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long E-W bar with four units/garage bays, white stucco and red parapet peaks/diamonds coded, but garage arches and paired shuttered windows are small in render and stone wainscoting barely reads. Complex incompleteness plus assumptive match keeps it held despite correct general form.
Regression/detail check: Unit/garage rhythm regular, no spurious dormers/chimney (small roof vent-like element only); missing sign/east wing is the silhouette gap.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/2.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: only the north building of a two-building motel complex is modelled (east building and neon bronco sign absent), identity_held at score 29.2, and the red tile mansard parapet reads as a full red roof
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (flat roof inset so red tile reads as mansard parapet only; pole sign panel added (east building absent from footprint)). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
