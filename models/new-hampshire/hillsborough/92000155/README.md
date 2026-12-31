---
nrhp_ref: 92000155
name: Chase, Amos, House and Mill
state: new-hampshire
county: hillsborough
city: Weare
address: NH 114 W side, 1/8 mi. S of jct. with NH 77
gers_id: 82b55c80-e825-43a8-a068-96a328d1cb67
overture_version: 4
status: finished
lon: -71.7499418
lat: 43.1088587
eave_height_m: 6.9
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000155
sculpt: sculpt.py
anchor:
  lon: -71.7499418
  lat: 43.1088587
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003d9aeac9fcef51c0a376bf0af08d45409c887e6dfdef51c0138255f5f28d45401137a79201f051c0de74cb0ef18d4540fa0e7ee200f051c0bc067de9ed8d45403541d47d00f051c0ce716e13ee8d4540fa28232e00f051c0fe2955a2ec8d454019761893feef51c0e6cde15aed8d4540cbd8d0cdfeef51c0f1475167ee8d45407898f6cdfdef51c0560dc2dcee8d4540ba8784effdef51c09db98784ef8d45403d9aeac9fcef51c0a376bf0af08d4540
  bbox:
  - -71.750096
  - 43.108784
  - -71.749804
  - 43.108977
publishable: true
held_reason: null
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 92000155 — Chase, Amos, House and Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

House c.1836 Greek Revival 2.5-story frame, rectangular, gable asphalt roof, 2 interior white brick chimneys, 2 pedimented dormers 6/6 each slope, clapboard, 6/6 sash w/ blinds, corner pilasters, two identical entrances granite steps classical architrave sidelights, gable elevation 5 bays pedimented 2 gable windows, long elevation 2+5 bays, rear 2 one-story ells granite foundations. Mill c.1849 2-story flat-roof frame building behind/west by river is second contributing building on separate footprint ca62fa75, not in matched GERS.

## Match decision

confident footprint (point-in, score 90) but complex/merged blob: matched footprint is Chase House + rear ells; mill is separate candidate ca62fa75 west (28m, 127m2) not modeled, flagged. Chosen GERS `82b55c80-e825-43a8-a068-96a328d1cb67` v4, score 90.0,
dist 0.0 m, area 283.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.749941800, 43.108858700), never the NRHP
point (-71.74989984699994, 43.108889040000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 35°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/dormers, porch/steps, parapets as documented; lettering not modelled.

Heights eave 6.9 m / total 10.3 m. Eave 6.9/total 10.3m: 2.5-story Greek Revival form + photo; Overture height 4.2m rejected as ML blob underestimate.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 92000155 Chase, Amos, House and Mill
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Long elevation door overlaps the five-window rhythm; offset it into a true second entrance bay with sidelights and granite steps.
footprintProblem: complex
2.5-story Greek Revival block, two rear ells, pedimented dormers on both slopes and two white chimneys match Section 7.
Gable elevation five-bay rhythm with two pediment windows is good; long elevation is crowded by the overlapping door.
Corner pilasters, foundation band and steps present; classical architraves/sidelights are simplified.
Footprint is the house-plus-ells blob; the contributing mill on its separate western footprint is unmodelled, hence complex.
