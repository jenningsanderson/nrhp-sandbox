---
nrhp_ref: '73000521'
name: Glebe House
state: delaware
county: new_castle
city: New Castle
address: DE 9
gers_id: ae125512-f8c3-418c-879d-bf67dbc064c6
overture_version: 1
status: held
lon: -75.5586745
lat: 39.66882239090909
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000521
anchor:
  lon: -75.5586745
  lat: 39.66882239090909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a8740bb8c2e352c075d1ebaa9bd54340a8d02f00c3e352c0caada47098d54340976b7649c1e352c06b1b351598d543405620c4dfc0e352c08c834bc79cd54340c2943776bfe352c0cee8a27c9cd5434080a5a954bfe352c06eac1ff69dd543405c0eaac3c0e352c056c675429ed543401a6437d8c0e352c08c3b94579dd5434085b8cdafc1e352c05ce509849dd54340b58185ddc1e352c010689f7d9bd54340a8740bb8c2e352c075d1ebaa9bd54340
  bbox:
  - -75.5587769
  - 39.6687037
  - -75.5585529
  - 39.6688922
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000521 — Glebe House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos p.1 viewed (front from southeast). Quoted: 'three sections, all brick: a three bay, two-and-a-half-story ... south portion with an east-west ridge line; a lower middle section of three bays with a shed roof; and a north section comprising the original kitchen'; 'one dormer over the center bay'; 'entrance, situated at the east bay, is surmounted by a circular fanlight'; 'east facade is completely stuccoed'; 'two chimneys to the west'. Photo: Flemish-bond brick south front, pale shutters, arched dormer, stucco east gable.

Identity confidence: confident — exact/near-exact Overture name "Glebe House", top candidate score 37.3, dist 27.7 m, area 170.4 m2, evidence ["name-sim 1.00 'Glebe House'"], sources ['OpenStreetMap']. Match decision: accept top candidate (score >= 34); no reassignment. NRHP point [-75.55909685199998, 39.66871929100006] (never the anchor). Anchor = footprint ring vertex-mean (-75.5586745, 39.66882239090909), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

South 3-bay 2.5-storey brick block (E-W ridge, centre dormer, east-bay fanlight door), lower shed-roof middle section, offset north kitchen section filling L footprint.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, chimneys/dormers/porches as documented.

Heights: eave 6.2 m, total 9.2 m. South eave 6.2/ridge 9.0 m, chimneys 9.4, from 2.5-storey photo; no Overture height.
Uncertainties: unseen elevations follow documented bay rhythm; footprint_problem=merged — merged/oversize footprint portions are modelled as lower inferred wings/extensions and flagged, not asserted as nomination fabric. Status held pending independent judge.

## Stage 5 (fix tranche NF3)
Judge largest discrepancy: offset north kitchen section oversized and centre dormer tiny/buried versus the prominent arched dormer in the photo. Fix: north kitchen shrunk (u-1..6.8, eave 5.0->4.2 m, ridge 7.1->5.8 m, chimney reseated) and middle shed section lowered (walls 4.4 m, shed roof 5.4->4.6 m) for a cleaner junction under the south eave; centre dormer enlarged (w1.25->1.8 m, base at eave 6.2 m, pediment near ridge) with a tall arched window overlay matching the photo; documented completely stuccoed east facade differentiated in pale trim material (east gable wall + triangle + middle-section east wall) against the brick south front. Regular 3 bays, east-bay fanlight door, shutters and west chimneys unchanged. Rendered and viewed vs photo: kitchen subordinate, stucco east gable reads pale (dormer is on the far south slope in the isometric render; geometry verified in script/triangle count). candidate.gltf copied byte-identical to rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge review — 73000521 (tranche NJ6, separate critical judge)

Final scores: 3.0/3.5/3.0/3.0/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Offset north kitchen section is oversized and centre dormer reads tiny/buried versus the prominent arched dormer in the photo.
footprintProblem: merged

Identity confidence: Confident-ish: exact Overture name 'Glebe House' but NRHP point 27.7 m away, score 37.3.

Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Massing: three sections (south 2.5-storey E-W ridge, lower shed middle, north kitchen) present, but north block scale/offset and shed-roof junction are clumsy. Openings: regular 3 bays, east-bay arched fanlight door, shutters; dormer under-scaled. Features: steps and two west chimneys present; arched dormer form weak. Materials: brick correct for south front, but completely stuccoed east facade not differentiated. Footprint: merged L footprint with inferred north volume.
Evidence: README.md + sculpt.py read; cached nomination Text/Photos in cache-NC7 viewed; candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ6/73000521.png and viewed. Pass bar mean >=3.5, no category <3, footprint >=3.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.5/3.0/3.0 = 3.2
Verdict: HELD
Largest discrepancy: Enlarged centre dormer sits on the far south slope and barely reads in render, while the stucco east facade's regular 2x2 windows do not match the photo's sparse offset fenestration and brick/stucco contrast washes out.
footprintProblem: merged
Justification: Stage-5 fix partly addressed the largest discrepancy: north kitchen shrunk/lowered and middle shed section lowered so the south 3-bay 2.5-storey block dominates, centre dormer enlarged with arched overlay in script, documented completely stuccoed east facade differentiated pale. Regular south bays, east-bay fanlight door, shutters and two west chimneys preserved, no regression vs stage 3. But dormer prominence is not verified in the rendered view, east fenestration regularity contradicts the photo/text line of windows, and materials contrast is weak in render; footprint remains a merged L with inferred offset kitchen. Identity confident-ish: exact Overture name 'Glebe House' but NRHP point 27.7 m away, score 37.3. candidate.gltf byte-identical to rounds/stage-5.gltf (cmp verified); rendered to judge-scratch-NR3/73000521.png and viewed vs cache-NC7 nomination photo.
