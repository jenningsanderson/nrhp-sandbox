---
nrhp_ref: 93000033
name: Margery Building
state: colorado
county: mesa
city: Grand Junction
address: 519--527 Main St.
gers_id: f3c0be86-bbf3-42bc-9591-c06e09361aae
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.5638271
lat: 39.06706578
eave_height_m: 7.8
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000033
sculpt: sculpt.py
anchor:
  lon: -108.5638271
  lat: 39.06706578
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000FCE7C47913245BC0E103E044998843409A0F632D19245BC0A647533D998843409A0F632D19245BC074DCDF8F91884340856FAB6A13245BC009CAC8B491884340D268177813245BC0A781D54796884340FCE7C47913245BC0E103E04499884340
  bbox:
  - -108.5640367
  - 39.0669422
  - -108.5636851
  - 39.0671774
publishable: false
footprint_problem: oversize
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000033 — Margery Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Margery two-story brick rectangle five storefront bays cast iron recessed entries transoms clerestories, off-center upper entry scrollwork, alternating single/oriel second windows pilasters stone/terrazzo accents, rear addition.

## Match decision

score115 point-in+name+address margin59; 782m2 oversize incl rear addition.
Chosen GERS `f3c0be86-bbf3-42bc-9591-c06e09361aae` v1, score 115.0, dist 0.0 m,
area 782 m², margin 58.9, sources OpenStreetMap, Overture height None, name 'Margery Building', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Margery Building'"].
Anchor = footprint ring vertex-mean (-108.5638271, 39.06706578), never the NRHP point [-108.56403072299997, 39.067165673000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.5×25.9 m block (u at 0.9°, front +v), flat roof, 2 stories.
2. Openings/features: 5 front/back bays, 5 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.8 m / total 8.7 m — two-story commercial form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 93000033 Margery Building (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/2.5 = 2.60
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: five cast-iron storefront bays and alternating oriel upper windows absent in oversize square slab; pilasters/scrollwork missing
footprintProblem: oversize
