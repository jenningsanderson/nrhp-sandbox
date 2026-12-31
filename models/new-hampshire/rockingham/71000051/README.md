---
nrhp_ref: 71000051
name: Dudley House
state: new-hampshire
county: rockingham
city: Exeter
address: 14 Front St.
gers_id: b475d204-92ec-4375-a9aa-52466bf6b558
overture_version: 2
status: finished
lon: -70.946578462
lat: 42.980471856
eave_height_m: 9.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000051
sculpt: sculpt.py
anchor:
  lon: -70.946578462
  lat: 42.980471856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009c210b8794bc51c07613211a827d4540425da45096bc51c08778dad0837d45408f3c6b1297bc51c0f390291f827d4540a67b9dd497bc51c0f4684f6e807d45404e39701896bc51c030fd01c57e7d45400140040b96bc51c01eee34e37e7d4540e3b32be395bc51c0f54075bd7e7d454048090b3895bc51c0a741d13c807d4540c689af7694bc51c02ade6d837f7d45404ffa8c5594bc51c0bff968cc7f7d45400e3cad9193bc51c0181758117f7d45407349d57693bc51c0cb79104c7f7d45408bbc51d092bc51c0e90885ad7e7d4540d30f8f6992bc51c0a15687927f7d45405b66c7fc92bc51c04d10751f807d4540737a83d492bc51c083233779807d45409c210b8794bc51c07613211a827d4540
  bbox:
  - -70.946767
  - 42.9804284
  - -70.9464363
  - 42.9805852
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 71000051 — Dudley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1805 Federal clapboard town house, full three stories plus basement/attic, square plan, 2-column portico with fluted pilasters/sidelights/transom, two main brick chimneys, rear L (Civil-War era, kitchen/storage/bedroom) with kitchen chimney and attached former carriage house extending ~65 ft. Photo (1970, looking NE down Front St): Dudley right foreground, 5-bay front, 3 bays on side, dark shutters, low hip roof, two tall chimneys, white fence.

## Match decision

confident: top candidate score 64.8, dist 0.2 m, area 223.8 m2, margin over next (35.9). Footprint main block u -13.5..-2.2, v -7.4..6.2 with SE ell/carriage extension to u 10.7, matching text L+carriage extension.
Chosen GERS `b475d204-92ec-4375-a9aa-52466bf6b558` v2, score 64.8, dist 0.2 m, area 223.8 m².
Anchor = footprint ring vertex-mean (-70.946578462, 42.980471856), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at -33°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, portico/steps, pilasters as documented; lettering not modelled.

Heights eave 9.6 m / total 11.4 m. Eave 9.6m/total 11.4m from three-story form + photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged in match decision.

## Judge reviews

# Judge review — 71000051 Dudley House
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Make the three chimneys brick red-brown and add the rear bay window documented in Section 7
footprintProblem: none
Full 3-story square main block, low hip roof, 2-story rear L and attached carriage house match text, photo and the 226 m2 footprint.
Front is a regular 5-bay, 3-level rhythm; side 3 bays; 2-column portico, steps, cornice and basement band are modeled.
Sidelights/transom and fluted pilasters are simplified, and the rear first-floor bay window is missing.
White clapboard/dark roof are correct, but accent-black chimneys contradict the text's brick chimneys.
Match is confident (dist 0.2 m, L+carriage extension in outline); no identity concern.
