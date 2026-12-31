---
nrhp_ref: '16000373'
name: Oakland School
state: oklahoma
county: marshall
city: Oakland
address: NW. corner of Fern & N. 8th Sts.
gers_id: e2371017-0ef9-4498-9f63-27bee9016a17
overture_version: 4
status: finished
held_reason: null
lon: -96.7944886
lat: 34.10241725
eave_height_m: 5.6
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000373
sculpt: sculpt.py
anchor:
  lon: -96.7944886
  lat: 34.10241725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a4cffd8bd63258c047fafe17190d4140154328a5d63258c032772d211f0d414019366f41db3258c0915154ec1e0d4140a8c24428db3258c0a6d425e3180d4140a4cffd8bd63258c047fafe17190d4140
  bbox:
  - -96.7946323
  - 34.102322
  - -96.7943449
  - 34.1025125
publishable: true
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

# 16000373 — Oakland School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; photos PDF placeholder, evidence from Section 7 text (facade dims/heights). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1930 Oakland School: 1-story red blend brick Classical Revival, 5500sqft, precast stone capped pilasters, arched double-door entrances with basket-weave brick infill repeated at parapet/frieze, shallow roof concealed by parapet S/N, ridge 20.5ft + parapet ~2ft, multi-light steel windows with precast sills (now covered). Facade 3 parts: center 37ft, sides 23ft each, entrances at either end of center section flanked by pilasters, inner pilasters rise above tall windows, gabled parapet over center. South (Fern St) primary facade.

## Match decision

Chosen GERS `e2371017-0ef9-4498-9f63-27bee9016a17` v4, score 90.0, dist 0.0 m,
area 528.5 m², sources Microsoft ML Buildings. score 90 point-in-footprint area 528.5m2 vs nomination 511m2; footprint 25.9x20.4m vs facade 83ft=25.3m.
Anchor = footprint ring vertex-mean (-96.79448860, 34.10241725), never the NRHP point
(-96.79447599999997, 34.10242200000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-13,13] v[-10.2,10.2] m, u at 1.5°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

Heights eave 5.6 m / total 6.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — marshall/16000373 (independent judge, ok2-0/1 tranche)

Scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: basket-weave brick frieze/parapet infill simplified to a pale accent band; shallow roof is more visible than 'concealed by parapet' (text-only evidence)
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

One-story red-blend brick school at footprint/nomination scale, three-part south facade, arched double entrances at centre-section ends, tall centre windows, precast-capped pilasters and gabled centre parapet follow Section 7 dimensions. Regression/detail: pilaster/window rhythm regular; no invented chimneys/signage.
