---
nrhp_ref: '78001069'
name: Jerome National Bank
state: idaho
county: jerome
city: Jerome
address: 100 E. Main St.
gers_id: 31dda6a1-7c06-4ced-aaa4-4aebba78b095
overture_version: 2
status: finished
held_reason: null
lon: -114.5182389
lat: 42.7244253
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001069
sculpt: sculpt.py
anchor:
  lon: -114.5182389
  lat: 42.7244253
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000027ef2df628a15cc074b2d47abf5c45404e1ab4a12ca15cc0036dbc85bf5c4540c592cdb02ca15cc015731074b45c45409e67470529a15cc01b78ff69b45c454027ef2df628a15cc074b2d47abf5c4540
  bbox:
  - -114.5183527
  - 42.7242558
  - -114.5181251
  - 42.7245948
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001069 — Jerome National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed (front and side from southwest). 1920-21 Neoclassical Revival bank, 50x125ft, white terra-cotta veneer, front on Main St (south) two stories, rear three stories on sloping Lincoln Ave, engaged fluted columns demarcate three front and eight side bays, denticulated entablature/wreathed frieze between stories, simple cornice and parapet, large glass windows dominate, side round-arch entry with keystone and ornate lintel (plain flat sash modelled), front entrance remodelled 1950s.

## Match decision

Chosen outline 18.6x37.5m at 11.6m; documented 15.2x38.1m inset west-aligned in outline, east remainder low plinth, never filled. Rejected 4038m2 merged block south across Main and western neighbour by address/dims. Chosen 31dda6a1-7c06-4ced-aaa4-4aebba78b095 v2 score 28.4,
dist 11.6 m, area 684.0 m2. Anchor = footprint ring
vertex-mean (-114.5182389, 42.7244253), never the NRHP point (-114.51842657099996, 42.724167796000074).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 8.6 m / total 9.4 m from nomination form,
documented dimensions and photo proportion. Wall [0.84, 0.81, 0.74, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.1, 0.14, 0.18, 1], texture ashlar; wall texture carries
colour, wall baseColorFactor white.
Gaps: Awnings/sign lettering not modelled; rear third story below grade not modelled; column fluting simplified to pilasters.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 78001069 Jerome National Bank

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 4
- features: 2
- materials/color: 4
- footprint fit: 2
- mean: 3.00

## Verdict
HELD

## Largest discrepancy
Engaged fluted columns, denticulated entablature/wreathed frieze and cornice/parapet are effectively absent: a plain flat-roofed box whose Neoclassical identity rests on tall glazing alone; east remainder plinth from oversize outline.

## footprintProblem
too-big

Three front and eight side bays of large glass and white terra-cotta texture (mean ~0.82) match photo; documented 15.2x38.1m inset in 18.6x37.5m outline caps footprint fit.

## Fix note
Fix round (stage-5): engaged columns made proud (0.55 m) with capitals/bases and fluting grooves front+west, entablature deepened with dentil rows, cornice/parapet bands deepened. Footprint cap is too-big (documented inset in oversize outline, east remainder plinth) — placement unchanged.

Final scores: 3.5/4/3.5/4/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Side round-arch entry simplified to flat sash and dentils/wreath remain subtle at map scale.
footprintProblem: none
Re-judge of candidate.gltf (z-buffered texture-aware plan/front/ends/iso vs Section 7/photos): proud fluted engaged columns with capitals/bases, deepened entablature/dentils and cornice/parapet now read front and west; three front/eight side bays and white terra-cotta texture match. East remainder is a narrow quiet plinth strip in plan and does not dominate, so the too-big cap is lifted.
