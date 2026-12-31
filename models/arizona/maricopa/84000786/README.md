---
nrhp_ref: '84000786'
name: Rancho Joaquina House
state: arizona
county: maricopa
city: Phoenix
address: 4630 E. Cheery Lynn Rd.
gers_id: 1a5b7bbd-dca8-4b83-aa32-865b5f2b090e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.96992957
lat: 33.48525979
eave_height_m: 6.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000786.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000786.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000786
sculpt: sculpt.py
anchor:
  lon: -111.96992957
  lat: 33.48525979
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d1483ab915fe5bc09aca47f718be404062cd12ae11fe5bc023522ee818be4040e54f0aa911fe5bc0a4ae10b11cbe4040a404583f11fe5bc07a2f63af1cbe40407a85aa3d11fe5bc09deba0b71dbe40407a54fcdf11fe5bc0c76a4eb91dbe40409296cadb11fe5bc049e1d5cd20be40406d5bef9213fe5bc0efdd8bd420be40402c9a739513fe5bc09d5b32d81ebe4040deb4746014fe5bc0f0598ddb1ebe40409cf3f86214fe5bc03369f8bb1cbe40405bbcb3d114fe5bc05ce8a5bd1cbe404019fb37d414fe5bc05deedd301bbe40407e4adfb515fe5bc0b1ec38341bbe4040d1483ab915fe5bc09aca47f718be4040
  bbox:
  - -111.9700759
  - 33.4851351
  - -111.9698023
  - 33.4853769
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000786 — Rancho Joaquina House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1924-25 large two-story Spanish Colonial Revival stuccoed adobe tan, gabled red tile roofs, irregular rectangular WNW-ESE massing facade NNE, arched main entry, two-leaf three-light casements batten shutters, five-arch tile shed arcade south glazed, dining wing south, east service/second-story wing, brick chimneys, iron railings. NPS Text Section7 + Photos; guest house/pool/pergola complex not modelled.

## Match decision

Chosen GERS `1a5b7bbd-dca8-4b83-aa32-865b5f2b090e` v1, score 13.7, dist 26.3 m,
area 445.8 m², sources ['OpenStreetMap', 'USGS Lidar']. Nearest 343m2 east rejected as secondary/guest-scale; reassignment to irregular 446m2 west footprint 26.3m whose notched plan fits main+arcade+dining wing, size/shape convergence identity_held. Complex: main house only.
Anchor = footprint ring vertex-mean (-111.96992957, 33.48525979), never the NRHP point [-111.96954197299999, 33.48537457800006].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): footprint is axis-aligned L so rotation would leave it; irregularity as stepped offset facade blocks, batten shutters.

Palette WALL [0.84, 0.76, 0.62, 1] ROOF [0.62, 0.3, 0.2, 1] ACCENT dark glass, TEXTURE stucco.
Heights eave 6.0 m / total 8.2 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 84000786 Rancho Joaquina House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3.5/3/3.5/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: WNW-ESE irregular axis modelled axis-aligned as main+dining+east wings, with guest house/pool/pergola complex omitted and identity by reassignment
footprintProblem: complex

## Critique
Two-story tan stucco, red tile gabled roofs, arched entry, south five-arch arcade panels, dining and east wings, chimneys and regular casement rows capture the Spanish Colonial Revival character. Batten shutters, iron railings and irregular facade stepping are missing, and arcade arches are flat dark panels. Main-house-only complex modelling caps footprint fit.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Casements regular by floor; silhouette tile gables+arcade present, shutters absent; chimneys present, no dormers/signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: reassignment identity and main-house-only modelling of the guest house/pool/pergola complex cap footprint fit
footprintProblem: complex

### Critique
Two-story tan stucco, red tile gabled roofs, arched entry, south five-arch arcade, dining/east wings, chimneys, casement rows and added batten shutters capture the Spanish Colonial Revival character; stepped offset facade blocks are a defensible response to the axis-aligned L footprint. Arcade arches are flat dark panels, iron railings are missing, and roof intersections are messy in the front render.

### Regression / detail check
Regression vs stage-3: shutters/stepping improved, evidenced only; casements regular by floor, tile-gable+arcade silhouette present, chimneys present. Complex/identity cap retained.
