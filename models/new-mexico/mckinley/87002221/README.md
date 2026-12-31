---
nrhp_ref: '87002221'
name: El Morro Theater
state: new-mexico
county: mckinley
city: Gallup
address: 205--209 W. Coal Ave.
gers_id: f8f60847-74a4-4ead-8968-00e64ea3fbc4
overture_version: 2
status: held
held_reason: reassigned by name; NRHP point ~3km wrong
lon: -108.74265738
lat: 35.52690167
eave_height_m: 9.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002221
sculpt: sculpt.py
anchor:
  lon: -108.74265738
  lat: 35.52690167
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000853bbc8c872f5bc034b9bd4978c34140d7ff94858a2f5bc0c31db97f76c34140de978e94882f5bc03fa07df66dc34140a3de9dc6872f5bc0c4a4ae6b6ac34140511ac5cd842f5bc0c9ff89366cc34140df86bdf5862f5bc0e8830ab375c34140853bbc8c872f5bc034b9bd4978c34140
  bbox:
  - -108.7428297
  - 35.5266852
  - -108.7424807
  - 35.5271084
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: reassigned by name; NRHP point ~3km wrong
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002221 — El Morro Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1928 Spanish Colonial Revival theater, two-story row building barrel-vault roof clay-tile parapet cap, symmetrical stucco facade, central ornate columns/architrave, porthole openings, curvilinear gable parapet with shields, nine arched upper windows, two storefronts flanking recessed foyer/ticket booth, marquee. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `f8f60847-74a4-4ead-8968-00e64ea3fbc4` v2, score 32.1, dist 7.9 m,
area 776.3 m², sources OpenStreetMap, Overture name 'Historic El Morro Theatre'.
own record has no candidates (NRHP point ~3km north, wrong); reassigned to 'Historic El Morro Theatre' footprint from 201-203 W Coal candidate list, adjacent address 205-209 W Coal, 776m2.
Anchor = footprint ring vertex-mean (-108.74265738, 35.52690167), never the NRHP point
(-108.74186773599996, 35.554017196000075).
Footprint problem: NRHP point wrong; barrel vault approximated as gable.

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.8×40 m main block on footprint axes
   (u at 20°, front at +v, centre offset -1.2,-3.6), roof gable_v, plus documented wings/towers where present.
2. Openings/features: 9 front bays, 6 side bays, 2 floor(s), arch openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 9.2 m / total 11.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: facade identity restored: nine large arched windows with pilasters/architrave, stepped curvilinear parapet with shields/portholes, barrel-vault stepped strips replacing gable, recessed foyer/ticket booth, marquee fascia/letter bars/tie rods, party sides blank. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
barrel vault smoother (13 strips) in stucco with clay-tile cap band only, marquee strengthened (taller fascia, returns, bulb row), cream stucco via baseColorFactor+light texture. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
