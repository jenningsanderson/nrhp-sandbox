---
nrhp_ref: '71000226'
name: Fort Delaware on Pea Patch Island
state: delaware
county: new_castle
city: Delaware City
address: Pea Patch Island in the Delaware River
gers_id: 955b60bd-3546-4beb-a670-18adb8fdb56f
overture_version: 2
status: held
lon: -75.56731143448275
lat: 39.58945444137931
eave_height_m: 9.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000226
anchor:
  lon: -75.56731143448275
  lat: 39.58945444137931
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000020000001e000000032be2cf4be452c022c7d63384cb434068356e7b4ce452c0cdc243bd85cb4340c1351c3b4de452c0df89592f86cb43405b25581c4ee452c003d6051786cb4340cc22b9a14ee452c06f788bd184cb4340d718cffb5ae452c05dcb1aab83cb434060b422c55be452c033bcfec984cb4340d63d0d735de452c06917789384cb4340941dd1f35de452c064eaaeec82cb43401e1b81785de452c00b3554d680cb4340662c3f155ce452c01254e81780cb4340e004f06055e452c098c8602063cb4340c2a38d2356e452c0f86008ef61cb4340c8354fbf55e452c0cfb9803c60cb4340bd1704fb54e452c0cf7701405fcb4340b2a0302853e452c087d970fd60cb4340e62e78874ae452c00f75c4c661cb4340bce078e349e452c0635fb2f160cb43402fd0a40348e452c0f2bd75b460cb43405e9cf86a47e452c07468476062cb4340e7655e5848e452c0443a973d64cb4340e2d9d42f47e452c0deb06d5166cb434007770c3444e452c003b0a6576fcb4340676bd84a43e452c0f1a0d9756fcb43405bc0bae042e452c05504ee2f71cb4340e91be26943e452c0781c508072cb43407ec1131f44e452c08368ad6873cb43407d03931b45e452c0bf243a7073cb4340978bf84e4ce452c0936e4be482cb4340032be2cf4be452c022c7d63384cb43400d000000c90ad9d454e452c0342c465d6bcb4340f29a577556e452c096218e7571cb4340d5e6a49c54e452c09002fa3372cb4340b5c189e857e452c09560167f80cb4340338ae59656e452c03558dd8f80cb43409880046a56e452c0d1e05bfd7dcb434072ba76b350e452c0bf5bc5877ecb434024ef1cca50e452c082db7f0981cb4340489d256d4fe452c0ac2c1be780cb43401ff301814ee452c030116f9d7fcb434037386cb64de452c01e8cd82780cb43402eb3637e49e452c0581f0f7d77cb4340c90ad9d454e452c0342c465d6bcb4340
  bbox:
  - -75.5682344
  - 39.5888443
  - -75.5665819
  - 39.5900325
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000226 — Fort Delaware on Pea Patch Island

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate. After render
check, plinth slabs were trimmed to footprint blocks (and, for the Court
House, floating cupola-window segments removed), then all stages were
re-saved so stage-3 still equals candidate. Status held, pending judge.
No Mapillary used; NPS nomination photos sufficient.

## Evidence

"pentagon-shaped fort"; "walls are of solid granite blocks" "32 feet high"; "three tiers for guns, two consisting of rows of casemates"; "two barracks buildings facing the parade ground" (Sec.7); aerial/sally-port/parade Photos viewed

## Match decision

Top candidate accepted: GERS 955b60bd-3546-4beb-a670-18adb8fdb56f v2, score 44.1,
dist 292.7 m, area 8356.0 m2, Overture name "Fort Delaware",
evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.57 'Fort Delaware'"]. Identity confidence: confident (fort identity); courtyard/barracks placement approximate.
NRHP point [-75.57161255998184, 39.590005613588545] is never the anchor; anchor is the footprint ring
vertex-mean (-75.56731143448275, 39.58945444137931), unverified.
Footprint problem: outer pentagon curtain with partial/merged inner hole ring; courtyard hand-inset, barracks approximate.

## Model / stages / heights

1. Massing: Pentagonal granite curtain ring with terreplein/parapet, open parade courtyard, north officers and west mess/kitchen barracks, two embrasure tiers, east sally port, south gun emplacements. Moat not modelled.
2. Openings/features: doors/windows/bays per Section 7 and photos above.
3. Materials/refinement: palette/texture, trim bands, columns/chimneys/
   dormers/balustrades as documented in `sculpt.py`.

Eave 9.8 m, total 10.6 m (see height note in `sculpt.py`).

## Uncertainties

Inner WKB hole ring is partial/merged, so courtyard is a scaled inset pentagon, not surveyed casemate face; barracks footprints approximate inside courtyard; embrasure count regularised.

## Stage 5 fix (2026-12-31)
Judge largest discrepancy: barracks merged into curtain/terreplein, two casemate/embrasure tiers essentially invisible, fort read as blank pentagonal ring. Fix: north/west barracks inset clear of the curtain, lowered (eave 7.0->6.2 m, ridge 9.2->7.9 m, shallower roofs) so they stand as distinct buildings facing the parade ground as in the aerial photo, parade-facing windows re-regularised on the new faces, chimneys moved with them; terreplein near-flattened (inner face 9.8->10.2 m); outer embrasure tiers enlarged and densified (7 per face, 1.7 m wide arches, two tiers); inner casemate arcades added facing the parade ground (two tiers, regular rhythm). Regression: no moat/complexity invented beyond text/photos, footprint/GERS/anchor unchanged. Render checked: barracks distinct inside courtyard, both embrasure tiers and inner arcades legible. `rounds/stage-5.gltf` byte-identical to candidate.

## Judge reviews

# Judge — 71000226 (NJ8, separate critical judge, did not sculpt)

Final scores: 3.0/2.5/2.5/3.5/3.0 = 2.9
Verdict: HELD
Largest discrepancy: Barracks merge into the curtain/terreplein and the two casemate/embrasure tiers are essentially invisible, so the fort reads as a blank pentagonal ring.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps), against cached NPS nomination text/photos in cache-NC5 and a fresh render of candidate.gltf (judge-scratch-NJ8/71000226.png).

Identity confidence: confident for fort (pentagon, name Fort Delaware, polygon overlap), approximate for courtyard/barracks placement. Massing/roof 3.0: pentagonal granite curtain at ~32 ft with open parade courtyard is right in plan, but terreplein slopes oddly and north/west barracks roofs collide with curtain instead of standing as distinct buildings facing parade ground as in aerial photo. Openings/bays 2.5: two embrasure tiers and sally port coded regularised, but render shows near-blank outer walls and tiny openings. Features 2.5: sally port, parapet coping, gun emplacements present; no moat/drawbridge, casemate arcades and circular stairs absent. Materials/color 3.5: grey granite stone plausible. Footprint fit 3.0: outer pentagon good, inner hole partial/merged so courtyard is hand-inset and barracks approximate. Below pass bar.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.0/3.0/3.0 = 3.1
Verdict: HELD
Largest discrepancy: Two embrasure/casemate tiers remain tiny dots on near-blank curtain walls and the dark terreplein ring reads as a roof, unlike the dense window tiers and pale flat terreplein in the aerial photos.
footprintProblem: merged
Justification: candidate.gltf byte-identical to rounds/stage-5.gltf (md5 verified); fresh render judge-scratch-NR6/71000226.png vs cache-NC5 aerial/parade photos and text. Stage-5 fix partly addressed the prior largest discrepancy: barracks inset/lowered and now distinct facing the parade ground, inner arcades and enlarged outer tiers coded, terreplein near-flat — but at render scale tiers/arcades are barely legible and west barracks still blends into the curtain. Massing/roof 3.5 (pentagon curtain, open courtyard, distinct barracks), openings/bays 3.0 (regular tiers coded, visually sparse), features 3.0 (sally port/parapet/emplacements; no moat), materials/color 3.0 (grey granite plausible, terreplein too dark/roof-like), footprint fit 3.0 (outer pentagon good, inner hole partial/merged, courtyard hand-inset). No regression; identity confident for the fort (name + polygon overlap), courtyard/barracks placement approximate. Below pass bar on mean.
