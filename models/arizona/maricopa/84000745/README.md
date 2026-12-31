---
nrhp_ref: '84000745'
name: Walker, Harry, House
state: arizona
county: maricopa
city: Tempe
address: 118 E. 7th St.
gers_id: 0686e525-0504-43b0-9e03-6aaa7b1236bb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.93724472
lat: 33.4235204
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000745
sculpt: sculpt.py
anchor:
  lon: -111.93724472
  lat: 33.4235204
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007abb6fc6fafb5bc0bfc1cd9838b64040671998cbfcfb5bc060b994a938b6404008115fdcfcfb5bc0986e6d3c33b640405053cbd6fafb5bc0f876a62b33b640407abb6fc6fafb5bc0bfc1cd9838b64040
  bbox:
  - -111.9373084
  - 33.4234366
  - -111.9371811
  - 33.4236042
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000745 — Walker, Harry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Single-story brick 40x40ft Classic Box Neo-Colonial/Georgian, symmetry truncated hipped roof central entry pediment-like ventilator gable front slope boxed eaves/cornice, offset recessed porch square columns crown moulding, paired double-hung windows panelled door toplight, rear porch glazed. NPS Text+Photos; front south to 7th.

## Match decision

Chosen GERS `0686e525-0504-43b0-9e03-6aaa7b1236bb` v1, score 32.3, dist 7.7 m,
area 209.9 m², sources ['Microsoft ML Buildings']. Nearest 32.3/7.7m/210m2 margin 10.0 assumptive identity_held; width 11.8m matches documented 40ft, depth 18.5m merged porch/rear, modelled 11.2x12m main+porch shrink flagged.
Anchor = footprint ring vertex-mean (-111.93724472, 33.42352040), never the NRHP point [-111.93712180299997, 33.42339093900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): brick palette; full pediment ventilator gable; rear glazed porch; steeper truncated hip.

Palette WALL [0.58, 0.33, 0.27, 1] ROOF [0.42, 0.38, 0.34, 1] ACCENT dark glass, TEXTURE brick.
Heights eave 3.8 m / total 6.0 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 84000745 Walker, Harry, House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3.5/3.5/3/2.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: brick house given a pale tan wall palette and the pediment-like ventilator gable is a token dormer; footprint depth is merged porch/rear extent
footprintProblem: merged

## Critique
Classic Box mass, truncated hip, offset recessed porch on square columns, paired double-hung windows, central door and cornice band are present. The hip reads almost flat, front symmetry/porch relationship is muddled in render, and brick colour is wrong despite brick texture. Width matches documented 40 ft but depth was shrunk from the merged footprint.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Paired windows regular; silhouette hip+porch present, ventilator gable undersized; chimney present, no signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: merged footprint depth shrink and assumptive-nearest identity cap footprint fit; modelled depth with porches exceeds the documented 40x40 ft Classic Box
footprintProblem: merged

### Critique
Brick palette is corrected, the pediment-like ventilator gable is now full-size on the front slope, rear glazed porch is added, and the truncated hip is steeper, with offset recessed porch, square columns, paired double-hung windows and cornice band. Ventilator still reads as a dormer box rather than an inset pediment and the front porch roof is hipped rather than recessed-flat.

### Regression / detail check
Regression vs stage-3: palette/ventilator improved, no unevidenced complexity; paired windows regular, hip+porch+ventilator silhouette present, chimney present. Merged/identity cap retained.
