---
nrhp_ref: 80000317
name: Woodman Institute
state: new-hampshire
county: strafford
city: Dover
address: 182 Central Ave.
gers_id: d6ab2f5d-d4d0-4000-9898-e7a7fd9c3974
overture_version: 2
status: held
lon: -70.8738172
lat: 43.1888826
eave_height_m: 9.4
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000317
sculpt: sculpt.py
anchor:
  lon: -70.8738172
  lat: 43.1888826
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000da53724eecb751c066a19dd32c984540588ffb56ebb751c096253acb2c984540c9d4134cebb751c035b56cad2f98454086c20c32eeb751c07ca9e9c42f9845405c5a6842eeb751c0d215116a2b9845402231e653ecb751c0c6dd205a2b984540da53724eecb751c066a19dd32c984540
  bbox:
  - -70.8739172
  - 43.188823
  - -70.8737364
  - 43.1889578
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (strafford-1 reassigned): only Woodman House
  modelled from complex; Woodman-vs-Hale identity assumptive, Hale/Damme/Keefe unaccounted
  (JUDGE largest discrepancy)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (strafford-1 reassigned): only Woodman
    House modelled from complex; Woodman-vs-Hale identity assumptive, Hale/Damme/Keefe
    unaccounted (JUDGE largest discrepancy)'
  sculptor_agent: 0b6cf77a-5eef-429e-bbf1-8d9450ebb49a
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000317 — Woodman Institute

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Complex of 3: modelled building is Woodman House (1818, Federal, 3-story brick, hip roof, rectangular lintels/sills, louvered shutters, 6/6 sash 1st/2nd smaller 3rd, five-bay east front central portico Doric columns + turned-spindle balustrade, semi-elliptical fanlight, south one-story Doric porch). Hale House (1813, similar, north), Damme Garrison (c.1675 log, behind under lattice shelter) and later Keefe House are NOT modelled. Photo viewed: 3-story brick Federal house, hip roof, shutters, tall chimneys, side ell.

## Match decision

Top candidate d6ab2f5d dist 12.1 m area 185.7 m2 east of Central Ave in institute cluster, L-plan with south ell matching Woodman House south porch; assumptive identity_held (complex: Hale House is northern neighbour 93a099b7, named 'Woodman Institute Museum' footprint 2195ce13 94.5 m north rejected as Keefe/north building, 46f58848 west across Central Ave rejected).
Anchor = footprint ring vertex-mean (-70.8738172, 43.1888826), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 88.8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps/dormers as documented; lettering not modelled.

5. Fix round (judge HELD 3.40, complex/identity assumptive): identity vs Hale/Keefe cannot be settled in geometry and other complex buildings not invented as context; added louvered shutters (front all storeys + sides), semi-elliptical fanlight, 4-column Doric portico, south porch columns/windows. Only Woodman House modelled, as before.

Heights eave 9.4 m / total 12.4 m (roof 11.1, chimneys 12.4).

## Judge reviews

# Judge review — 80000317 Woodman Institute
Judge agent: separate judge
Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Only Woodman House is modelled from a 3-building complex and identity among similar houses is assumptive; verify which footprint is Woodman vs Hale.
footprintProblem: complex
Three-storey brick Federal house, hip roof, five-bay front, portico/balustrade and end chimneys match photo.
Smaller third-storey windows and regular side bays are correct; south ell/porch mass is present.
Louvered shutters prominent in photo are missing.
Hale House, Damme Garrison and Keefe House are omitted and match decision flags neighbour ambiguity, so footprint/complex fit fails.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Only Woodman House is modelled from the complex and Woodman-vs-Hale identity remains assumptive; verify the footprint and account for Hale/Damme/Keefe before passing.
footprintProblem: complex
Louvered shutters, semi-elliptical fanlight, four-column portico and south porch detail improve the documented Woodman House; front/south shutters flank regular bays.
North-side shutter pairs are centred at v=-3.35/0.19/3.73 while north windows sit at v=2.55/-0.99/-4.53, a misaligned-detail regression.
Improvement vs prior 3.40 in features, offset by shutter misalignment and unchanged footprint/complex failure (mean unchanged).
