---
nrhp_ref: 86001359
name: Bonner, George, Sr., House
state: utah
county: wasatch
city: Midway
address: 103 E. Main
gers_id: 24c64194-641c-469a-8c8a-c367b7776a79
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.469851675
lat: 40.512506075
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001359
anchor:
  lon: -111.469851675
  lat: 40.512506075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cecbbcb010de5bc0ecede0719b4144400e0e9b6d13de5bc01c727d699b4144405bf0fd6813de5bc0a0d2d22698414440514eb4ab10de5bc0050e0d3098414440cecbbcb010de5bc0ecede0719b414440
  bbox:
  - -111.4699358
  - 40.5124558
  - -111.4697675
  - 40.5125563
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001359 — Bonner, George, Sr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

c.1876 George Bonner Sr. House, John Watkins: 1.5-story brick Gothic Revival cross-wing variant with bedroom/kitchen wings either side of central parlor, rear kitchen ell, white sandstone quoins against deep red brick, scroll-cut bargeboards/finials on principal gables, wall dormers and balconied porches on front of both side wings, ridge cresting, diagonally placed chimney pots, pedimented window heads, bay window on principal wing. Photos p.1 viewed (south facade, three gables). Section 7 read.

## Match decision

Top candidate score 23.0 (<34), margin 12.3, 156 m2, 17.0 m; <=25 m rule size convergence. Identity held (score below bar).
Anchor = footprint ring vertex-mean (-111.469851675, 40.512506075),
never the NRHP point [-111.46993171799994, 40.51230235100007]. Footprint 155.5 m2,
dist 17.0 m, score 23.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.2 m. Eave 4.6/ridge 8.2 m 1.5-story cross-wing Gothic Revival photo proportion.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Rebuilt front as three gables (central + both side wings projecting), wall dormers with balconied porches on both side wings, finials/ridge cresting, bay on east wing clear of central porch, diagonal chimney pots. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 86001359 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Model reuses central cross-wing form; photo's three gables, wall dormers with balconied porches on both side wings, finials and ridge cresting do not read.
footprintProblem: unsure-match

Fix instructions: Build three-gable front with both balconied dormer porches, finials/cresting, bay on principal wing clear of porch, diagonal chimney pots.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Three gables, balconied wall dormers, bay and cresting now read vs photo, but front is crowded and porch hierarchy compressed.
footprintProblem: unsure-match
Regression check: Windows regular; dormer/balcony overlaps; no floating features; silhouette much improved.
Justification: Brick palette correct; score-below-bar trace identity unproven, footprint fit below bar.
