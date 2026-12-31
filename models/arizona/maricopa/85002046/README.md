---
nrhp_ref: '85002046'
name: Arvizu's El Fresnal Grocery Store
state: arizona
county: maricopa
city: Phoenix
address: 310 E. Buchanon
gers_id: b492aaab-c358-4c1b-94b1-0afe90d7d665
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06934822
lat: 33.44334355
eave_height_m: 4.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002046.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002046.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002046
sculpt: sculpt.py
anchor:
  lon: -112.06934822
  lat: 33.44334355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000090ee8c5b71045cc02e967db2bdb8404092f760086f045cc0b11875adbdb84040af55270c6f045cc08b4a8f4bc1b840404f2d115e71045cc0914f7e41c1b8404090ee8c5b71045cc02e967db2bdb84040
  bbox:
  - -112.0694194
  - 33.4432885
  - -112.0692769
  - 33.4433989
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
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

# 85002046 — Arvizu's El Fresnal Grocery Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c1900 Arvizu El Fresnal Grocery Queen Anne commercial brick 1 story 25x40ft, low-pitch gable built-up roof stepped parapet/box eave west, three west openings infilled brick, pair segmental-arch double doors, decorative brickwork cornice, early east addition 10x50, painted lettering. NPS Text not digitized; survey form+photos substitute cited.

## Match decision

Chosen GERS `b492aaab-c358-4c1b-94b1-0afe90d7d665` v1, score 21.0, dist 19.0 m,
area 159.4 m², sources ['OpenStreetMap', 'USGS Lidar']. REJECT point-in Battery Lofts North 7158m2 oversize wrong complex; reassignment to 159m2 building 19m at same latitude, size fits grocery+addition, but footprint overlaps Battery polygon: identity_held reassignment convergence, survival/overlap flagged.
Anchor = footprint ring vertex-mean (-112.06934822, 33.44334355), never the NRHP point [-112.06907288299999, 33.44333831200004].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): west infilled openings as pale infill panels with arched heads; lettering band non-accent (identity cap stands).

Palette WALL [0.6, 0.36, 0.28, 1] ROOF [0.76, 0.72, 0.66, 1] ACCENT dark glass, TEXTURE brick.
Heights eave 4.4 m / total 5.6 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 85002046 Arvizu's El Fresnal Grocery Store

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3/2.5/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: chosen footprint overlaps the Battery Lofts polygon so survival/identity is unverified, and three infilled west openings are modelled as dark arched windows
footprintProblem: wrong-building

## Critique
Brick one-story grocery with low gable roof, stepped parapet, paired segmental-arch doors, decorative band, abstract painted-lettering sign band and east shed addition attempts the survey form. Infilled openings should read as brick, lettering is a blank dark band, and cornice brickwork is just a trim band. Reassignment size convergence cannot overcome the overlapping-polygon identity flag.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Openings regular; silhouette gable+parapet+addition present, sign lettering absent; no chimney/dormers expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: chosen footprint overlaps the Battery Lofts polygon so survival/identity is unverified, capping footprint fit
footprintProblem: wrong-building

### Critique
Three west infilled openings are now pale infill panels with arched heads rather than dark windows, the painted-lettering band is non-accent with abstract letter ticks, and the brick one-story grocery retains low gable roof, stepped parapet, paired segmental-arch doors, decorative band and east shed addition. East addition proportions and east/clerestory opening rows are inferred, and cornice brickwork is only a trim band.

### Regression / detail check
Regression vs stage-3: infill/lettering improved, no unevidenced complexity; openings regular, stepped-parapet+addition silhouette present, sign lettering abstract. Identity cap retained.
