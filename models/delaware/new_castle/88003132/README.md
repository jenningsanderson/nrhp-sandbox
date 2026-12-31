---
nrhp_ref: '88003132'
name: Chambers House
state: delaware
county: new_castle
city: Newark
address: Hopkins and Creek Rds.
gers_id: 3c5d37ea-8235-4f54-84f5-f2fb9cf01a10
overture_version: 2
status: finished
lon: -75.7680158
lat: 39.7272134
eave_height_m: 7.4
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003132
anchor:
  lon: -75.7680158
  lat: 39.7272134
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d37da59828f152c0129150e916dd434045dac69f28f152c0ea1d13ce13dd4340056ad6be25f152c073a5f9be13dd4340930db5b725f152c09b1837da16dd4340d37da59828f152c0129150e916dd4340
  bbox:
  - -75.7681045
  - 39.7271651
  - -75.7679271
  - 39.7272617
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003132 — Chambers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Penn Plan bank house c.1816-52, uncoursed fieldstone main block approx 23x28ft, steep asphalt gable roof, plain box cornice, stone interior gable-end chimney at east end; north main facade two stories three bays center entrance, south bank side three stories three bays center basement entrance, 6/6 sash, small four-light west gable window, late-19th-c. one/two-story irregular frame addition at east end with low-pitch gable, shed sections and enclosed porch room, mid-20th-c. one-story south porch with five square posts (Text Sec.7; Photo 1 west gable).

MATCH: Top candidate chosen: exact name, score 52.0, 13.0m, 159.5m2; footprint is whole house incl. east frame addition (main block alone ~60m2), split inferred at u=0.6. Identity confident; anchor unverified; bank grade not modelled (flat origin).

Chosen GERS 3c5d37ea-8235-4f54-84f5-f2fb9cf01a10 v2, score 52.0, dist 13.0 m, area 159.5 m2, Overture height 10.274934768676758, name 'Chambers House', evidence ['dist 13.0m', "name-sim 1.00 'Chambers House'"]. NRHP point [-75.76802711799996, 39.72737866700004] (never the anchor). Anchor = footprint ring vertex-mean (-75.7680158, 39.7272134), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 7.4 m, total 10.3 m. Eave 7.4/ridge 10.3m; Overture height 10.27m supports total (three-story south bank side).
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Status held pending independent judge.

## Stage 5 fix (fixer NF32, judge NJ29 HELD 3.4)
Largest discrepancy (east frame addition nearly as large/tall as the stone block):
addition rebuilt smaller and irregular per Section 7 — two-story low-pitch part
now 4.0 m wide (was 7.0 m), eave 5.0 m / ridge 6.6 m (was 6.0/8.4), set in from
both facades, plus a lower one-story north shed section and the enclosed SE
porch room as distinct masses; openings redone to the documented pattern (south
window both floors + entrance, east gable attic/second windows, porch-room and
shed windows). Stone main block, chimney, south porch/balustrade unchanged.
Render checked: addition now reads as appendage, not a second house.
`rounds/stage-5.gltf` byte-equal to `candidate.gltf` (cmp verified).

## Judge reviews

# Judge review — 88003132 (separate critical judge NJ29, did not sculpt)

Final scores: 3.0/3.5/3.5/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: The east frame addition is modelled nearly as large and tall as the stone main block, contradicting the text that it is smaller and does not distract from the stone house.
footprintProblem: merged

Identity: confident by exact name, 13.0 m from the NRHP point; but the rectangular footprint is the whole house including the east addition, so the stone/frame split is inferred and the bank grade is not modelled.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): steep gable stone block, three-bay north facade with raised center door, three-story south bank side with basement entrance, small west gable window, stone end chimney and five-post south porch all follow Section 7/Photo 1, openings regular. The addition's 7.0 m width, 6.0 m eave and 8.4 m ridge make a second full house rather than the documented irregular one/two-story appendage, and its cream trim palette is uniform where shed sections and the enclosed porch room should break it up. Stone texture and dark asphalt roof are right.

## Re-judge (independent re-judge NR25, did not sculpt/fix; stage-5 candidate cmp-verified byte-identical to rounds/stage-5.gltf)

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Bank grade is not modelled (flat origin), so the north two-story / south three-story bank-house section reads as a flat-site house; the stone/frame split within the merged footprint remains inferred.
footprintProblem: merged

Identity: confident by exact name 'Chambers House', 13.0 m from the NRHP point; footprint is the whole house including the east frame addition, so the split is inferred and the anchor unverified.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Stage-5 fix works — the east addition is now a smaller irregular appendage (4.0 m two-story low-pitch part, eave 5.0/ridge 6.6 m, set in from both facades) with distinct lower north shed section and enclosed SE porch room, no longer a second house, per Section 7. Steep gable stone block, three-bay facades, south basement entrance, small west gable window, stone east chimney, five-post south porch with balustrade all present; openings regular and addition/porch-room/shed windows follow the documented pattern, though the attic windows flanking the chimney are absent. Materials scored from sculpt.py palette, not the beige flat render: stone texture [0.55,0.50,0.44] and dark asphalt roof are right, cream trim addition is plausible weatherboard but uniform across shed/porch-room sections. Model fills the merged whole-house footprint well; no regression vs prior JUDGE.md. Passes exactly at the 3.5 bar with no category below 3.
