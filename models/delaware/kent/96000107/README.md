---
nrhp_ref: '96000107'
name: Woodside Methodist Episcopal Church
state: delaware
county: kent
city: Woodside
address: Main St., North Murderkill Hundred
gers_id: 51a16e24-81a1-4375-8280-94f8b199e529
overture_version: 4
status: held
lon: -75.5674939923077
lat: 39.07220795384615
eave_height_m: 5.2
total_height_m: 18.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000107
anchor:
  lon: -75.5674939923077
  lat: 39.07220795384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000557d4bb53e452c02e2350583d8943400588821953e452c0e68af7883d89434011da177552e452c0cb9d996038894340d1c2afa250e452c04ed8d9eb3889434089cb965151e452c0225bf1683e894340bf26101b51e452c0c252b8793e894340770481df50e452c0c901bb9a3c8943405562e8224fe452c03aff1b203d894340544843d74fe452c0b4acfbc74289434006eaded451e452c0e4784f2f428943407d34e6bf51e452c0080db38641894340f9bf232a54e452c08ba94fcd408943400557d4bb53e452c02e2350583d894340
  bbox:
  - -75.567637
  - 39.072033
  - -75.5673301
  - 39.0723505
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000107 — Woodside Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed. 1889 Late Gothic Revival frame church 50'4 long x 30'6 wide (15.3x9.3m), gable-front (south), steep asphalt gable with cross gable each side / slight cruciform plan, octagonal apse on north gable end, square bell tower on southeast corner with gabled entrance/narthex through tower, steepled square belfry with lancet openings/trefoil tracery, four-sided steeple with gold cross finial, novelty/German siding with octagonal-butt shingles on upper front/tower, brick foundation, all windows lancet-arched with intersecting tracery (large front + cross-gable), rose window with quatrefoil above apse, pseudo-buttresses at corners/entrance. MATCH REASSIGNED: top candidate 887765b5 is a 26.6m2 shed at NRHP point and f2176220 is the neighbouring house east (Photo p.1); chosen 51a16e24 (score 31.8, dist 8.2m, 528m2) is the church merged with the later hall north/west - historic church is its southern lobe (u-7..2.8,v-18.4..0.5), exact church location 39.072032,-75.567446 at its south front; hall NOT modelled. Anchor unverified, footprintProblem merged-complex.
Frame u at 11 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: reassigned with evidence - merged church+hall footprint, southern lobe = documented church dims; top/east candidates are shed/house. Chosen GERS 51a16e24-81a1-4375-8280-94f8b199e529 v4,
score 31.8, dist 8.2 m, area 528.0 m2,
Overture height 4.052956581115723, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 8.2m']. NRHP point [-75.56723568299998, 39.072187357000075] (never the anchor).
Anchor = footprint ring vertex-mean (-75.5674939923077, 39.07220795384615), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/chimneys/dormers/tower detail as documented; lettering not modelled.

Heights: eave 5.2 m, total 16.0 m. Nave eave 5.2/ridge 9.2m steep gable, tower to belfry 11.2m, steeple 15.2m, cross finial 16.0m (Photos pp.1,3 proportions); Overture height 4.05m is hall/eave, not total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched/lancet openings.

## Uncertainties

Anchor unverified. See MATCH note in Evidence for footprint decomposition /
reassignment / merged-complex flags where applicable.

## Stage 5 (fix round)
Judge's largest discrepancy fixed: the squat, wide tower/steeple with plain
pyramid cap and flat belfry band was rebuilt per Photos pp.1,3 — narrower,
taller square belfry (10.0–12.3 m) with a gabled dormer (gablet, ridge 13.0 m)
on each face carrying paired trefoil lancets, and a tall narrow four-sided
spire inset from the belfry (half-width 1.75 → 1.2 m, 12.2–17.4 m) with a
taller cross finial to 18.2 m (total height 16.0 → 18.2 m; cross is gold in
the text, trim is the nearest palette material). Related item: octagonal-butt
shingle zone added as a trim-clad band on the upper tower above the existing
transition band. Nave, transept, apse, openings and bay rhythm unchanged;
merged church+hall footprint and unverified anchor unchanged. Render-checked
against Photos pp.1,3: narrow spire, gablets with paired lancets and cross now
dominate the silhouette as in the photos. candidate.gltf =
rounds/stage-5.gltf (byte-identical), 104,140 bytes, 683 triangles.

## Judge reviews

# Judge — 96000107 Woodside Methodist Episcopal Church (KJ16, separate critical judge, did not sculpt)

Final scores: 3/3.5/3/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Tower/steeple silhouette is squat and wide with a plain pyramid cap and flat belfry band, missing the tall narrow spire and gabled belfry dormers with trefoil lancets that dominate Photos pp.1,3.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Nave with steep gable, cross-gable transept bumps, octagonal north apse, SE square tower with gabled entrance, large front lancet, regular side lancets, paired belfry lancets, rose window, pseudo-buttresses and cross finial are all present and regularly placed, in white weatherboard with dark asphalt roof and blue glass. But proportions/features fall short of the Late Gothic Revival identity: steeple too short/wide, no belfry gablets or intersecting/trefoil tracery, octagonal-butt shingle contrast on upper front/tower absent, cross finial not gold. Footprint fit is capped by the merged outline: the 528 m2 GERS polygon is church + later hall, the model occupies only the southern church lobe, and the vertex-mean anchor is displaced from the church.
Identity: reassigned with evidence and accepted — top candidate is a shed at the NRHP point and the east candidate the neighbouring house; the southern lobe of the merged footprint matches the documented 15.3x9.3 m church at its south front. Not the wrong building, but footprintProblem merged and anchor unverified.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Footprint is the merged 528 m2 church-plus-later-hall polygon; the model occupies only the southern church lobe and the vertex-mean anchor is displaced from the church — a limit geometry cannot fix.
footprintProblem: merged
Justification: candidate.gltf verified byte-identical to rounds/stage-5.gltf and rendered with pipeline/render_gltf_png.py against cached Photos pp.1,3 and Text Sec.7. Stage-5 fix addressed the prior largest discrepancy: the squat wide tower is rebuilt with a narrower taller belfry, a gabled dormer (gablet) on each face carrying paired lancets, a tall narrow four-sided spire inset from the belfry and a taller cross finial to 18.2 m, so the spire now dominates the silhouette as in the photos; octagonal-butt shingle zone added as a trim band on the upper tower, though its contrast is weak. Massing/roof 3.5: steep gable-front nave, cross-gable transept, octagonal north apse and SE tower/entrance present. Openings/bays 3.5: large front lancet, regular side lancets, paired belfry lancets and rose window regularly placed, but intersecting/trefoil tracery is still absent and lancets are plain. Features 3.5: gablets, cross (trim, not the documented gold), pseudo-buttresses and transition band present. Materials/color 3.5: white weatherboard, dark asphalt roof/spire, blue glass. Footprint fit 2.5, below the pass bar, for the merged church+hall outline above. Regression check: nave/transept/apse/openings unchanged, no unevidenced complexity or bay irregularity added. Identity confidence: reassigned with evidence and accepted — top candidate is a shed at the NRHP point and the east candidate the neighbouring house; the southern lobe matches the documented 15.3x9.3 m church, but anchor unverified.
