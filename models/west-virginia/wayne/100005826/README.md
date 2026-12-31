---
nrhp_ref: '100005826'
name: First Congregational Church of Ceredo
state: west-virginia
county: wayne
city: Ceredo
address: 600 C St.
gers_id: 119ff51f-4374-447f-8fb2-1cbfca2a1521
overture_version: 2
status: finished
held_reason: null
lon: -82.55943306956522
lat: 38.39675336521739
eave_height_m: 5.2
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005826.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005826.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005826
anchor:
  lon: -82.55943306956522
  lat: 38.39675336521739
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000fd811722cca354c09ef24300cb3243400fbff627cca354c0928c41ccca324340fcc0fae4cda354c05c8dec4acb3243405bf745f8cda354c015e126a3ca3243402b42fba2cea354c0ce48ced3ca324340c018dbb5cea354c099d9e731ca324340a8469edacfa354c0bcafca85ca324340a7a2c222d0a354c09a27d714c832434090bfb4a8cfa354c02fb99bf1c7324340e3d418becfa354c0dcd4e539c732434078dca62ecfa354c0f3e8a111c73243403d201a27cfa354c0f949b54fc732434043f7f6f8cea354c0ac504942c7324340a21639facea354c088d68a36c7324340261296c2cda354c0e8829fddc6324340a38f9ec7cda354c0ac9800b2c6324340ea9dc02acda354c0dcee8a85c63243404abd022ccda354c04d34a37ac63243406ee1d462cba354c030359df8c53243405d03b6decaa354c075bb4d6eca324340c8fb276ecba354c0f2666897ca324340b6be4868cba354c0fdcc6acbca324340fd811722cca354c09ef24300cb324340
  bbox:
  - -82.5595786
  - 38.3966666
  - -82.5592572
  - 38.396829
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005826 — First Congregational Church of Ceredo

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

1886 one-story wood-frame Queen Anne church (Samuel Floyd Hoard), 1926 eastern annex; white horizontal siding above black round-shingle skirt to sill level, stone foundation, irregular hipped roof (black composite shingles) with cross-gable wall dormers/cruciform form, prominent square bell tower on SW corner with shingle skirt, tall shingled flared spire and metallic foliate finial, sawed spandrels/decorative arches, original bell. South facade: entrances west (under tower) and east, stone steps, double wood doors, 4 stained-glass windows centre + 5 east; west 4 stained + 2 small above; north 4 stained + 3+3 square plain; east 5 stained + 2 plain above + 1 square. NPS Text/Photos PDFs are 1965-byte not-digitized placeholders; full nomination read from WV SHPO PDF (mapwv.gov) incl. site/floor plans and south/southwest photos (white walls, dark spire/roof, black skirt).

## Match decision

Top candidate score 62.8, dist 2.2 m, name-sim 1.00 'First Congregational Church of Ceredo', 356.5 m2, margin ~43 over next; exact name + 600 C St. corner siting + E-W plan with SW tower notch converge. Accepted, high confidence.
Anchor = footprint ring vertex-mean (-82.55943306956522, 38.39675336521739),
never the NRHP point [-82.55959999999999, 38.396750000000054]. Footprint 356.5 m2,
dist 2.2 m, score 62.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'First Congregational Church of Ceredo'. Duplicate-GERS check within tranche: chosen GERS
used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / secondary evidence and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 16.0 m. Eave 5.2 m / total 16.0 m (tower spire+finial) from one tall story and photo tower proportion (~3x eave); Overture height 5.50 m consistent with eave, not tower.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# JUDGE — 100005826 First Congregational Church of Ceredo

Independent judge (did not sculpt). Evidence: WV SHPO nomination in cache-wv1 (1886 Queen Anne wood-frame church, 1926 eastern annex, white siding over black round-shingle skirt, irregular hipped roof with cross-gable dormers, SW square bell tower with flared shingled spire/finial, documented stained-glass counts per elevation, two south entrances); NPS PDFs not-digitized placeholders; render.png and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | One-storey sanctuary+annex, hipped roofs, cross-gable dormers and dominant SW tower/spire read correctly; annex hip is plainer/larger than the irregular cruciform roof and spire is a straight pyramid, not flared. |
| Openings/bays | 3.5 | Stained-glass counts follow evidence on south/west/north/east and both entrances present; east entrance overlaps the south annex window rhythm, stained glass is solid teal rectangles without arch/tracery. |
| Features | 3.5 | Black skirt, tower cornice, finial, entrance shed/gable roofs and stone steps present; sawed spandrels/decorative arches reduced to a bracket row. |
| Materials/color | 4.0 | White clapboard, black skirt and dark shingle roof/spire match photos; stone foundation not distinct. |
| Footprint fit | 3.5 | Exact-name match, 356.5 m2, E-W plan with SW tower; rectangular volumes approximate the irregular outline/notches. |

Final scores: 4.0/3.5/3.5/4.0/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Eastern annex massing/roof is a plain large hip and its south entrance collides with the five-window stained-glass rhythm, flattening the documented irregular cruciform form.

Specific fix instructions:
- Break annex roof with the documented cross-gable/cruciform hips and shift east entrance clear of annex windows (or drop the overlapped window).
- Flare spire base and add belfry arch trim/sawed spandrels; give stained glass arched heads.
- Regression/detail pass: window regularity evidence-based, no regression; silhouette tower/spire/finial correct. No prior judged round.

footprintProblem: none
