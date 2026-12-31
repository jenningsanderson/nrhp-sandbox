---
nrhp_ref: '80001332'
name: First Presbyterian Church
state: idaho
county: nez-perce
city: Lapwai
address: Locust and 1st St., E.
gers_id: b534dc52-da30-475e-b84b-69ff6c5e0613
overture_version: 5
status: finished
held_reason: null
lon: -116.80345285
lat: 46.40348625
eave_height_m: 4.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001332
sculpt: sculpt.py
anchor:
  lon: -116.80345285
  lat: 46.40348625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000088d118526a335dc0728bf9b9a1334740e1eb6b5d6a335dc01b13622ea9334740da7ee8386d335dc04a97fe25a93347408164952d6d335dc0a10f96b1a133474088d118526a335dc0728bf9b9a1334740
  bbox:
  - -116.8035414
  - 46.403372
  - -116.8033643
  - 46.4036005
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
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

# 80001332 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: high (point-in-footprint).

## Evidence (Section 7 read; Photos PDF viewed)

1909 one-and-a-half-story frame church lap siding + board-and-batten wainscot band, shingled roof, faces south, L-plan: nave block right front gable uneven sides, smaller gabled ell left projecting west set back, square outset tower at front intersection open balustraded belfry pyramidal roof containing entrance, rear one-story shed section + chimney, outset entry porch gable roof, overhanging eaves flared tower cornice, round window + triple windows nave front, pointed-arch gable window group side. Photos from south/southwest.

## Match decision

Chosen b534dc52 v5 (score 90, point-in-footprint, 13.6x25.3 m rect incl rear addition); L massing inset within footprint, rear addition demoted. Rejected neighbor blocks.
Anchor = footprint ring vertex-mean (-116.80345285, 46.40348625), never the NRHP point
(-116.80337713799997, 46.403508499000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.6x25.3 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.6 m / total 8.8 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.9, 0.87, 0.8, 1], roof [0.42, 0.38, 0.34, 1], accent [0.6, 0.5, 0.4, 1], texture wood.
Gaps: Ell/nave split from text+photos within rectangular footprint; belfry open modeled with columns+rail. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 80001332

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Tower/belfry pyramid reaches 12.3m (13.0m with finial) vs 8.8m declared total and photo proportion; entry porch roof floats without supports.
footprintProblem: none

Point-in footprint L-plan with nave, smaller west ell, square outset tower with open balustraded belfry, rear shed section, round+triple front windows and white lap siding match text/photos.
