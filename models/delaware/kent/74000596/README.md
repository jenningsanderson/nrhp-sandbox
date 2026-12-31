---
nrhp_ref: '74000596'
name: Brecknock
state: delaware
county: kent
city: Camden
address: 0.5 mi. N of Camden off U.S. 13
gers_id: b3ff8409-eb9b-40b8-9cd2-2c799454d838
overture_version: 2
status: held
lon: -75.53581568571428
lat: 39.123849099999994
eave_height_m: 6.3
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000596.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000596.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000596
anchor:
  lon: -75.53581568571428
  lat: 39.123849099999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005edbdb2d49e252c060b7befeda8f43407459f1b24be252c07df8437ddc8f4340c7ca79104ce252c01ff64201db8f4340a49872744be252c02ba4fca4da8f43403e1581fb4be252c01ab50c82d88f4340816907124ae252c0f1c5cd5fd78f43405edbdb2d49e252c060b7befeda8f4340
  bbox:
  - -75.5358926
  - 39.1237602
  - -75.5357165
  - 39.1239163
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 9ffab8f3-0e47-4b08-8db4-4a46711429eb
  judge_agent: c5dcf4f0-eed5-4ceb-bfbb-49de42ad488d
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000596 — Brecknock

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (awaiting independent judge).

## Evidence

NPS Text Sec.7 + Photos (east view, interior, northwest view) viewed. Quote: 'built in four sections, two of brick and two of frame'; oldest one-room common-bond brick section shed-roofed; 1740s two-story brick addition at right angles, shed-roofed; mid-18th-c. frame 2.5-story section, roof raised 'creating a gable roof'; 1880s frame section 'completed the front of the house, taking the same roof pitch'; 'four corner fireplaces, built in outside corners'. East photo: long pale weatherboard front, 2.5 stories, shuttered sash, gable roof, brick chimney; NW photo: brick rear section, massive exterior chimney, shed roof slope, small windows, lean-to porch.

Match decision: Top candidate chosen: exact Overture name 'Brecknock', score 53.4, dist 11.6 m, area 159.9 m2, clean L footprint (front block 14.2x5.4 m + rear wing 10.8x7.7 m). Section split within L inferred from text/photos; front frame block modelled pale (trim mat), rear brick sections in wall brick. Identity confident by exact name.

Chosen GERS b3ff8409-eb9b-40b8-9cd2-2c799454d838 v2, score 53.4, dist 11.6 m, area 159.9 m2,
Overture height 6.313281536102295, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Brecknock',
evidence ['dist 11.6m', "name-sim 1.00 'Brecknock'"]. NRHP point [-75.53576821299998, 39.12399779100008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.53581568571428, 39.123849099999994), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/portico as documented; lettering not modelled.

Heights: eave 6.3 m, total 9.2 m. Front eave 6.3 m (Overture height 6.31 m) / ridge 8.4 m, rear brick eave 5.6 m, massive chimney 9.2 m, from Photos proportions.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

## Stage 5 (fix round, HELD 3.20)
Judge's largest discrepancy: rectangular base slab filled the L-plan notch, lean-to overhung, pale frame front lacked photographed shuttered sash rhythm. Base slab split into two L legs (front + rear) leaving the notch open; rear lean-to projection halved (roof to v=-8.32, columns v=-8.22). Dark shutters added to all east-front sash — ground bays -5.6/-3.2/2.8/5.6 and upper bays -5.6…6.0, aligned with existing regular bay rhythm, door unshuttered. Regression check: no bay/window changes, silhouette unchanged apart from open notch; render viewed — L notch clear at base, lean-to tucked to rear wall. candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge — 74000596 Brecknock (separate critical judge, KJ2 retry)
Final scores: 3.5/3.0/3.0/3.0/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Rectangular base slab fills the L-plan notch (and lean-to overhangs), while the pale frame front lacks the photographed shuttered sash rhythm.
footprintProblem: too-big
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: L-plan with pale frame gabled front block, brick shed-roofed rear sections, massive exterior brick chimney, corner chimneys and rear lean-to matches the four-section text and east/NW photos in broad massing. Front bay count/door placement only approximates the photo, shutters and weatherboard character are absent, rear shed roof is oversimplified, and slab/lean-to exceed the footprint. Identity: confident — exact Overture name 'Brecknock', clean L footprint, despite 11.6 m NRHP-point distance; section split within the L remains inferred.

## Re-judge stage 5 (separate judge KR6, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.0/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Materials still read washed-out — the pale frame front has no weatherboard character and the brick rear sections render tan rather than brick, while front bay/door placement only approximates the east photo.
footprintProblem: too-big
Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Justification: Stage 5 fixes the prior largest discrepancy — the base slab is now two L legs with the notch open in render, the rear lean-to projection is halved and tucked to the rear wall, and dark shutters on all east-front sash restore the photographed shuttered rhythm aligned to the existing regular bays, with no bay/window regression versus stage 3. L-plan massing, pale gabled front block, brick shed-roofed rear sections, massive exterior brick chimney, corner chimneys and rear lean-to match the four-section text and east/NW photos in broad form. Held below the bar on materials/color and the approximate front rhythm; slab margins and the lean-to still exceed the footprint slightly. Identity: confident — exact Overture name 'Brecknock', clean L footprint, despite 11.6 m NRHP-point distance; section split within the L remains inferred. Candidate verified identical to rounds/stage-5.gltf and rendered for this re-judge.
