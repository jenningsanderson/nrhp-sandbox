---
nrhp_ref: '71000235'
name: Prince George's Chapel
state: delaware
county: sussex
city: Dagsboro
address: E of Dagsboro on DE 26
gers_id: c31b5b1b-a554-4709-a3b1-fa59bb1992e9
overture_version: 2
status: finished
lon: -75.23887715384616
lat: 38.54855843846154
eave_height_m: 3.8
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000235
anchor:
  lon: -75.23887715384616
  lat: 38.54855843846154
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000dbe5b6d848cf52c0e926d64e39464340ecd742354acf52c0c5ac174339464340633953324acf52c09c19fd68384643404417d4b74ccf52c0efe94548384643407fbc57ad4ccf52c05c64f15135464340aae8b4134acf52c08b16a06d35464340aae8b4134acf52c0eb387ea83446434099df1fa548cf52c003a95ec8344643401c7920b248cf52c014faaaa63546434099b10d8148cf52c014faaaa635464340d584a39a48cf52c0608b8285384643405e68aed348cf52c0b389dd8838464340dbe5b6d848cf52c0e926d64e39464340
  bbox:
  - -75.2390575
  - 38.548482
  - -75.2388003
  - 38.5486239
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: e6d4e09b-d691-4fb9-a3cb-a22199eabd10
  judge_agent: 09cff834-b4b0-4ccc-840c-606ffefd7b62
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000235 — Prince George's Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, held for judging.

## Evidence

NPS Text description + Photos pp.1 (1959 SW facade),3 (interior) viewed; post-nomination transept rebuild/clapboard from Town of Dagsboro + SAH Archipedia secondary sources (URLs in README). No Mapillary used.

Secondary sources for post-nomination rebuild: https://dagsboro.delaware.gov/files/2018/05/05102018160831.pdf ; https://sah-archipedia.org/buildings/DE-01-ES41

Evidence: NPS Text (1970 form) description + Photos PDF pp.1,3 viewed (1959 facade from southwest, interior). Erected 1757, small shingled house-like chapel, shingles added 1929 as protection, original section intact, transept and chancel added c.1763 creating cruciform church but disappeared by nomination, vaulted heart-pine ceiling/gallery/box pews inside, pointed windows with colored panes in chancel (19th-c.), isolated rural setting back from DE 26, small graveyard. Photo 1: steep gable roof, west gable facade with door and window above, south side two tall white-trimmed windows flanking a door. POST-NOMINATION: transept/chancel rebuilt 1969-74 and cedar shingles replaced with beaded clapboard cypress (Town of Dagsboro history; SAH Archipedia notes weatherboards today) — current cruciform footprint therefore modelled, weathered clapboard palette, labelled inference.
MATCH: chosen top candidate by exact name 'Prince George's Chapel' (name-sim 1.00), dist 7.0 m, religious subtype; NRHP locator point sits SW of footprint and is not used. Footprint 259.2 m2 cruciform: nave block west, wider transept block east; chancel merged into transept block in outline. Anchor unverified.

## Match decision

Chosen GERS c31b5b1b-a554-4709-a3b1-fa59bb1992e9 (version 2), score 58.0, dist 7.0 m,
area 259.2 m2, Overture height 5.1441650390625, name Prince George's Chapel,
evidence ['dist 7.0m', "name-sim 1.00 'Prince George's Chapel'"], sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity confidence: confident identity (exact Overture name, 7.0 m, religious subtype); provisional on transept detail/colour (post-nomination rebuild, no current photo viewed).
Rejected candidates: [('4b170e3b', 0.0, 283.0, 121.6, None), ('b788df1b', 0.0, 296.9, 307.9, None), ('2377b17c', 0.0, 250.8, 210.9, None), ('5b5062e7', 0.0, 229.7, 26.6, None)]
Anchor = footprint ring vertex-mean (-75.23887715384616, 38.54855843846154), never the NRHP point [-75.23912763299995, 38.54847538000007].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / description and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands, pilasters/sign/steps as documented; lettering not modelled.

Form: Cruciform chapel: steep-gabled nave (west door + gable window, south tall windows/door) intersecting rebuilt N-S transept block with end windows and east pointed chancel window; weathered clapboard, white-trim openings.
Heights: eave 3.8 m, total 7.3 m. Eave 3.8/ridge 7.3 m from 1959 facade photo proportion (steep roof, gallery interior); Overture height 5.14 m noted, below photo ridge proportion.
Footprint problems: Footprint merges chancel into transept block and is larger than 1757 nave alone (259.2 m2); transept openings inferred (1959 photo predates rebuild). NRHP point offset SW, unused. Anchor unverified.
Uncertainties are labelled in the sculpt.py docstring; unseen elevations follow the documented bay rhythm.

## Judge reviews

# Judge review — 71000235 Prince George's Chapel (independent judge, did not sculpt)

Evidence viewed: NPS Text description + Photos PDF p.1 (1959 facade from southwest: steep gable, west door + window above, south tall windows flanking door, dark shingles) and interior; post-nomination transept/chancel rebuild (1969-74) and clapboard replacement from Town of Dagsboro + SAH Archipedia secondary sources cited in README; README + sculpt.py; fresh render of candidate.gltf. Renderer tan walls partly artifact (texture ignored); embedded clapboard texture averages (124,109,90), a weathered tan-brown.

Final scores: 4.0/3.5/3.5/3.0/4.0 = 3.6
Verdict: PASS
Largest discrepancy: Rebuilt transept/chancel detail is inferred, not evidenced — single centered transept-end windows, east pointed chancel window, solid rectangular east block merging the chancel, and weathered tan color all need checking against a current photo; the 1959 photo predates the rebuild and shows dark shingles.
footprintProblem: merged

Identity: Confident identity — exact Overture name 'Prince George's Chapel', 7.0 m, religious subtype, cruciform footprint matches the rebuilt plan; NRHP locator point offset southwest correctly unused. Provisional only on transept detail/colour, not on which building this is. Chancel is merged into the transept block in the outline, hence merged.

- Massing/roof 4.0: Steep-gabled nave intersecting a wider north-south transept block reproduces the cruciform footprint extents (22.0x15.4 m modelled vs ~22.5x15.8 m bbox) and the house-like steep roof of the 1959 photo; asymmetric transept protrusion (more north than south) matches the outline. East block is a solid rectangle, so the chancel step is lost, and intersecting roofs simply overlap.
- Openings/bays 3.5: West gable door + window above (correctly offset south of center), south tall windows flanking a door, and inferred north mirror match Photo 1 rhythm and proportions. Transept-end and east gothic windows are plausible but unevidenced; white trim contrast is understated.
- Features 3.5: Corner boards, eave bands, and entry steps present; correctly no chimney, dormers, or signage invented. No gallery/box-pew interior (out of scope), no graveyard.
- Materials/color 3.0: Clapboard texture follows the documented post-1969 replacement of cedar shingles, but the weathered tan-brown palette is unverified — current weatherboards may read greyer/whiter; roof tone plausible. This is the weakest-evidenced category.
- Footprint fit 4.0: Blocks follow the Overture cruciform outline closely in extent and protrusion; anchor is footprint vertex-mean, unverified. Held below 4.5 by the merged chancel/transept rectangle.
