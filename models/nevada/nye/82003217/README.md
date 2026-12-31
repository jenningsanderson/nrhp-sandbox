---
nrhp_ref: 82003217
name: Boak, Cada C., House
state: nevada
county: nye
city: Tonopah
address: Ellis St.
gers_id: 18ec4e8c-95e5-4c29-863e-df59fb570cf1
overture_version: 1
status: finished
held_reason: null
lon: -117.2306192
lat: 38.063565275
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003217
anchor:
  lon: -117.2306192
  lat: 38.063565275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c7061c53c14e5dc089de985423084340fc164273c24e5dc0dba8a9c0240843406ce3f49ac34e5dc0f40a557b2208434037d3ce7ac24e5dc037001b1021084340c7061c53c14e5dc089de985423084340
  bbox:
  - -117.2306888
  - 38.063509
  - -117.2305496
  - 38.0636216
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003217 — Boak, Cada C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 single-story coursed stone, concrete foundation, roughly square 28x30 ft four-room plan, pyramidal asphalt-shingle roof, symmetrical front with central entry flanked by double-hung windows, side double-hung windows, boxed eaves, moulded cornice, metal gutter, rear kitchen/porch addition, stovepipe at NW roof corner (c.1920 front photo viewed).

## Match decision

Nearest 10.5 m, 76 m2 vs documented 78 m2 - size-exact assumptive. Same NRHP point as 82003228; that record assigned the next footprint to avoid duplicate GERS.
Anchor = footprint ring vertex-mean (-117.2306192, 38.063565275),
never the NRHP point [-117.23080058, 38.06351772000005]. Footprint 76.1 m2,
dist 10.5 m, score 29.5, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.0 m. One story; pyramidal ridge inferred from c.1920 photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): symmetrical front cleared (central door with porch columns/cap/steps, dark flanking double-hung sash), boxed eave with moulded cornice and dark gutter band, pyramid overhang reduced, rear kitchen/porch addition shrunk and fenestrated (window + door, no blank slab), NW stovepipe enlarged. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003217 Boak, Cada C., House

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Symmetrical front with central entry flanked by double-hung windows is obscured by a blank protruding slab/rear addition; pyramidal roof overhang dominates and boxed eave/cornice/gutter are faint.
footprintProblem: assumptive-size-exact

## Assessment
Size-exact footprint (76 vs 78 m2) and stone palette correct; front identity needs the fix.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Clear the front elevation: central door, flanking sash, boxed eave and moulded cornice; shrink/attach rear addition, add NW stovepipe.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Size exact but shared-point split unverified, stovepipe faint.
footprintProblem: unsure-match

Assessment: Symmetrical front central door flanking sash, boxed eave/cornice/gutter, pyramid, rear addition fenestrated.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
