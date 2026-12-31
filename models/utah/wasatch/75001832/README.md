---
nrhp_ref: 75001832
name: Hatch, Abram, House
state: utah
county: wasatch
city: Heber City
address: 81 E. Center St.
gers_id: 69f518bf-7599-4f4c-b722-fd482a25b739
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.41212214166666
lat: 40.50799535833334
eave_height_m: 5.2
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001832.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001832.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001832
anchor:
  lon: -111.41212214166666
  lat: 40.50799535833334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000046e821461da5bc0dfe2e13d074144408086922463da5bc06d6fb72407414440ebafb21163da5bc04644317903414440fe518a0c61da5bc08d38ae90034144408df5680561da5bc0a6aec623024144408e18e2fd5dda5bc0a6dcd84702414440ac8db1135eda5bc03800d182064144407c4e30525eda5bc07ac14c8006414440826a285a5eda5bc091fde208084144405ea516a55fda5bc01a85c9f907414440e74306a85fda5bc06d3b6d8d08414440e00acd1a61da5bc03784cf7b08414440046e821461da5bc0dfe2e13d07414440
  bbox:
  - -111.4123012
  - 40.5078778
  - -111.4119868
  - 40.5080735
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001832 — Hatch, Abram, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

c.1892 Abram Hatch House: 50x64 ft 1.5-story light-red rusticated sandstone, red cedar shingle roof, symmetrical front with spindled entrance porch at center flanked by half-octagonal wings with large windows in each segment, roof tower with spiked roof between wings above porch, truncated hip main roof, segmentally hipped wing roofs with small front gables, dentilled cornice, dressed stone lintels/sills, ornate tower finial, corbelled brick chimneys. Photos p.1 viewed (front from south). Section 7 read.

## Match decision

REASSIGNED: top 37b0bcbe (126.9 m2, 18x8 m, south across Center St) rejected, far too shallow for 50x64 ft house and wrong side of street for south-facing front; e5451823 south commercial row and 6e76f1b6 plain NW rectangle rejected; chosen 69f518bf (441.5 m2 irregular outline NE, 39.1 m, score 0.9) winged-outline/size convergence north of Center St, footprint likely includes bank-era additions. Identity held.
Anchor = footprint ring vertex-mean (-111.41212214166666, 40.50799535833334),
never the NRHP point [-111.41253425699995, 40.50765593400007]. Footprint 441.5 m2,
dist 39.1 m, score 0.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 10.5 m. Eave 5.2 m, tower/spike total 10.5 m from photo proportion 1.5 story + tower.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Inset main block to documented house scale inside 441 m2 trace (bank additions excluded), taller pointed tower spire, segmented half-octagon wing roofs with large segment windows both tiers, open columned porch. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 75001832 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 4/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Half-octagonal wings, porch and tower are present, but 441 m2 trace (vs 50x64 ft house) gives an over-deep main block and squat tower spire.
footprintProblem: too-big

Fix instructions: Inset main block to documented 50x64 ft excluding bank additions, raise/point tower spire, segment wing roofs and large segment windows.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Half-octagon wings, segmented roofs, porch and spiked tower read well, but main block remains over-deep inside 441 m2 trace vs 50x64 ft house.
footprintProblem: unsure-match
Regression check: Windows regular; no floating features; silhouette good, minor wing-roof overlaps.
Justification: Ashlar/red roof palette plausible; reassigned oversize trace identity unproven, footprint fit below bar.
