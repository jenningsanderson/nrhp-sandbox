---
nrhp_ref: 94000534
name: Burgener--Boss Farmstead
state: utah
county: wasatch
city: Midway
address: 102 W. 100 North
gers_id: b0fe5b68-d1dd-468b-868e-c51118e81a06
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.47627812500001
lat: 40.514043799999996
eave_height_m: 4.5
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000534.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000534.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000534
anchor:
  lon: -111.47627812500001
  lat: 40.514043799999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c2b5245179de5bc0c2e2cb9fca414440f239c14879de5bc073ddefabcd414440c6f0225d7dde5bc04f9143c4cd41444061ccf1657dde5bc0ce1abcafca414440c2b5245179de5bc0c2e2cb9fca414440
  bbox:
  - -111.4764037
  - 40.5139961
  - -111.4761526
  - 40.514092
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000534 — Burgener--Boss Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1880 Burgener-Boss house: 1.5-story frame hall-parlor with original rear ell, three-bay symmetrical south facade, Greek Revival gable pedimented returns/raking cornice/pedimented window heads, dormers on south elevation, red clay tile roof (1948), white drop siding, shutters, pot-rock foundation, 912 sq ft first floor; granary, barn, smokehouse, coop, outhouse are separate farmstead buildings, NOT modelled. Photos pp.1-2 viewed (south front, side). Section 7 read.

## Match decision

Top candidate score 21.3 (<34), 218 m2 south of point, 18.7 m, near-tie with 223 m2 north farmstead trace; south trace chosen by south-facing house position, <=25 m rule, footprint likely includes ell/porch/additions. Identity held (farmstead complex, near-tie).
Anchor = footprint ring vertex-mean (-111.47627812500001, 40.514043799999996),
never the NRHP point [-111.47620188799999, 40.51425871300006]. Footprint 217.9 m2,
dist 18.7 m, score 21.3, sources ['Esri Community Maps'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.5 m, total 7.3 m. Eave 4.5/ridge 7.3 m 1.5-story hall-parlor, 8 ft + 7'6" ceilings per Section 7.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Greek Revival pedimented returns and raking cornice on gable ends, pedimented window heads, pot-rock foundation band, rear ell hierarchy sharpened with its own cornice/chimney. Trace identity remains held. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 94000534 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 4/5
- Footprint fit: 2/5

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: White siding, red tile roof, dormers and shutters read, but Greek Revival returns/raking cornice and rear ell are weak and south trace is a near-tie in farmstead complex.
footprintProblem: unsure-match

Fix instructions: Confirm house trace vs north farmstead trace, pedimented returns/raking cornice/window heads, pot-rock foundation, ell hierarchy.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: White siding, red tile roof, dormers/shutters and rear ell read, but Greek Revival returns/raking cornice are weak vs photo.
footprintProblem: unsure-match
Regression check: Windows regular; porch roof overlaps; no floating features; silhouette acceptable.
Justification: White/red-tile palette strong; farmstead near-tie trace identity unproven, footprint fit below bar.
