---
nrhp_ref: 07000916
name: Love County Jail and Sheriff's Residence
state: oklahoma
county: love
city: Marietta
address: 408 1/2 W. Chickasaw
gers_id: 59716bda-1cd4-415c-9153-c50ac5b72de1
overture_version: 2
status: finished
held_reason: null
lon: -97.12140625833332
lat: 33.936796308333335
eave_height_m: 7.0
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000916
sculpt: sculpt.py
anchor:
  lon: -97.12140625833332
  lat: 33.936796308333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000084c60215c44758c05e94ea4cebf74040422d61c8c54758c00af2b391ebf74040e22428d9c54758c08e041a6ceaf740400c8a308fc64758c052769f88eaf74040e23895b1c64758c060a05a33e8f740406bf12900c64758c030eeab17e8f74040b2e5a617c64758c078ba4e7ee6f7404018101082c44758c0b41ab73de6f7404019f90670c44758c04e7d2079e7f74040a8b68ab4c34758c0f54bc45be7f740403d484f91c34758c01dd9a6c2e9f740400d7cfb29c44758c065cd23dae9f7404084c60215c44758c05e94ea4cebf74040
  bbox:
  - -97.1215023
  - 33.9367139
  - -97.1213115
  - 33.9368765
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 07000916 — Love County Jail and Sheriff's Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1910 two-story cruciform-plan jail/sheriff residence designed to resemble a residence, painted panel-face concrete block, cross-hipped asphalt roof, cast-stone sills/keystone lintels, central projections with recessed corners on all facades, barred 1/1 windows (boarded first floor at nomination), shed-roof metal porches E and W entries, concrete-block chimney E wall. Photos 1-2 viewed (exterior + interior).

## Match decision

Chosen GERS `59716bda-1cd4-415c-9153-c50ac5b72de1` v2, score 12.7, dist 72.0 m,
area 222.5 m², sources OpenStreetMap, Microsoft ML Buildings. Chosen named 'Love County Military Museum' footprint (score 12.7, 72 m from NRHP point, 222.5 m2, cruciform 16.8x18.0 m): nomination states the jail was converted to the Love County Military Museum. Explicitly rejected nearer ML fragments (43.9/98.7/126.1 m2 at 6.9-14.8 m) as pieces of/neighbours to the cruciform block, none matching plan or name. Identity confidence high by name+plan convergence despite point offset.
Anchor = footprint ring vertex-mean (-97.12140625833332, 33.936796308333335), never the NRHP point
(-97.12227584199996, 33.93669554400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.05×17.22 m frame on footprint axes (u at -5.4°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/cupola
   as documented; lettering not modelled.

Heights eave 7.0 m / total 9.3 m from nomination form, story
count and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — love/07000916 (independent judge, ok2-0/1 tranche)

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: barred windows, keystone lintels and recessed-corner detail simplified; shed porches are plain slabs
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Cruciform two-story massing with cross-hipped roof matches named museum/jail footprint and photo; regular tall 1/1 rhythm both floors, E/W entries with shed porches, east chimney and painted concrete-block palette present. Identity by name+plan convergence is convincing despite NRHP point offset. Regression/detail: window regularity good; no spurious dormers/signage, porch columns/bars omitted.
