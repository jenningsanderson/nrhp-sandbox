---
nrhp_ref: 82003247
name: State Bank and Trust Company
state: nevada
county: nye
city: Tonopah
address: 102 Brougher
gers_id: e2795199-5710-4c60-b88c-3e1123d2c6bf
overture_version: 2
status: finished
held_reason: null
lon: -117.23126216
lat: 38.06787852
eave_height_m: 17.5
total_height_m: 19.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003247.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003247.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003247
anchor:
  lon: -117.23126216
  lat: 38.06787852
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000758d3b4aca4e5dc06ed27eb5b4084340c5bb6df0cf4e5dc099b9c0e5b1084340f51494fdce4e5dc03c951d2cad084340ea3b646fce4e5dc0a7316b73ad084340a5e66157c94e5dc0a66db2fcaf084340758d3b4aca4e5dc06ed27eb5b4084340
  bbox:
  - -117.2314416
  - 38.0677848
  - -117.2310389
  - 38.0680148
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003247 — State Bank and Trust Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 five-story brick/granite 50x100ft Neoclassical Revival, white granite pilaster strips 3 bays Main St front / 5 bays Brougher west, pilasters to 5th-story moulded capitals, metal dentil/modillion cornice stepped central parapet pediment, egg-and-dart 1st-story cornice band, Main central paired windows iron balconies flanked 3-part windows, Brougher symmetric single/paired, flat-arch 1-over-1 stone sills/brick lintel bands, recessed NW/SW entries (survey common name Belvada Apartments + photo looking south viewed).

## Match decision

Named Belvada Hotel footprint 14.8m 532m2 vs documented 465m2; survey common name Belvada Apartments confirms identity.
Anchor = footprint ring vertex-mean (-117.23126216, 38.06787852),
never the NRHP point [-117.23092644099995, 38.06803056600006]. Footprint 532.0 m2,
dist 14.8 m, score 25.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Belvada Hotel. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 17.5 m, total 19.2 m. 5 stories; heights inferred (Overture height 6.45m contradicts 5 stories, rejected).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): granite pilaster strips with capitals/bases on Main front and Brougher side, projecting dentil/modillion cornice, enlarged stepped pediment, egg-and-dart dentil row on the 1st-story band, balcony slabs with iron rails on three floors, recessed-entry lintels/steps, dark glass. Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82003247 State Bank and Trust Company

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3/2/4/4 = 3.40
Verdict: HELD
Largest discrepancy: White granite pilaster strips, dentil/modillion cornice with stepped pediment and Main St iron balconies are faint/absent; windows pale.
footprintProblem: assumptive-named

## Assessment
Five-story brick/granite massing, 3/5-bay rhythm and Belvada identity correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Contrast pilasters to 5th-story capitals, add cornice/pediment, egg-and-dart band and balconies, recessed entries.

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: granite pilaster strips with capitals/bases on Main front and Brougher side, projecting dentil/modillion cornice, enlarged stepped pediment, egg-and-dart dentil row on the 1st-story band, balcony slabs with iron rails on three floors, recessed-entry lintels/steps, dark glass. Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Named Belvada footprint.
footprintProblem: none

Assessment: 5-story brick 3/5 bays granite pilasters capitals, dentil cornice stepped pediment, balconies egg-dart band.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
