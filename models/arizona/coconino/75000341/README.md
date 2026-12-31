---
nrhp_ref: '75000341'
name: Homestead, The
state: arizona
county: coconino
city: Flagstaff
address: 3 mi. N of Flagstaff on U.S. 180
gers_id: e38ed0a7-526f-4686-90a8-b4124f3a90cd
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.66394834
lat: 35.23484669
eave_height_m: 5.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000341
sculpt: sculpt.py
anchor:
  lon: -111.66394834
  lat: 35.23484669
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000007c9a76c7dea5bc0349a01d30e9e414007848c367dea5bc0154d0c6e109e4140bf41203c7fea5bc06831c225119e414083e1b77c7fea5bc063a8d4360f9e4140e33444157eea5bc070287cb60e9e4140547a5c0a7eea5bc093fe5e0a0f9e414007c9a76c7dea5bc0349a01d30e9e4140
  bbox:
  - -111.6640312
  - 35.234824
  - -111.6638924
  - 35.2348983
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000341 — Homestead, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

The Homestead: 2-story 30ft-square log saltbox (1886) under white clapboard, shingle roof, two straddle-ridge chimneys, upstairs+downstairs front porches each on 6 turned posts (upper decorative railing, lower stone railing), shutters, rear second-floor shed dormer. Text+photo viewed. 72.6m2 candidate chosen over tied 180.7m2 by 30ft-square size.

## Match decision

Chosen GERS `e38ed0a7-526f-4686-90a8-b4124f3a90cd` v1, score 36.6, dist 3.4 m,
area 72.6 m², name None, sources ['OpenStreetMap'],
evidence ['dist 3.4m']. awaiting judge; tied-score duplicate footprint resolved by documented size.
Anchor = footprint ring vertex-mean (-111.66394834, 35.23484669), never the NRHP point [-111.66406599399994, 35.23485246800004].
Modelled rect 10.1×6.5 m on footprint PCA axes (u at -16.9°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 4, sides 3, floors [(0.9, 2.7), (3.7, 5.2)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.88, 0.86, 0.8, 1] / roof [0.4, 0.38, 0.36, 1] / accent [0.3, 0.35, 0.3, 1], texture clapboard — from documented materials, not generic tan.
Heights eave 5.4 m / total 7.6 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

resized to documented 30ft-square centred; true saltbox profile (steep front/long rear slopes); double porches attached, 6 posts each, stone lower rail; chimneys trim (not green); rear dormer shrunk. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 75000341 The Homestead (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: modelled 10.1x6.5m rectangle vs documented 30ft-square (9.1x9.1m) saltbox; depth/footprint too small
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Two-story white-clapboard mass, double front porches and two straddle-ridge chimneys are present and footprint was size-resolved over a tied larger candidate, but saltbox roof profile is broken by an oversize rear shed-dormer form, porch posts are thin not turned, shutters/stone-vs-decorative railings do not read, chimneys render green.

## Regression / detail check
Porch roof planes detached/slatted; window X panes regular but oversize; dormer evidenced (rear shed) but mis-scaled; no signage invented.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/4/4/2 = 3.20
Verdict: HELD
Largest discrepancy: modelled 30ft-square saltbox sits in too-small 72.6m2 chosen footprint and roof planes overlap chaotically
footprintProblem: too-small

### Critique
Stage-5 resized to documented 30ft-square, attempted true saltbox profile, attached double porches with 6 posts each and stone lower rail (legible opposite view), trim chimneys, shrunk rear dormer. White clapboard palette correct. Roof still renders as overlapping fragmented planes rather than clean steep-front/long-rear saltbox, windows X shards, shutters absent.

### Regression / detail check
Green chimney regression fixed; porches attached, no floating elements. Roof complexity without clean evidence is a detail regression vs stage-3 simplicity; dormer/chimneys evidenced.
