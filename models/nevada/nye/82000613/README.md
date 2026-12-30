---
nrhp_ref: 82000613
name: Brown, Hugh H., House
state: nevada
county: nye
city: Tonopah
address: 129 Ellis St.
gers_id: 30c8d1e1-e8cc-4619-ad5d-643305f75bce
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.231272925
lat: 38.06454765
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000613.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000613.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000613
anchor:
  lon: -117.231272925
  lat: 38.06454765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006e0fe786cb4e5dc0fb100a004408434085628621cd4e5dc04d6551d8450843404feacbd2ce4e5dc0a3b7d3314208434002f79738cd4e5dc050638c59400843406e0fe786cb4e5dc0fb100a0044084340
  bbox:
  - -117.2313735
  - 38.0644638
  - -117.2311723
  - 38.0646315
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000613 — Brown, Hugh H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 one-story poured-in-place adobe, roughly square 40 ft to a side, gently sloping pyramidal roof, enclosed hipped-roof veranda across main facade (orig. central inset porch), simple double-hung/casement windows, asphalt shingles.

## Match decision

REASSIGNED by size: top 344b129a 8.2x10.0 m/82 m2 too small for 40x40 ft (149 m2); chosen 30c8d1e1 10.6x15.3 m/163 m2 incl. veranda, 13.7 m assumptive.
Anchor = footprint ring vertex-mean (-117.231272925, 38.06454765),
never the NRHP point [-117.23152931299995, 38.06451658800006]. Footprint 162.7 m2,
dist 13.7 m, score 26.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 5.6 m. Eave/ridge inferred from one-story pyramidal form in photo; no Overture height used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): main block inset behind a distinct enclosed hipped veranda volume (dark wide casements, central door, own eave band) instead of veranda walls hidden inside the main box; pyramidal roof now over main block only with explicit apex cap and projecting eave fascia; reassigned 10.6x15.3 m trace retained and still flagged (square 40 ft plan + veranda read within it, orientation unverified). Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82000613 Brown, Hugh H., House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Gently sloping pyramidal roof reads flat/gabled and the enclosed hipped veranda across the main facade is not legible; square 40 ft plan is stretched by the 10.6x15.3 m trace.
footprintProblem: reassigned-assumptive

## Assessment
Adobe/stucco palette and simple sash correct; reassignment by size is documented and plausible.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Make pyramid apex/eaves explicit, model enclosed veranda as a distinct hipped volume on the main facade, verify reassigned trace orientation against address.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Pyramidal roof still reads as a large hip and the 14.9x10.3 m reassigned trace stretches the documented 40 ft square plan plus veranda; orientation unverified.
footprintProblem: unsure-match

Assessment: Enclosed hipped veranda is now a distinct volume with wide dark casements and central door in front of the adobe block, with explicit pyramid apex/eave fascia.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
