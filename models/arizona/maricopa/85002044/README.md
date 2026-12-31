---
nrhp_ref: '85002044'
name: Arizona Compress & Warehouse Co. Warehouse
state: arizona
county: maricopa
city: Phoenix
address: 215 S. 13th St.
gers_id: 09313dfb-cc6e-47ea-b32a-3b4420ed676e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.05372233
lat: 33.4458985
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002044
sculpt: sculpt.py
anchor:
  lon: -112.05372233
  lat: 33.4458985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000026fc523f6f035cc0408a3a730fb94040f777b6476f035cc02a1bd65416b94040793c2d3f70035cc02a1bd65416b94040917efb3a70035cc04f594dd713b94040d253e41071035cc04f594dd713b94040ea95b20c71035cc06f0ed76a0fb9404026fc523f6f035cc0408a3a730fb94040
  bbox:
  - -112.053776
  - 33.445783
  - -112.053665
  - 33.445994
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002044 — Arizona Compress & Warehouse Co. Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1922 Arizona Compress warehouse 1 story 50x70ft brick painted, gable/built-up roof stepped parapet, 3-over-1 light double-hung segmental arches, single offset door/two garage doors, concrete foundation. NPS Text not digitized; survey form+photos substitute cited. Front east to 13th.

## Match decision

Chosen GERS `09313dfb-cc6e-47ea-b32a-3b4420ed676e` v1, score 38.5, dist 1.5 m,
area 197.7 m², sources ['OpenStreetMap', 'USGS Lidar']. Score 38.5/1.5m margin 9.3 but footprint 10.3x23.3m/198m2 narrower than documented 50x70ft (15.2x21.3m): modelled within footprint, merged/partial shrink flagged identity_held.
Anchor = footprint ring vertex-mean (-112.05372233, 33.44589850), never the NRHP point [-112.05377168299998, 33.44576920500003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): stepped parapet at both gable ends; widened to footprint limit (identity cap stands).

Palette WALL [0.78, 0.68, 0.58, 1] ROOF [0.72, 0.68, 0.62, 1] ACCENT dark glass, TEXTURE brick.
Heights eave 4.6 m / total 6.4 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 85002044 Arizona Compress & Warehouse Co. Warehouse

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: footprint is narrower than documented 50x70 ft (modelled about 10x23 m) and stepped parapet appears only as boxes on the north end
footprintProblem: too-small

## Critique
One-story warehouse mass, gable/built-up roof, east garage doors and offset door, clerestory row, segmental-arch side windows and band capture the survey-form description. Painted brick palette is tan, roof is pale and plain, and front parapet composition is weak in render. Identity is held for the too-narrow footprint; Text not digitized, survey form substitute.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Arched side windows regular; silhouette gable+stepped parapet present but parapet misplaced/underscaled; no chimney/dormers/signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: footprint is narrower than documented 50x70 ft (modelled about 10x23 m), capping footprint fit
footprintProblem: too-small

### Critique
Stepped parapets now appear at both gable ends and the block is widened to the footprint limit, with east garage doors and offset door, clerestory row, segmental-arch side windows and band capturing the survey-form substitute description. Painted-brick palette is tan, the built-up roof is pale/plain, and width remains well short of documented.

### Regression / detail check
Regression vs stage-3: parapets improved, no unevidenced complexity; arched windows regular, gable+stepped-parapet silhouette present at both ends, no chimney/dormers expected. Too-small/identity cap retained.
