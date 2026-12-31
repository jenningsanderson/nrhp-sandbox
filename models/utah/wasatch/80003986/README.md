---
nrhp_ref: 80003986
name: Wasatch Saloon
state: utah
county: wasatch
city: Heber City
address: Main St.
gers_id: fba8584d-432c-4688-a38b-1e5edf24b35c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.41395178333335
lat: 40.5093016
eave_height_m: 6.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003986.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003986.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003986
anchor:
  lon: -111.41395178333335
  lat: 40.5093016
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000095f0845e7fda5bc09fbb13a232414440719ea00381da5bc0ecb47faf32414440f437a11081da5bc08f006e162f41444065975e5180da5bc07dc38e102f414440c8444ab379da5bc0b21e08da2e41444045ab49a679da5bc07b1343723241444095f0845e7fda5bc09fbb13a232414440
  bbox:
  - -111.4141275
  - 40.5092423
  - -111.4136749
  - 40.5093593
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003986 — Wasatch Saloon

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1901 Wasatch Saloon: one-story boom-town frame commercial, high false front, tall signboard of horizontal novelty siding topped by simple cornice, lower wood storefront resembling cast iron, bracketed dentil cornice with transom row below, three fluted columns breaking front into four bays, heavier fluted pilasters at wood panelled doors, large four-pane windows in outside bays, curved-corner openings, later metal/neon sign (lettering not modelled). Photos p.1 viewed (east front facade). Section 7 read.

## Match decision

Point-in-footprint top candidate score 90.0, 461.8 m2, but Overture name 'Ideal Theatre' and 38 m depth suggest merged/replaced theatre mass; identity held. Adjacent similar long traces south/north rejected as neighbouring Main St buildings.
Anchor = footprint ring vertex-mean (-111.41395178333335, 40.5093016),
never the NRHP point [-111.41384264399994, 40.50927287500008]. Footprint 461.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name 'Ideal Theatre'. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 6.8 m. False-front top 6.2 m, roof total 6.8 m from photo proportion one-story boomtown front.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Split saloon frontage/depth from lower differentiated theatre mass behind (merged trace no longer one shed); deepened false-front signboard/dentil cornice, fluted pilasters/columns, four-pane outside bays with cross mullions. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 80003986 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Four-bay false front is correct in principle but 38 m-deep merged theatre trace dominates as a long shed; signboard, dentil cornice and fluted columns/pilasters are token.
footprintProblem: merged

Fix instructions: Split saloon frontage/depth from theatre mass or rematch, deepen false-front signboard/cornice, fluted columns and four-pane outside bays.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Four-bay false front is token at end of a 39 m long shed-like merged theatre mass, unlike the street frontage in photo.
footprintProblem: unsure-match
Regression check: Near-flat long roof; windows sparse; no floating features; silhouette is a shed, not saloon.
Justification: Clapboard palette plausible; merged/replaced trace identity unproven, footprint fit below bar.
