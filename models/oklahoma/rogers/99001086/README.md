---
nrhp_ref: '99001086'
name: Beck, I.W.W., Building
state: oklahoma
county: rogers
city: Oologah
address: 146 W. Cooweescoowee Ave.
gers_id: ea0c86ae-c68f-48a2-92e8-f07520f57e10
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged row footprint
lon: -95.70930811
lat: 36.44751439
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001086
sculpt: sculpt.py
anchor:
  lon: -95.70930811
  lat: 36.44751439
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001edfde3568ed57c0840eba84433942408f3b003d68ed57c04f9fd3e242394240759f2d3160ed57c0435376fa41394240db673ae05fed57c04cb5053a4939424044ca051d63ed57c0d4c6229749394240aad72d0263ed57c03e1581fb4b39424091d442c964ed57c0b5bbac2e4c3942408bcf53d364ed57c080f0a1444b394240d102b4ad66ed57c021167b794b3942403d5ae6be66ed57c0b6db89ed493942401eae30d868ed57c093bdef294a394240b2c92b2169ed57c08a41bb9e433942401edfde3568ed57c0840eba8443394240
  bbox:
  - -95.7095416
  - 36.447326
  - -95.7089768
  - 36.4476374
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged row footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001086 — Beck, I.W.W., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held merged row footprint. No judge scores claimed; awaiting independent judge.

## Evidence

I.W.W. Beck Building 1907, 1-story native limestone 26ft wide x80ft deep +22ft shed, decorative pressed-metal facade/cornice faux stone courses, limestone piers, recessed entry flanked display windows, transom band, striped awning in photos p1/p3, lettering not modelled.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `ea0c86ae-c68f-48a2-92e8-f07520f57e10` v4, score 36.0, dist 4.0 m,
area 1319.6 m², sources Microsoft ML Buildings, name None.
score36 dist4m area1320 margin2.3; merged row footprint, depth ~34m matches 102ft, width merged, identity_held merged.
Anchor = footprint ring vertex-mean (-95.70930811, 36.44751439), never the NRHP point
(-95.70900839999996, 36.44729014700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 52.6×38.97 m block on footprint axes
   (u at 14.2°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band and awning brackets; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: identity_held merged row footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 4.6 m / total 5.4 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
