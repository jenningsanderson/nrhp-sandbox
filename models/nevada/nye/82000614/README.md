---
nrhp_ref: 82000614
name: Campbell and Kelly Building
state: nevada
county: nye
city: Tonopah
address: Corona and Main Sts.
gers_id: 8492e10b-cbfa-493f-b9dd-f97d041397ab
overture_version: 1
status: finished
held_reason: null
lon: -117.23159126
lat: 38.070198
eave_height_m: 5.2
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000614.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000614.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000614
anchor:
  lon: -117.23159126
  lat: 38.070198
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000035232823d34e5dc0506d7022fa0843404e9f7829d04e5dc0af9d83c2fb08434024343800d14e5dc0ad776e90ff08434082751c3fd44e5dc0ba5972cbfd0843407640c868d34e5dc027c0b0fcf908434035232823d34e5dc0506d7022fa084340
  bbox:
  - -117.2317045
  - 38.070129
  - -117.2314552
  - 38.0702992
publishable: true
footprint_problem: reassigned-named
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
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000614 — Campbell and Kelly Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

ca.1912 single-story tall commercial, 42 ft facade x 58 ft deep, metal siding pressed rusticated stone on north/west front, corrugated elsewhere, flat roof sloping to rear, simple metal cornice with end consoles, three similar storefront bays with wood framing, doors, display windows, panels, transoms.

## Match decision

REASSIGNED by name+size: nearest 3a470f1d (59 m2) far too small; chosen named Campbell & Kelly, Inc. 8492e10b, sides ~17x13.6 m vs documented 17.7x12.8 m, 77.8 m from NRHP point (point error flagged).
Anchor = footprint ring vertex-mean (-117.23159126, 38.070198),
never the NRHP point [-117.23092216199996, 38.07082684100004]. Footprint 250.9 m2,
dist 77.8 m, score 18.9, sources ['OpenStreetMap'],
name Campbell & Kelly, Inc.. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (metal), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 5.7 m. Tall single story; eave inferred from storefront+transom+cornice proportions.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 82000614 Campbell and Kelly Building

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Three storefront bays read as tall narrow slits rather than wood-framed display windows with doors/panels/transoms; cornice end consoles are token.
footprintProblem: reassigned-named

## Assessment
Named footprint sides match documented 42x58 ft; metal/pressed-stone palette correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Widen display glazing, add panel/transom divisions and door leaves per bay, enlarge metal cornice consoles.
