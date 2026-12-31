---
nrhp_ref: '84000734'
name: Mullen, C. P., House
state: arizona
county: maricopa
city: Tempe
address: 918 Mill Ave.
gers_id: aabdbdee-ce20-46d6-8a2e-79b4071b65e6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9402575
lat: 33.4197885
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000734.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000734.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000734
sculpt: sculpt.py
anchor:
  lon: -111.9402575
  lat: 33.4197885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a75ce15d2efc5bc04c530438bdb54040a75ce15d2efc5bc05969520abab5404025ccb4fd2bfc5bc05969520abab5404025ccb4fd2bfc5bc04c530438bdb54040a75ce15d2efc5bc04c530438bdb54040
  bbox:
  - -111.94033
  - 33.41974
  - -111.940185
  - 33.419837
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000734 — Mullen, C. P., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Period/Georgian Revival single-story frame rectangular, shingled pitched roof, symmetrical facade, pedimented-gable portico scrollwork/brackets over central door, two triplet square pillars frieze/crosspieces, gable boxed eaves/louvered vents/returns, casement triplets front pairs elsewhere, front awnings. NPS Text+Photos; front west to Mill.

## Match decision

Chosen GERS `aabdbdee-ce20-46d6-8a2e-79b4071b65e6` v2, score 31.1, dist 8.9 m,
area 144.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. REJECT nearest eabf5f6a 31.6/8.4m (also candidate for 84000740, duplicate GERS) and choose aabdbdee 31.1/8.9m/144m2: north pair with Scudder small house at same latitude, size fits single-story house; reassignment convergence identity_held, duplicate flagged not sculpted.
Anchor = footprint ring vertex-mean (-111.94025750, 33.41978850), never the NRHP point [-111.94009384799995, 33.41971561400004].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): portico scrollwork/brackets and frieze crosspieces added (identity cap stands).

Palette WALL [0.86, 0.84, 0.78, 1] ROOF [0.44, 0.4, 0.36, 1] ACCENT dark glass, TEXTURE clapboard.
Heights eave 3.4 m / total 5.8 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 84000734 Mullen, C. P., House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity is a reassignment after rejecting the duplicate-GERS nearest candidate, so footprint fit is capped; portico scrollwork/brackets are absent
footprintProblem: wrong-building

## Critique
Symmetrical single-story frame house, pedimented portico with triplet pillars, triplet front casements, paired side casements, awning slabs, gable vents and clapboard palette read well against the photo. Awnings are token sheds and the portico frieze/crosspieces are simplified. The north-pair/size convergence is plausible but unverified.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Casement triplets/pairs regular, no overlap; silhouette portico+gable correct; chimney present, no dormers/signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 4/4/3.5/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity is a reassignment after rejecting the duplicate-GERS nearest candidate, so footprint fit is capped below pass
footprintProblem: wrong-building

### Critique
Symmetrical single-story frame house, pedimented portico with triplet pillars, triplet front casements, paired side casements, awnings, gable vents and clapboard palette read well; stage-5 portico scrollwork/brackets, frieze crosspieces and stepped corner scrolls address the prior largest feature gap, though they are barely legible at render scale and awnings remain token sheds.

### Regression / detail check
Regression vs stage-3: improved portico detail, no unevidenced complexity; casement triplets/pairs regular, portico+gable silhouette correct, chimney present. Identity cap retained, so HELD despite mean at bar.
