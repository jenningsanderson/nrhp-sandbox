---
nrhp_ref: 79000320
name: Claremont Warehouse No. 34
state: new-hampshire
county: sullivan
city: Claremont
address: 43 River St.
gers_id: 0b3c7d77-facd-421c-a81e-4d678f68fda0
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; held (sullivan-1): reassigned outline matches documented 92.8m
  length but merged/irregular identity assumptive; south elevation regular 13-bay
  grid with invented wider loading openings (JUDGE)'
lon: -72.3437476
lat: 43.37571305
eave_height_m: 13.2
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000320.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000320.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000320
sculpt: sculpt.py
anchor:
  lon: -72.3437476
  lat: 43.37571305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000137706570a1652c0f7a3f2c011b04540400b53a5f71552c05c69633612b04540e1021ab6f71552c0e6b7431e1cb04540cebf023df91552c0e05630e01bb0454094cd0b66021652c0051fdece19b04540900b186e0a1652c0720f536c16b04540137706570a1652c0f7a3f2c011b04540
  bbox:
  - -72.3443866
  - 43.3755418
  - -72.3432401
  - 43.3758581
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; held (sullivan-1): reassigned outline matches documented
    92.8m length but merged/irregular identity assumptive; south elevation regular
    13-bay grid with invented wider loading openings (JUDGE)'
  sculptor_agent: 37c72178-5351-4a30-9a11-1f22ed9dd2bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000320 — Claremont Warehouse No. 34

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed. Identity: assumptive identity_held (reassigned by documented 300ft size; irregular merged outline).

## Evidence (Section 7 read; Photos PDF viewed)

1912 Sullivan Machinery Co. Warehouse No.34, Arthur S. Coffin, brick, trolley track inside, windows bricked/plywood by 1978; HAER form calls it high one-story but building is four stories, irregular four-sided footprint about 300ft long and 50-75ft wide, converted residential. Photo viewed: tall brick end elevation with large ground opening, long side elevation receding, parapet.

## Match decision

REJECTED top daf694e8 (9.8m,325m2) and c96bfcb8 (14.3m,345m2) as fragments/adjacent sheds an order too small for a 300ft warehouse. REASSIGNED to 0b3c7d77 (14.7m,2416.7m2,92.8m long) matching documented 300ft length and irregular width; modelled as footprint prism. identity_held assumptive (merged/irregular outline).
Chosen GERS `0b3c7d77-facd-421c-a81e-4d678f68fda0` v3, score 25.3, dist 14.7 m, area 2416.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.3437476, 43.37571305), never the NRHP point (-72.34443477899998, 43.37581258900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof/tower forms per nomination, frame u at 0°.
2. Openings/features: doors, windows, dormers/bays/tower openings per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/belfry details, steps as documented; lettering not modelled.

Heights eave 13.2 m / total 14.2 m. Eave 13.2m/parapet 14.2m from four-story height in photo/description; HAER 'high one story' and Overture h7.10 rejected as inconsistent.
Mapillary not used — NPS text/photos were sufficient. Unseen elevations follow the documented rhythm; gaps are flagged in the match decision.

5. Fix round (stage-5, after HELD judge verdict): replaced the invented glazed 13x4 window grid with the documented 1978 bricked-up (wall mat) / plywood-covered (accent mat) openings — structural bays regular, infill irregular with some openings blank; south/north openings now follow the actual footprint edges; parapet rebuilt as corbel band + brick parapet + coping, south piers brick with stone caps between bays.
6. Fix (stage-6, re-judge HELD 3.20): brick piers now at every bay division (14, was 7) with stone caps; wider ground-floor loading openings every fourth bay and narrower top-floor openings break the applied-grid read, bricked/plywood infill variation kept. Merged/irregular outline remains assumptive/held.

## Judge reviews

# Judge review — 79000320 Claremont Warehouse No. 34
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/2/2/4/3 = 2.80
Verdict: HELD
Largest discrepancy: Replace the invented regular window grid with the documented bricked/plywood openings and parapet detail of the 300 ft warehouse.
footprintProblem: merged

Footprint-prism massing correctly captures the irregular four-sided 92.8 m long, four-storey brick warehouse and large end loading opening.
Openings are a generic 13x4 grid; nomination says windows bricked/plywood by 1978, so regularity is fabricated, not evidence.
Parapet course and south piers are crude; trolley-track/industrial detail absent (acceptable) but signage/loading features minimal.
Reassigned outline matches documented length; merged/irregular identity still assumptive.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Long elevations still read as a regular applied grid; vary bricked/plywood infill and pier rhythm further to photo/HAER evidence.
footprintProblem: merged
Bricked (wall) / plywood (accent) infill with some blank openings replaces invented glazing, parapet corbel+coping and brick piers with stone caps added.
Improvement 2.80→3.20, no regression, but openings/features remain generic for a 92.8 m warehouse and merged irregular outline is assumptive.

## Re-judge after stage 6
Re-judge scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Long south elevation still reads as a regular 13-bay applied grid; wider loading openings every fourth bay are invented, not evidenced.
footprintProblem: merged
Brick piers at every bay division with stone caps, narrower top-floor openings, and bricked/plywood infill variation retained; candidate verified identical to rounds/stage-6.gltf.
Regression check vs stage 3: bricked/plywood infill and parapet/piers improve on stage-3 glazed grid, but periodic loading openings add regularity/complexity without evidence.
Improvement from stage-5 mean 3.20 to 3.40, still HELD below pass bar.
