---
nrhp_ref: '14000551'
name: Burton-Blackstone-Carey Store
state: delaware
county: sussex
city: Millsboro
address: 103 State St.
gers_id: 3b56513a-cd3e-4e12-91eb-455171e10be7
overture_version: 3
status: held
lon: -75.29148281428571
lat: 38.592097585714285
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000551
anchor:
  lon: -75.29148281428571
  lat: 38.592097585714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f1aabd3ea9d252c0c3e80313c94b4340cf59b09ea4d252c035c4c25ac64b43407d19d69ea3d252c00a7b246fca4b4340ebd67ca6a8d252c07f8ba94fcd4b43409dc36b4da9d252c087f82c74ca4b43405057d2e5a8d252c08dcf0946ca4b4340f1aabd3ea9d252c0c3e80313c94b4340
  bbox:
  - -75.2915834
  - 38.5919908
  - -75.2912366
  - 38.5922031
publishable: false
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; sub-position in merged footprint inferred (bank east included)
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; sub-position in merged footprint inferred (bank east included)
  sculptor_agent: e6d4e09b-d691-4fb9-a3cb-a22199eabd10
  judge_agent: 09cff834-b4b0-4ccc-840c-606ffefd7b62
  fix_agent: f100c7d2-0b0b-406f-bdd9-ca8f88a0987b
  rejudge_agent: a712c76b-ce2c-4beb-b17a-42d31ba9ec90
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000551 — Burton-Blackstone-Carey Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, held for judging.

## Evidence

NPS Text Section 7 + embedded Photos 1-5 / Figure 1 collage in Text PDF viewed; separate Photos PDF not digitized. No Mapillary needed.

Evidence: NPS Text Section 7 + embedded Photos 1-5 and Figure 1 collage viewed (separate Photos PDF not digitized). Built c.1840, two-story frame front-gable commercial building, main facade south onto State Street, original section 20x30 ft, 14-ft-square one-story lean-to rear (north) addition 1918-29, recessed clipped-corner entrance at southeast with two-light double door/transom/sidelights, two rectangular projecting shop display windows (south and east) with lambs-tongue trim, wood shingles at first floor SW/south, vertical metal siding (red in photos) over weatherboard above, asphalt-shingle roof, second-floor six-over-six windows, square attic/gable window, west exterior staircase to second-story landing and board-and-batten door, west first-floor six-over-six window and glass door, east two second-floor six-over-six + fixed nine-light first-floor window, north lean-to two-bay with six-over-six windows and gable-apex window. Sign band on south facade in photos (lettering not modelled).
MATCH: chosen top candidate point-in-footprint BUT footprint 402.3 m2 (26.4x14.8 m uv) is merged/oversize vs documented ~74 m2 store+lean-to; it evidently also covers the 1918 bank east of the store (Section 7) / neighbours. Documented store modelled at the west end of the footprint (bank is east, police north, neither modelled), fronting the south edge; footprint flagged too-big/merged, anchor unverified.

## Match decision

Chosen GERS 3b56513a-cd3e-4e12-91eb-455171e10be7 (version 3), score 90.0, dist 0.0 m,
area 402.3 m2, Overture height 4.285913944244385, name None,
evidence ['point-in-footprint', 'dist 0.0m'], sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity confidence: assumptive identity-in-footprint — point-in-footprint/score 90 for the merged polygon, but store's exact sub-position inferred; building identity itself confident from address/photos.
Rejected candidates: [('cdd5a354', 23.0, 17.0, 68.5, 'William V. Sipple & Son Monuments'), ('dffc8cc7', 21.9, 18.1, 148.4, "Kaisy's Delights"), ('f1de4b4d', 0.0, 292.3, 48.1, None), ('14e2ca59', 0.0, 285.5, 124.6, None)]
Anchor = footprint ring vertex-mean (-75.29148281428571, 38.592097585714285), never the NRHP point [-75.29148999999995, 38.59212000000008].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / description and photos.
3. Materials/refinement: palette/texture (board), trim bands, pilasters/sign/steps as documented; lettering not modelled.

Form: Red two-story front-gable frame store (20x30 ft) at west end of merged footprint, projecting south shop bay with display window and SE corner entrance, sign band, shingle base, west exterior stair/landing, north lean-to.
Heights: eave 5.6 m, total 8.6 m. Eave 5.6/ridge 8.6 m from Photo 1 two-story front-gable proportion; Overture height 4.29 m is for the merged footprint, not used.
Footprint problems: TOO-BIG/MERGED: 402.3 m2 footprint vs ~74 m2 documented; evidently includes 1918 bank east / neighbours. Store placed west per Section 7 adjacency; exact west offset within footprint inferred from south edge + bank-east, anchor unverified.
Uncertainties are labelled in the sculpt.py docstring; unseen elevations follow the documented bay rhythm.

## Stage 5 (fix round)
Judge largest discrepancy (merged 402.3 m2 footprint incl. 1918 bank) cannot be resolved in sculpt.py alone — footprint/GERS/index unchanged, store still documented-size at west end, anchor unverified; coordinator rematch/split still needed. Addressed other judge points: removed undocumented south-gable attic window (plain siding above sign in photo; north attic window retained), added projecting east display bay with hooded cap and display window, modelled recessed clipped-corner entrance as a diagonal wall with teal double door + sidelights + hood, extended wood-shingle cladding over the full first-storey south front and southwest/west wrap and both shop bays (was a 0.6 m band), and rebuilt west stair as open treads instead of solid blocks. Render viewed vs front/west photos; candidate == rounds/stage-5.gltf verified by cmp.

## Judge reviews

# Judge review — 14000551 Burton-Blackstone-Carey Store (independent judge, did not sculpt)

Evidence viewed: NPS Text Section 7 + embedded photos (south front with sign/display bay, clipped-corner entrance detail, west elevation with exterior stair, nine-light window detail); README + sculpt.py; fresh render of candidate.gltf. Renderer tan walls are an artifact (texture ignored); embedded board texture averages (158,40,26), matching the red vertical metal siding in photos.

Final scores: 4.0/3.5/3.0/3.0/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Merged footprint — the 402.3 m2 Overture polygon evidently also covers the 1918 bank east of the store, so the documented ~74 m2 store modelled at its west end occupies under a fifth of the footprint with inferred placement; verify/split the footprint or confirm the west-end offset before this can pass footprint fit.
footprintProblem: merged

Identity: Building identity confident (103 State St., point-in-footprint, form/photos converge), but identity-in-footprint is assumptive: exact sub-position of the store inside the merged polygon is inferred from the south edge and bank-east adjacency, anchor unverified. Not the wrong building; the footprint is too big.

- Massing/roof 4.0: Documented 20x30 ft two-story front-gable block, 14-ft-square north lean-to with shed roof, and projecting south shop bay with hipped hood match Section 7 and the front photo proportions (eave 5.6/ridge 8.6 m plausible). Lean-to and bay roofs are simplified.
- Openings/bays 3.5: South display window, corner door, sidelight, east upper six-over-six pair + nine-light lower, west landing/lower openings, and north lean-to pair follow the text with regular rhythm. But the recessed clipped corner is modelled flat on the south face, the east projecting display window is missing, and a square attic window is added to the south gable where the front photo shows plain red siding above the sign (attic window is documented at the north gable apex, which is modelled).
- Features 3.0: Sign band (lettering not modelled, acceptable), west exterior stair/landing/rail, and bay hood are present. Stair is solid blocks rather than the open framed stair in the west photo; lambs-tongue trim, transom/sidelight framing, and the teal double door are not distinguished.
- Materials/color 3.0: Red vertical siding texture and dark asphalt roof are right. The wood-shingle first floor that dominates the south/southwest photos is reduced to a 0.6 m dark band around the main block, with the shop bay red to the ground; shingles should cover the full first-story front below the bay hood in weathered grey-brown.
- Footprint fit 2.5: Correctly sized documented building, but placed by inference inside a merged/oversize footprint (402.3 vs ~74 m2) that includes neighbours; on the map it will not fill or align verifiably with its GERS footprint. This alone holds it below the pass bar.

## Re-Judge (independent, stage-5; did not sculpt or fix)

Evidence: initial JUDGE.md, README stage-5 note, sculpt.py, NPS Text Section 7/8 + Figure 1 photo collage (cache-A2), fresh render of candidate.gltf (candidate == rounds/stage-5.gltf verified by cmp; renderer ignores board texture, colour judged from sculpt.py WALL/TEXTURE).

Re-Judge scores: 4.0/4.0/3.5/3.5/2.5 = 3.5
Verdict: HELD
Largest discrepancy: Merged 402.3 m2 footprint evidently including the 1918 bank east of the ~74 m2 documented store, whose west-end placement inside the polygon remains inferred and anchor-unverified.
footprintProblem: merged

Stage-5 did NOT fix the initial largest discrepancy (merged footprint; unchanged GERS/index, as README states — coordinator rematch/split still needed), so footprint fit stays 2.5 and the model is HELD despite mean 3.5 (pass requires footprint >=3, none <3). It did fix the secondary judge points: undocumented south-gable attic window removed (plain red siding above sign, per front photo; north gable-apex window retained), projecting east display bay with hooded cap added, recessed clipped-corner entrance now a diagonal wall with teal double door and sidelights, wood-shingle cladding extended over the full first-storey south front/west wrap and both shop bays, and the west stair rebuilt as open treads with landing/rail.
- Massing/roof 4.0: 20x30 ft two-storey front-gable block, north lean-to and both shop bays match text/photo proportions; lean-to/bay roofs simplified.
- Openings/bays 4.0: south display, clipped-corner door/sidelights, east display + upper six-over-six pair, west landing/lower openings and north lean-to pair follow the text with regular rhythm; the nine-light east lower window now sits on the main wall behind the new east bay, a minor conflict.
- Features 3.5: sign band (lettering unmodelled), open west stair/landing/rail and bay hoods present; stair lacks the photo's X-bracing/stringers, lambs-tongue trim simplified.
- Materials/color 3.5: red vertical board siding and dark asphalt roof correct; shingle first storey now full-height but rendered in dark roof tone rather than weathered grey-brown.
- Footprint fit 2.5: correctly sized documented building inferred inside a merged/oversize polygon; will not fill or verifiably align with its GERS footprint on the map. No regression or unevidenced complexity found in stage-5 additions.
