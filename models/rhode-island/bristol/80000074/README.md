---
nrhp_ref: '80000074'
name: Blithewold
state: rhode-island
county: Bristol
city: Bristol
address: Ferry Rd.
gers_id: 43916201-4f81-4980-b12e-dbe4b005e290
overture_version: 3
status: held
lon: -71.26598413
lat: 41.65408477
eave_height_m: 9.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000074
sculpt: sculpt.py
anchor:
  lon: -71.26598413
  lat: 41.65408477
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000a45d3b0705d151c0829a1029bcd34440c878399105d151c0e77926eabbd34440917648d606d151c0de5c5727c2d3444042435abe09d151c091c547d5c0d344404f50d4e308d151c0f99c60a4bcd34440a8c9e77008d151c099c239d9bcd344400e677e3507d151c085c65dceb6d344401a29a5b107d151c091a22996b6d344406265d93807d151c045c99a47b4d34440fd74f2d805d151c050b9d3e7b4d344405d69beef04d151c076734c71b0d34440c279820e04d151c0f97f7ad8b0d34440288a462d03d151c0e7ccd13eb1d344402d72f49d04d151c0a207e34cb8d34440033862d204d151c05a136635b8d34440b0ac342905d151c01e7fb3deb9d34440e694809804d151c00c9ef820bad34440f847293204d151c09b86f24fbad3444004f3469c04d151c03a02b859bcd34440a45d3b0705d151c0829a1029bcd34440
  bbox:
  - -71.2662197
  - 41.6538221
  - -71.2658189
  - 41.6543626
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; reassigned outside top-5 to named Blithewold Manor House footprint;
  estate outbuildings not modelled
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; reassigned outside top-5 to named Blithewold Manor House
    footprint; estate outbuildings not modelled
  sculptor_agent: b3d2a3c5-90a0-4f2b-b2fe-f584a389e6e5
  judge_agent: 4272c76c-41fc-4d5d-9d88-a00f04e8da75
  fix_agent: a5b2ba24-7ff2-4707-806b-d7e78e66fd9e
  rejudge_agent: cc67e2a3-d32f-42c5-82a1-7133341164b4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000074 — Blithewold

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Match decision

REASSIGNED (see sculpt.py): top-5 all score 30 polygon-overlap are estate outbuildings 131-154m SW of NRHP point; chosen named 'Blithewold Manor House' 43916201 v3 in Overture 2026-12-16.0 by name/size/orientation. Identity confident; anchor unverified flag kept because reassigned outside top-5. Estate outbuildings/gardens flagged, not modelled. Anchor = footprint ring vertex-mean (-71.26598413, 41.65408477), never the NRHP point.

## Evidence

Section 7 + Photos p.1 (east facade): 45-room 3-story stucco/stone English-manor mansion 1907, servants wing south half-timbered, steep truncated slate gable, 3 cross-gables, dormers, central porte-cochere, west porches/terrace, tall stone chimneys.

## Model / stages / heights

1 main+servants massing with cross-gables; 2 east/west windows, dormers, porte-cochere, porches; 3 stucco/slate palette, stone base/cornice, half-timber strips, chimneys. Render vs photo: long east facade/cross-gables/chimneys read; cross-gable roofs overlap main roof in iso render, window rhythm sparser than photo. Eave 9.2m / total 13.4m (see sculpt.py height note).
Gaps/inference: unseen elevations follow documented rhythm; fine ornament is
bands/blocks; no Mapillary used (NPS photos sufficient).

## Stage-5 fix round (2026-12-30, after judge HELD 2.50)

Addressed judge fixes 1-5: plan refit to footprint — flanking cross-gables
pulled back to the east face (v-5.4/-4.6), only the central stone projection
extends to v-9.2 within footprint u1.9..9.1 (central gable shifted u8->5.5,
north flanking gable u24->19 for symmetric spacing); west porches/terrace fill
plan westward to v11.3-11.8; servants wing v-5.8..3. West facade fenestrated
(paired windows both stories, third-story rhythm, terrace doors, west dormers).
East densified (triple peak windows + paired sash per cross-gable, paired bays
between, end-wall windows). Solid porch blocks replaced with open two-story
porches under flanking gables, central terrace with porch above, gabled
porte-cochere on four posts. ACCENT recolored stone grey (chimneys, base,
central stone gable); windows dark slate; half-timber verticals/horizontals/
diagonals extended on servants east+west; main roof now truncated (flat top).
Regression check vs stage-3: regular paired/triple rhythm throughout, no
invented silhouette detail. `rounds/stage-5.gltf` = candidate, rebuilt exit 0
and rendered/compared with east+west nomination photos. Awaiting re-judge;
front-matter status/quality unchanged.

## Judge reviews

# Judge review — 80000074 Blithewold

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos (east facade photo 1, west/water facade photo 2 in cache
extracts 80000074-01/03) and `judge-render.png` rendered from
`candidate.gltf` with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3.

Final scores: 3/2/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: West (water) facade is blank and east flanking cross-gables project ~4 m beyond the footprint, so neither principal elevation reads as photographed
footprintProblem: partial

## Per-category justification

- Massing/roof 3/5: Long 3-story main block (u -13..30, eave 9.2 m, ridge
  13.4 m) plus lower south servants wing and three cross-gables with dormers
  and tall chimneys matches Section 7 ("three-story stucco and stone
  structure with an attached stucco and half-timbered servants wing on the
  south... steeply-pitched, truncated gable roof of slate... three
  symmetrically spaced cross-gables and a series of third-story dormers").
  Deductions: the truncated (flat-topped) character of the main slate roof
  is not evident — it renders as a full gable; cross-gable roofs
  (v -9.5..2, ridge 12.6 m) overlap and swallow the east facade in the
  render; west porches are solid trim blocks (0-3.0 m) at u -4/8/20, not
  open 1st+2nd-story porches under the flanking gables at u -8/24 as
  Section 7 describes.
- Openings/bays 2/5: East facade is far too sparse. Photos show grouped
  pairs/triples (triple windows in cross-gable peaks, paired sash below,
  regular dormer rhythm); the model has one 1.5 m window per floor per
  cross-gable and only six single-window positions (u -3,0,3,13,16,19) on
  the main east wall, with large blank gaps. The entire west facade has no
  windows at all, although the west photo shows a fully fenestrated
  elevation with bay/porch windows on both stories. Servants wing has only
  3x2 east windows; north/south end walls are essentially blank. Bay
  rhythm is regular where present (no irregular-window regression), but
  density and grouping are wrong.
- Features 2.5/5: Porte-cochere is a flat slab on two columns (photo/text:
  wooden porte-cochere under the central stone gable — the central gable is
  not distinguished in stone); dormers exist only on the east slope, none
  west; five chimneys are present and tall as photographed but rendered
  near-black (accent) rather than stone; half-timbering is only four
  vertical strips plus one band on the servants east wall, not the
  half-timbered treatment visible in photo 1; west terrace/porch-above and
  flanking two-story porches are solid blocks, not open porches. No
  invented spire/statue/signage; finial-like detail in photo 1 is not
  modelled, which is acceptable at this scale.
- Materials/color 3/5: Light stucco wall texture and dark slate roof are
  correct in principle; stone base/cornice bands present. Deductions:
  chimneys and base band use near-black accent (0.16,0.18,0.20) instead of
  stone grey; central stone gable not differentiated from stucco;
  half-timbered servants wing reads as plain stucco with dark strips.
- Footprint fit 2/5: In the sculpt UV frame (u at 105 deg) the Overture
  footprint spans u -29.3..30.9, v -9.4..12.1, but its east face is at
  v approx -4.3..-5.6 except for the central projection (u approx 1.8..9.1,
  v to -9.4). The model's flanking cross-gable walls at u -8 and u 24 extend
  to v -9, i.e. ~4 m beyond the footprint east face — projections the
  footprint does not support. Conversely the model underfills the west and
  north: footprint reaches v 12.1 at the north block (u 15.7..30.9) and
  v 10.7 at the servants junction, while model walls stop at v 9 (main)
  and v 4 (servants). Overall length and anchor are right; plan shape is
  only partially the footprint's.

## Identity assessment

Reassigned match, but identity is confident, not assumptive-wrong: the
top-5 polygon-overlap candidates are estate outbuildings 131-154 m SW, and
the chosen footprint is named "Blithewold Manor House" in Overture with
manor-scale plan (~60 m) and orientation. Keeping anchor `verified: false`
because of the reassignment is appropriate. Estate outbuildings/gardens
(stable, garage, well-house, summer house, greenhouse) are correctly
flagged and not modelled; this is a manor-only model of an estate listing,
not a wrong-footprint model. The footprint problem is plan-shape fidelity
(partial), not identity.

## Regression/detail check

Window regularity: regular where placed, no overlapping/irregular
complexity added without evidence; the defect is omission/sparseness, not
regression. Silhouette: chimneys and cross-gables present; no spire/finial
confusion; dormers east-only is an omission. Complexity is if anything too
low for a 45-room manor (blank west wall, solid porches).

## Concrete fix instructions (fix round)

1. Refit plan to footprint: pull flanking cross-gable walls back to the
   footprint east face (v approx -5) keeping only the central projection
   to v approx -9.4; widen north block westward toward v 12 and servants
   wing westward toward its footprint edge; keep anchor unchanged.
2. Fenestrate the west facade: paired/triple windows per bay on both
   stories under each gable, terrace doors at centre; add west dormers
   matching the east rhythm.
3. Densify east facade to photo grouping: triple windows in cross-gable
   peaks, paired sash below, fill the blank gaps between u -3..19 at the
   documented rhythm; add end-wall windows.
4. Replace solid west porch blocks with open two-story porches aligned
   under flanking gables (u -8 and 24), central brick terrace with porch
   above; give porte-cochere a proper roof form and posts.
5. Recolor chimneys/base to stone grey, distinguish central stone gable,
   and extend half-timber pattern (verticals + horizontals + diagonals) on
   servants wing elevations.

## Independent re-judge — stage 5 (2026-12-30)

Independent re-judge (did not sculpt or fix stage 5). Rendered
`candidate.gltf` (= `rounds/stage-5.gltf`, md5 identical) to
`rejudge-render.png` with `pipeline/render_gltf_png.py` via
`~/.local/bin/uv`, compared with cached nomination photos
80000074-01 (east) and 80000074-03 (west/water), README stage-5,
`sculpt.py`, and stage-3 render for regression. Pass bar: mean >= 3.5,
no category < 3, footprint >= 3.

Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: West flanking/central cross-gables are not modelled as gables (only porches/terrace against a plain west roof slope), and the north block's upper west wall sits ~3 m inside the footprint's west edge (v 9 vs 12.1)
footprintProblem: partial

- Massing/roof 3.5/5: Long 3-story main block, lower south servants
  wing, three east cross-gables, dormers, tall chimneys and now a
  truncated (flat-topped) slate roof match Section 7/photos. Deductions:
  flanking cross-gables are flush with the east wall so read weaker than
  photographed; on the west the documented flanking gables with porches
  and central gable over terrace have porches but no gable walls/roofs —
  the west roof slope is plain in the sculpt.
- Openings/bays 3.5/5: East densified to triple + paired sash per
  cross-gable with paired bays between and end-wall windows; west facade
  now fully fenestrated (paired both stories, third-story rhythm,
  terrace doors). Deductions: dormers still sparse (3 east, 4 west vs
  the photographed "series"), triple windows sit below a single peak
  window rather than in the peak.
- Features 3.5/5: Open two-story west porches under flanking positions,
  central brick terrace with porch above, gabled porte-cochere on four
  posts, half-timber verticals/horizontals/diagonals on servants wing.
  Deductions: porch roofs are flat slabs, diagonal half-timbering is
  heavier/more regular than photographed, no finials.
- Materials/color 3.5/5: Stucco, dark slate, stone-grey accent for
  chimneys/base/central stone projection now correct in value.
  Deduction: whole central projection is uniform stone-grey, half-timber
  strips read near-black.
- Footprint fit 3/5: Central projection to v -9.2 matches footprint
  (u 1.9..9.1, v to -9.4) and flanking gables no longer project ~4 m
  beyond the east face. Remaining: north-east wall/gable overshoot the
  footprint east edge (v -4.2/-4.6 vs approx -3.3..-4.1) by ~0.5-0.9 m;
  upper west wall at v 9 vs footprint v 11.6-12.1 across the north block
  (only porch/terrace decks reach v 11.3-11.8); servants-junction west
  bulge (footprint to v 10.7 at u approx -13.8) unmodelled;
  porte-cochere extends beyond footprint (acceptable as porch, noted).
- Prior discrepancy fixed? Yes — west facade is fenestrated with open
  porches and flanking cross-gables were pulled back to the east face;
  the stage-3 largest discrepancy no longer holds. Remaining held reason
  is footprint partiality + absent west gables, a smaller defect.
- Regressions vs stage 3: None. Window rhythm stays regular paired/triple
  with no irregular/overlapping complexity; added complexity (porches,
  half-timber diagonals, dormers) is evidence-based. Chimneys now stone
  grey, not near-black. No spire/statue/signage confusion.
