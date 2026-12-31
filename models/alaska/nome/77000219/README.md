---
nrhp_ref: '77000219'
name: Berger, Jacob, House
state: alaska
county: Nome
city: Nome
address: 1st Ave.
gers_id: aa42bab2-530c-453b-9209-ea59530e2b37
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -165.41166162142855
lat: 64.49983681428571
eave_height_m: 6.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000219
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  footprint_problem: wrong-shape
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: wrong-shape'
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: a113a899-41ab-4e7e-bac2-16995ca41ae4
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -165.41166162142855
  lat: 64.49983681428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000006925636b2cad64c09624cff5fd1f50401904560e2dad64c0e97e4e41fe1f5040c2983e852dad64c0bafd4d83fd1f504013ff66182dad64c00db78d50fd1f5040f233e48e2dad64c0a895f892fc1f50408783296f2cad64c03898970dfc1f504060b653292cad64c08b20297dfc1f504096b5a8aa2bad64c0d8bd7042fc1f504043160e292bad64c03df60e12fd1f50407ea1ecd22bad64c019ef7d60fd1f50401938a0a52bad64c0e3aa0da9fd1f5040169dd1fb2bad64c00137e6d0fd1f50404f1d50db2bad64c00d9de804fe1f50403149c0432cad64c0fba42435fe1f50406925636b2cad64c09624cff5fd1f5040
  bbox:
  - -165.41183471679688
  - 64.499755859375
  - -165.41151428222656
  - 64.4999008178711
publishable: false
---

# 77000219 - Berger, Jacob, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "Victorian dream home that Jacob Berger completed in 1904... probably the first two story residence on all of the bleak Bering Sea Coast"
- "large amount of glass... three extra large windows on the second floor facade... dominant center gable was a circular Captain's window on each side of the master bedroom. Ground floor... six windows, dominated by the extruding massive central gable; and the enclosed glass door vestibule entrance"
- "The roof is modified hipped, dominated by the pyramided, shingled massive center gable. The corniced overthrust eaves are boxed"
- Photo p.1 (front facing west): shingled upper walls, pyramidal center gable with round side window, bay window below center, enclosed vestibule left with door, large windows, hip roofs either side

## Match decision

Nearest candidate aa42bab2, 5.4 m from NRHP point, 126.6 m2, score 34.6, accepted. Irregular 14-vertex polygon (15.2 x 14.3 m) approximates the house plus bay/vestibule projections, so footprintProblem=wrong-shape; massing follows the documented form inside it.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses.
4. Independent judge review (JUDGE.md), FAIL -- see Judge reviews.
5. Stage-5 fix addressing the judge's largest discrepancy (see Judge reviews). Candidate = stage 5.

## Palette / heights

Shingle-clad upper story (brown-grey), lighter siding below, dark shingle roofs, white trim. Eave 6.2 m, center gable pyramid top 10.4 m.

## Gaps

- Irregular footprint; bay/vestibule positions from Photo p.1 front only, rear inferred.
- Captain's windows modelled as discs on gable sides.
- Stage 5: Bay/vestibule positions from the front photo only; rear glazing inferred at the documented large scale.

## Judge reviews

Independent judge 2026-12-30 (`JUDGE.md`, stage-3 candidate): massing 3.5 / openings 2.5 / features 3 / materials 3 / footprint 3, mean 3.00, FAIL (pass bar mean >= 3.5, no category < 3, footprint >= 3). footprintProblem: `wrong-shape`.

Stage 5 fix 2026-12-30 (fix agent a113a899-41ab-4e7e-bac2-16995ca41ae4, did not judge): exceptional glass rebuilt per text/photo: six ground-floor facade windows (three-part glazed bay -- large centre pane flanked by narrow panes, dark glass volume with trim cap/base -- plus three large flanking windows) and the enclosed glass-door vestibule with side glass; three extra-large second-floor facade windows (tall centre pane in the gable, two horizontal flanking panes 2.4 m wide); circular Captain's windows enlarged to 1.35 m diameter on both sides of the centre gable; side/rear windows enlarged to the same large regular rhythm; glass darkened (accent was white, so openings read blank) with white trim retained; footprintProblem stays `wrong-shape`. Rendered (`render.png`) and compared against the nomination photo/text and the stage-3 render.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/3.0), footprintProblem `wrong-shape`.
