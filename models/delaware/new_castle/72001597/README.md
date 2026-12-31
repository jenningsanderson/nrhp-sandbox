---
nrhp_ref: '72001597'
name: England House and Mill
state: delaware
county: new_castle
city: Newark
address: 81 Red Mill Rd.
gers_id: ae876511-af7f-4c8c-9028-46566610d9c0
overture_version: 2
status: finished
lon: -75.70810351666667
lat: 39.69238361666667
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001597.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001597.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001597
anchor:
  lon: -75.70810351666667
  lat: 39.69238361666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004147ab5a52ed52c0d7506a2fa2d84340942b611253ed52c054724eeca1d84340ace3f8a152ed52c0bb5dd4939ed84340ff9c386f52ed52c08bd9379c9ed84340ca89761552ed52c0ceba90589cd843403c03d9a150ed52c0bc35fae29cd84340fa8678da50ed52c0a9c4d0459ed843401fa8aed74fed52c0f01472a59ed84340b3c3a92050ed52c030404750a1d843403c7606fc50ed52c084e27d0ba1d84340ad45555d51ed52c0ee30dc6fa3d84340ff9c386f52ed52c0651fbf12a3d843404147ab5a52ed52c0d7506a2fa2d84340
  bbox:
  - -75.7081953
  - 39.6922713
  - -75.7079982
  - 39.6924877
publishable: true
held_reason: null
footprint_problem: unsure-match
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

# 72001597 — England House and Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 (1972 + amendment) + Photos viewed (house front faces west, gable end south; sign/interior). Brick England House: three-bay northern section and lower four-bay southern section, both Flemish bond (upper larger brick, black glazed headers; lower smaller, unglazed), rubble foundation, two stories with gable-roofed attic, pent eaves along front of both levels, recent portico, molded brick water table, slate roof, date 1747 on north chimney, upper level approx. 33x32 ft, lower approx. 29x19 ft, 1972 frame two-and-a-half-storey gable-roofed rear ell at southern end of 1747 section. Frame mill (three sections, vertical board) and shed south are separate footprints, flagged not modelled.

## Match decision

REASSIGNED: top candidate e9a07501 'John England shed' (score 53.0, 63.5 m2, bogus height 14.27 m) is the contributing shed, rejected as principal; mill candidate 9160b88a (score 41.7, 243.7 m2) is the separate frame mill, flagged not modelled. Chosen candidate 2 ae876511 'John England House', score 33.7 (just under 34), dist 22.5 m, area 242.3 m2, exact name/size/address convergence. Main house u-6.4..3.3, v-11.6..11.1 (front west u=-6.4); east block u2.5..8.2, v-6.5..2.8 is the 1972 rear ell, modelled frame-pale and flagged. Anchor unverified.
Chosen GERS ae876511-af7f-4c8c-9028-46566610d9c0 v2, score 33.7, dist 22.5 m,
area 242.3 m2, Overture height 6.40631103515625, name "John England House",
evidence ['dist 22.5m', "name-sim 0.65 'John England House'"]. NRHP point [-75.70775905199997, 39.69226187700008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.70810351666667, 39.69238361666667), unverified.
No Mapillary used; NPS nomination photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   pent eaves/cornices/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.6 m, total 10.2 m. South section eave 6.6 m/ridge 10.0 m, north eave 5.9/ridge 9.2 m (two stories + attic, stepped levels in Photo; Overture height 6.41 m approx. eave). Ell eave 5.6/ridge 8.6 m.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Complexes: only the matched building
is modelled; other contributing buildings are flagged above, not modelled.

## Uncertainties

Anchor unverified; footprint is Overture 2026-12-16.0 as matched. Heights
from photo proportions/storey counts where Overture height is absent or
implausible. Judge review pending (status held).

## Stage 5 fix (HELD rework)

Largest discrepancy fixed: the southern front now has exactly four openings per floor — the door occupies the t=0.62 bay (second from north, per photo) in place of a ground-floor window, with the other three ground windows and all four upper windows regular; portico and steps moved to align with the door bay. Related: pent eaves are now front-only slabs on both sections per the text, instead of bands wrapping all sides. Northern three-bay front, massing, footprint/GERS/anchor unchanged (unsure-match flag left as-is). Render checked: stepped brick sections/ell unchanged, no extra southern opening.

## Judge reviews

# Judge review — 72001597 England House and Mill (NJ5, separate critical judge, did not sculpt)

Final scores: 3.5/3.0/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Southern four-bay front gets four windows plus an extra central door (five openings), breaking the documented bay rhythm.
footprintProblem: unsure-match

Justification: Massing/roof 3.5 — two stepped two-storey brick sections under slate gables plus lower pale frame rear ell, matching the west-front/south-gable photo in arrangement; section lengths/depths do not cleanly reconcile with the text's upper approx. 33 x 32 ft and lower approx. 29 x 19 ft. Openings/bays 3.0 — northern three-bay front correct and regular, portico aligns with the door, but the southern door is an extra bay (see above) and rear/gable openings are partly inferred. Features 3.5 — pent eaves at both levels, molded water table, end chimneys (north dated 1747) and recent portico present; pent bands wrap all sides though the text places them on the front (formerly north gable/east). Materials/color 3.5 — Flemish-bond brick palette/texture, slate roof, pale frame ell; glazed black headers not expressed. Footprint fit 3.5 — reassignment logic is sound (shed and frame mill rejected as separate contributing footprints, 'John England House' chosen), but match score 33.7 at 22.5 m is just under threshold and plan area exceeds the text section dimensions, so the match stays flagged.
Identity confidence: moderate-high — exact house name, address/size convergence and accounted-for shed/mill alternatives; not certain enough to clear the unsure-match flag.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Section lengths/depths and plan area still do not cleanly reconcile with the text's upper approx. 33x32 ft and lower approx. 29x19 ft, so the match remains flagged.
footprintProblem: unsure-match
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 match) and rendered. Stage-5 fix addressed the largest discrepancy: southern front now has exactly four openings per floor, door occupying the t=0.62 bay with portico/steps aligned, instead of four windows plus a fifth door opening; northern three-bay front unchanged, no regression. Massing/roof 3.5 — two stepped two-storey sections under slate gables plus lower pale frame rear ell, matching west-front/south-gable photo arrangement. Openings/bays 3.5 — documented 3-bay north / 4-bay south rhythm now regular; rear/gable openings partly inferred. Features 3.5 — pent eaves now front-only slabs on both sections per text (no longer wrapping all sides), molded water table, end chimneys, recent portico. Materials/color 3.5 — Flemish-bond brick palette/texture and slate roof, pale frame ell; glazed black headers not expressed and brick reads pale in render. Footprint fit 3.5 — reassignment logic sound (shed and frame mill rejected as separate contributing footprints, 'John England House' chosen) but score 33.7 at 22.5 m is just under threshold. Identity confidence: moderate-high — exact house name and address/size convergence with shed/mill alternatives accounted for; not certain enough to clear unsure-match.
