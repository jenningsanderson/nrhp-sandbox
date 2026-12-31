---
nrhp_ref: '84000733'
name: Morrow-Hudson House
state: arizona
county: maricopa
city: Tempe
address: 1203 E. Alameda Dr.
gers_id: 5b6db1df-806a-4cde-8f77-2066ef8c0288
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9178329
lat: 33.3997466
eave_height_m: 4.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000733.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000733.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000733
sculpt: sculpt.py
anchor:
  lon: -111.9178329
  lat: 33.3997466
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008cdafd2ac0fa5bc0850838842ab34040fe9b1727befa5bc014950d6b2ab340409f93de37befa5bc058207a5226b34040171230babcfa5bc0b728b34126b34040761a69a9bcfa5bc0df5339ed29b340407500c45dbdfa5bc0afcf9cf529b340408d429259bdfa5bc049d6e1e82ab3404005a73e90bcfa5bc0795a7ee02ab3404094331477bcfa5bc0c9e4d4ce30b340401b67d311c0fa5bc0db4fc6f830b340408cdafd2ac0fa5bc0850838842ab34040
  bbox:
  - -111.917979
  - 33.399605
  - -111.917753
  - 33.399932
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 84000733 — Morrow-Hudson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1.5-story brick, steep truncated pyramidal roof centre gables each slope, chimneys pierce east/west gables, north gable door to balcony encircling east/north/west, balcony is verandah roof on square posts/low concrete porch floor, main entry sidelights/transom segmental arch, individual double-hung slightly arched windows. NPS Text+Photos; front north to Alameda.

## Match decision

Chosen GERS `5b6db1df-806a-4cde-8f77-2066ef8c0288` v2, score 37.7, dist 2.3 m,
area 548.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 37.7/2.3m margin 28.5 but footprint 21x36m/549m2 merged rear extent; modelled main+verandah/balcony in north part within footprint, shrink flagged identity_held.
Anchor = footprint ring vertex-mean (-111.91783290, 33.39974660), never the NRHP point [-111.91772887899998, 33.39990525200005].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): brick-red palette; balcony/verandah encircles E/N/W (decks/posts/slabs/rails); full centre gables each slope; chimneys pierce E/W gables.

Palette WALL [0.58, 0.33, 0.26, 1] ROOF [0.4, 0.36, 0.32, 1] ACCENT dark glass, TEXTURE brick.
Heights eave 4.2 m / total 7.8 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 84000733 Morrow-Hudson House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3/3/3/2.5/2 = 2.70
Verdict: HELD
Largest discrepancy: balcony/verandah does not encircle east/north/west as documented, and centre gables on each roof slope are token dormers under a shallow truncated pyramid
footprintProblem: merged

## Critique
North verandah with posts, balcony slab/rails, arched entry/windows, four dormer-gables and two chimneys are attempted. Brick palette is pale tan rather than brick red, roof pitch/truncation reads flat-topped and low, and side balcony circulation is absent. Footprint is 549 m2 merged rear extent with the model shrunk into its north part, capping footprint fit.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Windows regular; silhouette pyramid+dormers present but centre gables underscaled, chimneys not clearly piercing east/west gables; no signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: merged 549 m2 footprint with model shrunk into its north part caps footprint fit; truncated pyramidal roof still reads shallow with oversize centre-gable dormers
footprintProblem: merged

### Critique
Brick-red palette is corrected, balcony/verandah now encircles east/north/west with decks, posts, slabs and rails, centre gables on each slope are full-size, and chimneys pierce the east/west gables. The 1.5-story mass is still broad/low against the photo, centre gables read as large dormers, and side/rear arched rows are inferred-regular.

### Regression / detail check
Regression vs stage-3: balcony/palette/gables improved; added complexity is evidenced, windows regular, silhouette pyramid+gables+chimneys present, no signage expected. Merged cap retained.
