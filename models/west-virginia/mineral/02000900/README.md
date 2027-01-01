---
nrhp_ref: 02000900
name: Carskadon, Thomas R., House
state: west-virginia
county: mineral
city: Keyser
address: Carskadon Rd.
gers_id: d5fa1f5b-c58b-427a-8f69-a970b9ccc9ff
overture_version: 4
status: finished
held_reason: null
lon: -78.98766610000001
lat: 39.4314958
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000900
anchor:
  lon: -78.98766610000001
  lat: 39.4314958
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006765fb9037bf53c0be17ba6d3ab74340eb7afda435bf53c03c3fd69d38b74340b009c44634bf53c0c34483143cb743402cf4c13236bf53c0461d67e43db743406765fb9037bf53c0be17ba6d3ab74340
  bbox:
  - -78.9877665
  - 39.4314153
  - -78.9875657
  - 39.4315763
publishable: true
footprint_problem: partial
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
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

# 02000900 — Carskadon, Thomas R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Italianate/Second Empire brick house c.1866, 2.5-story five-bay main block plus 1-story northwest ell, painted white brick, hip-on-mansard roof, box cornice with curved brackets, segmental dormers (3 each NE/SW/SE, 1 NW), 6/6 sash, arched centre second-floor window, polygonal 1-story bays, centre entrance with sidelights/transom and pilasters, SW flat-roof porch. Photo: white 5-bay front, dark mansard with 3 dormers, arched centre window.


## Match decision

Dist 0.6 m score 39.4, 161.7 m2 rectangle = main block; ell/bays/porch not separately traced, modelled at edges, flagged fragmented.
Anchor = footprint ring vertex-mean (-78.98766610000001, 39.4314958),
never the NRHP point [-78.98769492399998, 39.43143045200003]. Footprint 161.7 m2,
dist 0.6 m, score 39.4, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.2 m, total 10.4 m from nomination
description + photo proportion; Overture height 5.366873741149902 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix (held, pending re-judge)
Implemented JUDGE.md fixes, largest first: polygonal bays glazed with
two sash each plus side lights and bracketed cornices, and a third bay
added on the rear (NE) elevation per text (two SW + one NE); remaining
dormers added -- 3 SE and 1 NW, NE/SW three each verified, total ten;
SW one-bay flat-roof entrance porch modelled on brick piers with posts
and rails; ell openings and its screened porch added; cornice brackets
extended around all elevations; entrance pilasters, sidelights and
transom added. `rounds/stage-5.gltf` == `candidate.gltf`; `render.png`
regenerated. Held pending re-judge; not re-judged by fixer.

## Judge reviews

# JUDGE — 02000900 Carskadon, Thomas R., House

Independent judge (did not sculpt). Evidence: Section 7/photo (c.1866 Italianate/Second Empire painted-white brick, 2.5-story five-bay main block plus one-story northwest ell, hip-on-mansard roof, bracketed box cornice, segmental dormers 3 NE/SW/SE and 1 NW, 6/6 sash, arched centre upper window, polygonal one-story bays, centre entrance, SW flat-roof porch); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Five-bay block with two-tier mansard/hip roof reads as photo; ell is a blank flat box and SW porch is missing. |
| Openings/bays | 3.5 | Centre door, arched centre upper window and regular sash correct; polygonal bays are blank cylinders without glazing. |
| Features | 3.0 | Front/back dormers (6 of documented 10) and front brackets present; side dormers, bay windows, entrance pilasters/sidelights and porch absent. |
| Materials/color | 4.0 | Painted-white brick and dark mansard match photo well. |
| Footprint fit | 3.0 | 161.7 m2 rectangle is main block only at 0.6 m, score 39.4; ell/bays/porch not separately traced and model extends beyond outline. |

Final scores: 3.5/3.5/3.0/4.0/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Polygonal bays and side dormers: blank cylinders and missing SE/NW dormers flatten the documented elevations.

Specific fix instructions:
- Glaze the polygonal bays, add remaining dormers (3 SE, 1 NW, verify NE/SW), and model SW porch and ell openings.
- Extend brackets around cornice; add entrance pilasters/transom.
- Regression/detail: five-bay rhythm regular, mansard silhouette and dormer form correct where present.

footprintProblem: partial

## Re-judge — stage 5 (independent, did not sculpt/fix)
Polygonal bays are glazed with bracketed cornices, dormers complete the documented ten, SW porch, ell openings/screened porch, all-round cornice brackets and entrance pilasters/sidelights/transom are present; five-bay rhythm and mansard silhouette show no regression. Footprint remains main-block-only, honestly partial at 3.0.
Final scores: 4.0/4.0/3.5/4.0/3.0 = 3.70
Verdict: PASS
Largest discrepancy: Ell, bays and porch extend beyond the main-block-only footprint trace.
footprintProblem: partial
