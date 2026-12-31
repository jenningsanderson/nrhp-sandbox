---
nrhp_ref: '93000619'
name: Post, William, Mansion
state: west-virginia
county: upshur
city: Buckhannon
address: 8 Island Ave.
gers_id: b0ec72c6-4ff5-4794-8db4-94136c55e917
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.22652825
lat: 38.995966125
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000619.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000619.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000619
anchor:
  lon: -80.22652825
  lat: 38.995966125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005a208b7e7e0e54c0f5fef5c07d7f43404134a957800e54c0ae388bcd7d7f4340068f2562800e54c0c26d6de1797f43401f7b07897e0e54c09ef3aed5797f43405a208b7e7e0e54c0f5fef5c07d7f4340
  bbox:
  - -80.2265859
  - 38.9959056
  - -80.2264706
  - 38.9960267
publishable: false
footprint_problem: fragmented
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000619 — Post, William, Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, fix round after stage-4 judge, pending re-judge).

## Evidence

2.5-story brick/stone Neo-Classical mansion: stone-veneered south front, 5 first-floor sash + doors, portico porch with Doric columns, second-floor Palladian window and porch with balusters, truncated hip roof, bracketed cornice, 2 dormers (gabled-hip fan + plain hip), 3-story battlemented stone tower SW, porte-cochere/gymnasium east. Photo1/2: rusticated stone front, 2-story portico right of centre, tower left, sleeping porch right.

## Match decision

Dist 0.8 m score 39.2, 129 m2 rectangle = main block only; tower and porte-cochere are in adjacent footprints (fragmented match, flagged), modelled as attached volumes at footprint edges.
Anchor = footprint ring vertex-mean (-80.22652825, 38.995966125),
never the NRHP point [-80.22659069999997, 38.996016660000066]. Footprint 129.1 m2,
dist 0.8 m, score 39.2, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 11.2 m from nomination
description + photo proportion; Overture height None not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix round (WV4a HELD)

Applied JUDGE.md fix instructions: readable east porte-cochere arches + gymnasium/sleeping-porch deck/rail, both dormers enlarged (fan disc + hip cap), tower openings rebuilt 4/5/6, Palladian flankers, blank side wall populated, chimney reduced. `rounds/stage-5.gltf` = `candidate.gltf`; render `rounds/render-stage-5.png`. Status remains held pending independent re-judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 93000619 Post, William, Mansion

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (2.5-story brick/stone Neo-Classical mansion, stone south front, portico porch with Doric columns, Palladian window and second-floor porch, truncated hip roof, bracketed cornice, two dormers, 3-story battlemented stone tower SW with 4/5/6 tower windows by floor, porte-cochere/gymnasium east), photos sheet (rusticated stone front, 2-story portico, tower left, sleeping porch right), render-93000619.png inspected; geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Hip-roofed block and battlemented tower present; dormers not readable, porte-cochere/sleeping porch absent, chimney oversized. |
| Openings/bays | 2.5 | Front sash/doors crowded behind portico; tower window counts do not match 4/5/6, Palladian window not identifiable, large side wall blank. |
| Features | 3.0 | Battlements, two-level portico/balusters present; Doric columns, bracketed cornice and dormer fan detail token. |
| Materials/color | 3.5 | Grey stone veneer and dark slate-like roof correct; brick rear distinction lost. |
| Footprint fit | 2.5 | 129.1 m2 rectangle is main block only; tower and porte-cochere in adjacent/fragmented footprints, modelled at edges. |

Final scores: 3.0/2.5/3.0/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: East porte-cochere/sleeping-porch volume and both dormers are missing while a whole side elevation is blank, so the mansion reads as a plain stone block with a tower.

Specific fix instructions:
- Add east porte-cochere/gymnasium/sleeping-porch volume and both roof dormers (gabled-hip fan + plain hip).
- Rebuild tower openings to documented counts, make Palladian window legible, populate blank side wall per photos.
- Regression/detail pass: keep sash rhythm regular; battlemented tower silhouette correct, no spire/statue error. No prior judged round.

footprintProblem: fragmented match — 129.1 m2 main block only, tower/porte-cochere in adjacent footprints

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv4 nomination Section 7/photos, rounds/render-stage-5.png. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (hip block, battlemented SW tower, east porte-cochere/gymnasium volume and dormers now present, east volume still weakly readable in render); Openings/bays 3.0 (side wall populated and tower openings rebuilt toward 4/5/6, front sash/Palladian still crowded behind portico and not legible); Features 3.5 (battlements, two-level portico/balusters, fan dormer; Doric/bracket detail token, chimney still tall); Materials/color 3.5 (grey stone/dark roof correct, brick rear distinction lost); Footprint fit 2.5 (129.1 m2 main block only, tower/porte-cochere in adjacent/fragmented footprints). Regression: sash rhythm regular, battlemented tower silhouette correct, no spire/statue error.

Final scores: 3.5/3.0/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: East porte-cochere/sleeping-porch volume and Palladian window remain weakly legible, and footprint is fragmented main-block only.
footprintProblem: fragmented match — 129.1 m2 main block only, tower/porte-cochere in adjacent footprints
