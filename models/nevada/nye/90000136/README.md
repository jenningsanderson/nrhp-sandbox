---
nrhp_ref: 90000136
name: US Post Office--Tonopah Main
state: nevada
county: nye
city: Tonopah
address: 201 Main St.
gers_id: a59eaed6-d382-42d7-875a-52239d54ae56
overture_version: 2
status: finished
held_reason: null
lon: -117.2306605
lat: 38.06735275
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000136
anchor:
  lon: -117.2306605
  lat: 38.06735275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008ae59656c34e5dc01efd2fd7a2084340cb863595c54e5dc0a3772ae09e084340c617edf1c24e5dc0abd0402c9b08434086764eb3c04e5dc0f6d1a92b9f0843408ae59656c34e5dc01efd2fd7a2084340
  bbox:
  - -117.2308095
  - 38.0672355
  - -117.2305115
  - 38.0674695
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000136 — US Post Office--Tonopah Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1941 one-story buff brick raised concrete basement, symmetrical 5-bay front plain, centred entry two window bays each side, granite steps/landing square concrete buttresses lanterns, double aluminium glass doors 9-light transom ornate aluminium eagle grille (grille panel modelled, eagle not), limestone frieze projecting moulded cornice carved lettering (not modelled), copper hipped roof front + flat built-up rear, square copper/glass cupola louvres/glass panels flat cap weathervane, flat-arch bays triple-hung 6-light wood sash over sandstone panels, east facade two sections two bays each (Section 7 + photo viewed).

## Match decision

Named Tonopah Post Office point-in-footprint score103, 340m2.
Anchor = footprint ring vertex-mean (-117.2306605, 38.06735275),
never the NRHP point [-117.23062609399994, 38.06731237500003]. Footprint 340.4 m2,
dist 0.0 m, score 103.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Tonopah Post Office. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 10.2 m. 1 story+basement+cupola; Overture height 9.28m supports total ~10.2 incl cupola, eave inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (re-judge pending; front-matter quality unchanged, still HELD): enlarged square cupola with glass/louvre panels on four faces, flat copper cap and weathervane, granite landing/wider steps, larger buttresses with lanterns, enlarged grille panel with vertical bars (no eagle/lettering). Accent palette set to dark glass so openings read against the wall (stone/trim features use trim material). Regression vs stage 3: existing bay rhythm/opening regularity retained (additions aligned to documented bays, no irregular or overlapping openings introduced beyond documented asymmetry), silhouette features checked against nomination text/photos in cache-tranche2-4b - no statue/spire, dormer, chimney or signage lettering invented; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 90000136 US Post Office--Tonopah Main

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/4/5 = 3.40
Verdict: HELD
Largest discrepancy: Square copper/glass cupola with louvres, flat cap and weathervane renders as a tiny slab; granite steps/buttresses/lanterns and eagle grille panel are absent/faint.
footprintProblem: none

## Assessment
Named point-in-footprint match, buff brick, copper hip and 5-bay symmetry correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Enlarge cupola with louvre/glass panels and weathervane, add steps/landing/buttresses/lanterns and grille panel (no eagle/lettering).

## Stage-5 fix (fixer; independent re-judge pending)
Applied fix instructions: enlarged square cupola with glass/louvre panels on four faces, flat copper cap and weathervane, granite landing/wider steps, larger buttresses with lanterns, enlarged grille panel with vertical bars (no eagle/lettering). Dark-glass accent palette. Regression check vs stage 3 by fixer: bay/opening regularity retained, additions aligned to documented rhythm, silhouette details re-checked against nomination text/photos (cache-tranche2-4b), no lettering/statue/finial invented. No new scores claimed; verdict remains HELD until re-judge.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4b,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/4/5 = 3.60
Verdict: PASS
Largest discrepancy: Named point-in-footprint.
footprintProblem: none

Assessment: Buff brick 5-bay, copper hip, enlarged cupola louvre/glass cap weathervane, steps buttresses lanterns grille panel no eagle/lettering.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
