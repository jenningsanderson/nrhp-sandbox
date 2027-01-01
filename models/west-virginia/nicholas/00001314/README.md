---
nrhp_ref: '00001314'
name: Nicholas County Bank
state: west-virginia
county: nicholas
city: Summerville
address: 800 Main St.
gers_id: 4f512671-5486-4ebc-8e0f-e18083c3f9af
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.850656275
lat: 38.280966649999996
eave_height_m: 8.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001314
anchor:
  lon: -80.850656275
  lat: 38.280966649999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000031ccae20723654c0242fc61bf4234340a9d7d248703654c0dc3a4904f42343407925242d703654c021d56652f9234340cc796b05723654c069c9e369f923434031ccae20723654c0242fc61bf4234340
  bbox:
  - -80.8507158
  - 38.2808843
  - -80.8505967
  - 38.281049
publishable: false
footprint_problem: partial
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001314 — Nicholas County Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Neoclassical Revival bank 1923, two-story native sandstone, rectangular 40x60 ft, flat roof, three bays front five side, one-story flat entrance portico with Doric columns, cast-stone balustrades on portico and roof, metal frieze/cornice with bank lettering (not modelled), leaded-glass doors/transom in stone surround with pediment, paired 3/1 and 4/1 second-floor windows, cast-stone lintels/sills. Photos: stone front, tall portico columns, entablature, large first-floor windows.


## Match decision

Point-in-footprint score 90, 176.2 m2 17.9x9.8 m vs nomination 18.3x12.2 m; accepted, width shortfall flagged.
Anchor = footprint ring vertex-mean (-80.850656275, 38.280966649999996),
never the NRHP point [-80.85063842899996, 38.28091564600004]. Footprint 176.2 m2,
dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.2 m, total 9.2 m from nomination
description + photo proportion; Overture height 6.277881145477295 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix (held, pending re-judge)
Implemented JUDGE.md fixes, largest first: dark hip cap replaced by
flat roof deck behind a parapet/cornice with cast-stone balustrade
around the full roof perimeter; lettered frieze band added (dark metal
band with raised letter blocks front and sides); plan widened to
documented 40x60 ft (12.2 x 18.3 m) -- footprint trace is narrower
(partial, fit may stay <3 honestly); pedimented stone door surround
with pilasters and leaded transom added. Bay rhythm unchanged.
`rounds/stage-5.gltf` == `candidate.gltf`; `render.png` regenerated.
Held pending re-judge; not re-judged by fixer.

## Judge reviews

# JUDGE — 00001314 Nicholas County Bank

Independent judge (did not sculpt). Evidence: Section 7/photos (1923 two-story native sandstone bank, 40x60 ft, flat roof, three bays front/five side, one-story flat Doric portico, cast-stone balustrades on portico and roof, metal frieze/cornice with NICHOLAS COUNTY BANK lettering, paired upper sash); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two-story stone block and entrance portico correct, but flat roof is capped by a prominent dark shallow hip slab instead of a parapet/balustrade edge. |
| Openings/bays | 4.0 | Three-bay front, five first-floor side bays and paired upper windows read correctly; leaded transom/pedimented door surround token. |
| Features | 3.0 | Portico columns/entablature and portico rail present; roof balustrade absent and documented frieze lettering/signage not modelled. |
| Materials/color | 3.5 | Sandstone ashlar palette correct; roof slab too dark/heavy, cast-stone trim low contrast. |
| Footprint fit | 3.0 | Point-in-footprint score 90, but 17.9x9.8 m trace vs documented 18.3x12.2 m: width about 20% short. |

Final scores: 3.5/4.0/3.0/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Roofline: dark hip slab and missing roof balustrade/lettered frieze lose the flat-roof bank silhouette in the photos.

Specific fix instructions:
- Replace hip cap with flat roof behind parapet, add roof balustrade and frieze band (lettering if feasible).
- Widen plan toward documented 12.2 m or record why footprint width governs; add door pediment/transom detail.
- Regression/detail: bay rhythm regular and paired sash correct; signage absence is the detail defect, no invented ornament.

footprintProblem: partial

## Re-judge — stage 5 (independent, did not sculpt/fix)
Dark hip cap is gone: flat deck behind parapet with perimeter balustrade, frieze band and pedimented door surround are present and bay rhythm is unchanged. But the balustrade reads as a thin railing, letter blocks are illegible, side windows are narrow against the large storefront glazing in photos, and widening to documented 40x60 ft departs from the narrower trace, so footprint stays below 3.
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Documented-width plan exceeds the partial footprint trace, which remains about 20% too narrow.
footprintProblem: partial
