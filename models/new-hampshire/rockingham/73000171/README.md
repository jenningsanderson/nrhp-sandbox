---
nrhp_ref: 73000171
name: Portsmouth Athenaeum
state: new-hampshire
county: rockingham
city: Portsmouth
address: 9 Market Sq.
gers_id: 7af756dd-cb37-4eb1-a1e5-bde20cef5d39
overture_version: 1
status: finished
lon: -70.75780136
lat: 43.077271780000004
eave_height_m: 13.1
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000171.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000171.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000171
sculpt: sculpt.py
anchor:
  lon: -70.75780136
  lat: 43.077271780000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000003b71395e81b051c031282e22e589454024ab6c697fb051c0b14115ede0894540720635327eb051c0c21c9837e28945401e30b4df7fb051c0c06c4c99e5894540a741d13c80b051c0fb0e3455e68945403b71395e81b051c031282e22e5894540
  bbox:
  - -70.757896
  - 43.0771767
  - -70.7577024
  - 43.0773417
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000171 — Portsmouth Athenaeum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Evidence: NPS Text Section 7 + Photos viewed. Narrow tall 3-main-story brick (mezzanine rear stair), cornice 43ft=13.1m above sidewalk, 3-bay facade: arched first-story door/windows web-like tracery, marble plinth + 4 wooden Composite pilasters through upper floors, round/oval paterae, graduated windows (3rd shortest, flanking narrower), delicate cornice, curved parapet/balustrade, pitched slate roof 1826 over original flat roof, observatory balustrade, chimneys front/rear in photo, party walls to lower neighbors.

## Match decision

MATCH assumptive identity_held: REJECTED top fcf46616 Market Square Visitor Kiosk 3.7m2 score45.3 (wrong identity/size); rejected f4a78ace 317m2 and de798f1f 199m2 east neighbors (too wide/deep). Chosen 7af756dd score24.8 dist15.2m area122.1m2, narrow 7.4m end-to-street x17.2m deep matching 3-bay narrow tall form and GNIS/exact location 43.07731,-70.75783 inside it. Chosen GERS `7af756dd-cb37-4eb1-a1e5-bde20cef5d39` v1, score 24.8, dist 15.2 m, area 122.1 m².
Anchor = footprint ring vertex-mean (-70.75780136, 43.077271780000004), never the NRHP point [-70.75752203199994, 43.077175304000036].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination and photo.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, portico/steps/pilasters as documented; lettering not modelled.
5. Fix round addressing judge's largest discrepancy: curved parapet (stepped arc) + balustrade added across front with roof set back behind it so front gable no longer exposed, chimneys brick (were cream), marble plinth, web-tracery mullions, observatory deck with railed perimeter replacing floating roof rails. Awaiting re-judge.

Eave 13.1m = nomination cornice 43ft above sidewalk; total 16.2m pitched slate roof/observatory from photo proportion. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 73000171 Portsmouth Athenaeum
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Hide the front gable behind the curved parapet/balustrade and make chimneys brick, not cream
footprintProblem: unsure-match
Narrow tall 3-story block, 7.4 m street front, cornice at documented 43 ft and pitched slate roof give the right urban massing.
Front gable triangle is exposed; photo/text show curved parapet and balustrade in front of the roof, which is missing.
Three-bay facade, arched first story, graduated upper windows, four pilasters and paterae discs are modeled; web tracery and marble plinth are simplified.
Brick walls are correct but accent-cream chimneys and floating roof rails are wrong; observatory balustrade needs a proper deck.
Assumptive match is supported by narrow form and exact-location point inside the footprint, but remains flagged.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Verify the assumptive narrow-footprint identity; straight balustrade rail floats above the stepped curved parapet at its edges
footprintProblem: unsure-match
Curved stepped parapet plus balustrade now hide the front gable with the roof set back, chimneys are brick, and marble plinth, web-tracery mullions and a railed observatory deck replace the floating rails.
Improvement vs prior mean 3.20; regression check: facade bays/pilasters stay regular, parapet stepping is evidenced form, only the rail/parapet junction is crude.
Narrow 3-bay massing and 43-ft cornice remain right; assumptive match caps footprint fit at 3.
