---
nrhp_ref: '79000775'
name: Blackfoot I.O.O.F. Hall
state: idaho
county: bingham
city: Blackfoot
address: 57 Bridge St.
gers_id: bfbc164f-1aba-4aa6-a2c6-36765b7443dc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.34505936
lat: 43.189339907
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000775
sculpt: sculpt.py
anchor:
  lon: -112.34505936
  lat: 43.189339907
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000100000004ebdc9ca0a165cc0afc1b11d429845405c55f65d11165cc04b6d4eca49984540734c71b012165cc0f960be6147984540b689eeb410165cc05a89d40f459845407a54fcdf11165cc09c983ff04298454091065cfc12165cc001721d3e4498454006e3964517165cc0db10887c3c9845402f489ffb17165cc0b1a547533d98454004920b291a165cc0c5da29673998454053ab54f517165cc025a71bcd36984540be47a23c18165cc0c6e6994d369845402e56d4601a165cc018213cda3898454068db7a971c165cc033a3c453349845404803d3c416165cc066b50aac2d98454084c2fb0516165cc054782ba62d9845404ebdc9ca0a165cc0afc1b11d42984540
  bbox:
  - -112.3454951
  - 43.1888931
  - -112.3444087
  - 43.1897519
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000775 — Blackfoot I.O.O.F. Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Blackfoot I.O.O.F. Hall, 57 Bridge St: two-story, NE side of W Bridge mid-block, rough lava-rock rear/side walls, refined brick facade above remodelled shopfronts, large round central window with cut-stone trim (Oddfellows emblem), two tall rectangular flanking windows with stone lintels, flat pilasters at margins, galvanized-iron repousse cornice. Photo from south: corner-visible 2-story block, round window upper centre, shopfront awnings, long lava-rock side. Modelled at hall scale inset in merged downtown footprint near NRHP point, offset from model centre.

## Match decision

Nearest candidate is shared merged block bfbc164f (3411.9m2, 14.3m) also claimed by Standrod Bank/Jones Building — grouping noted, footprint_problem merged. 259.3m2 candidate 19.6m west rejected: across Bridge St from the 57 Bridge point and inconsistent with mid-block NE-side description. Assumptive nearest.
Match confidence: medium assumptive (merged block). Chosen GERS bfbc164f-1aba-4aa6-a2c6-36765b7443dc v2, score 25.7, dist 14.3m, area 3411.9m2, evidence ['dist 14.3m'].
Anchor = footprint ring vertex-mean (-112.345059360, 43.189339907), never the NRHP point [-112.34550098499994, 43.189314041000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0x24.0 m model on footprint axes (u at 51.1°, centre offset -24.7,8.0 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.6 m / total 8.3 m from nomination form, documented dimensions and photo proportion.
Wall [0.78, 0.72, 0.64, 1], roof [0.45, 0.45, 0.46, 1], accent [0.85, 0.78, 0.64, 1], texture brick.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. plain round window with stone ring (no spokes), tall sash with stone lintels, shopfronts/awnings, brick front vs lava-rock side overlay, repousse cornice; merged inset cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Merged-inset shopfronts full bay width with deeper awnings; repousse cornice deepened with double bracket rows; round window and flanking sash enlarged; corner pilasters and frieze/sign band boldened. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 79000775 Blackfoot I.O.O.F. Hall

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 3/2/3/2/2 = 2.4
Verdict: HELD
Largest discrepancy: Round central window present but as a star-spoked disc, flanking tall windows and remodelled shopfronts weak, slab roof over plain beige block
footprintProblem: merged

Hall inset at scale in a 3411.9m2 merged downtown block caps footprint fit. Lava-rock side/rear walls, brick facade, cut-stone trim, pilasters and repousse cornice do not read in render.

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Plain round window, tall flanking sash, awnings and brick/lava-rock split improved vs stage-3, but shopfronts/cornice weak and hall inset in merged downtown block
footprintProblem: merged

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Round window/flanking sash and shopfront/awning enlarged vs stage-5, but only part of facade rhythm reads, cornice weak, lava-rock side blank, hall inset in merged downtown block
footprintProblem: merged
