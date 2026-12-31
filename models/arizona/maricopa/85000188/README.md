---
nrhp_ref: '85000188'
name: Douglas, Lewis, House
state: arizona
county: maricopa
city: Phoenix
address: 815 E. Orangewood Ave.
gers_id: faf8d355-7075-4249-a261-d82e070a1a5f
overture_version: 2
status: finished
held_reason: null
lon: -112.06809874
lat: 33.54929812
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000188
sculpt: sculpt.py
anchor:
  lon: -112.06809874
  lat: 33.54929812
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000059d70d805d045cc0e860a2e650c6404053d21e8a5d045cc04f04711e4ec6404007c8e1dd5b045cc0ae0caa0d4ec640409066d1e05b045cc0a9f34d3f4dc64040c01eb86f5a045cc0327b34304dc6404049a69e605a045cc0189d876e51c6404019085d1d5b045cc0bf993d7551c64040d746e11f5b045cc0a16c25cf50c6404059d70d805d045cc0e860a2e650c64040
  bbox:
  - -112.0682092
  - 33.5492306
  - -112.0680162
  - 33.5493609
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000188 — Douglas, Lewis, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1923 two-story Colonial Revival white-painted brick, two intersecting saltbox gables E-W/N-S L plan, louvered gable vents, weathered wood shingles, north gable bay offset east battered chimney above ridge, NW entry recessed porch Dutch door sidelights eyebrow dormer, east screened porch eyebrow dormer, rear pergola/servants addition, grouped 3/1 double-hung black louvered shutters leaded ornamental window. NPS Text+Photos; guesthouse/breezeway/garage complex flagged, main footprint modelled.

## Match decision

Chosen GERS `faf8d355-7075-4249-a261-d82e070a1a5f` v2, score 90.0, dist 0.0 m,
area 197.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Point-in-footprint 90/0m/197m2 margin 57.7; L outline matches intersecting-gable main block. Complex guest/breezeway outside chosen footprint not modelled.
Anchor = footprint ring vertex-mean (-112.06809874, 33.54929812), never the NRHP point [-112.06806095399998, 33.54932173200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): asymmetric saltbox roofs both wings, recessed NW porch with Dutch door/sidelights + eyebrow dormer, battered chimney, screened porch panels, shutters non-accent.

Palette WALL [0.9, 0.88, 0.82, 1] ROOF [0.36, 0.3, 0.24, 1] ACCENT dark glass, TEXTURE brick.
Heights eave 5.6 m / total 8.4 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 85000188 Douglas, Lewis, House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3.5/3/2.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: saltbox-profile gables modelled as symmetric gables and the recessed NW entry porch with eyebrow dormer is not legible; guesthouse/breezeway complex omitted
footprintProblem: complex

## Critique
L-plan intersecting gables, white-painted brick palette, dark shingle roofs, grouped windows with black shutter boxes on the north face, chimney and screened porch attempt the Colonial Revival house. Dutch door/sidelights, battered chimney, leaded window and eyebrow dormers are token or absent. Point-in-footprint L outline fits the main block well; complex parts outside it are flagged, not modelled.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Windows regular, shutters only on one elevation; silhouette intersecting gables present but saltbox asymmetry missing; chimney present, eyebrow dormers token.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 4/3.5/3.5/4/4 = 3.80
Verdict: PASS
Largest discrepancy: guesthouse/breezeway/garage complex is omitted (main footprint only) and the recessed NW entry door/sidelights are not legible in renders
footprintProblem: complex

### Critique
Asymmetric saltbox-profile roofs on both intersecting L-plan wings, white-painted brick with dark shingle roofs, grouped windows with black shutters, battered chimney, screened porch panels and eyebrow dormers now match Section 7/photos well. NW porch deck/posts/shed roof are present but the Dutch door sits inside the main mass, and side/rear rows are inferred-regular.

### Regression / detail check
Regression vs stage-3: saltbox/entry/chimney improved, evidenced complexity only; windows regular, shutters non-accent, intersecting-gable silhouette correct. Complex flag noted as before; main L footprint itself fits point-in outline.
