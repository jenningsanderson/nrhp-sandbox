---
nrhp_ref: 91001757
name: Sawyer--Medlicott House
state: new-hampshire
county: grafton
city: Piermont
address: Jct. of Bradford and River Rds.
gers_id: 5836f641-606a-42e4-aca6-238e87b54459
overture_version: 4
status: finished
held_reason: null
lon: -72.105459675
lat: 43.97780826666667
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001757.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001757.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001757
sculpt: sculpt.py
anchor:
  lon: -72.105459675
  lat: 43.97780826666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f2f0f9bcbd0652c0fcf0e2b32bfd45408782be99bd0652c06851e97129fd45402403e55bc40652c0153f219628fd454066f2727dc40652c0916e3ab82afd454012a9c4d0c50652c0ea43728d2afd45408fcaa88dc50652c05e25694826fd4540f24982cbbe0652c0b037312427fd45400a8c50c7be0652c0815770e426fd4540690def83bd0652c0fe028b0d27fd4540a5c97b8bbd0652c0f282e38d27fd4540597dbfe2ba0652c0d4974ae427fd4540e87cc223bb0652c0b4869c082cfd4540f2f0f9bcbd0652c0fcf0e2b32bfd4540
  bbox:
  - -72.1058237
  - 43.9777308
  - -72.1051566
  - 43.9779063
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: f02b1aae-c546-4ccd-aca2-5963ea2f68d9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001757 — Sawyer--Medlicott House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity confident; connected complex modelled within merged outline; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1820 2.5-story brick main block facing east, common bond, granite foundation, gable roof metal/asphalt, four tall interior brick chimneys, moulded eaves/cornice returns, 6/6 sash soapstone lintels louvered blinds, five-bay east facade centered Federal doorway granite steps sidelights elliptical fanlight fluted pilasters, north/south 4-bay with 6/3 attic sash, rear irregular; attached clapboard ell west (angled junction, 12/8 sash, door), garage west of ell 3 modern doors north, 1982 stable + older shed at right angles NW, gable asphalt roofs. Photo north/rear view viewed (brick main right, white ell left).

## Match decision

Chosen GERS `5836f641-606a-42e4-aca6-238e87b54459` v4, score 37.4, dist 2.6 m,
area 520.2 m², sources Microsoft ML Buildings. Confident: score37.4 dist2.6m, 520.2m2 ML outline 53m E-W = main+ell+garage+stable/shed connected complex as nominated; modelled as series within outline. Others 105m+ rejected.
Anchor = footprint ring vertex-mean (-72.105459675, 43.97780826666667), never the NRHP point
(-72.10530365399995, 43.97792108400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 10.2 m. Main eave 7.0m/ridge 10.2m 2.5 stories; ell/garage/shed lower per text+photo.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 91001757 Sawyer--Medlicott House
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Angled ell junction is straightened and stable/shed/garage masses are generic; angle the ell.
footprintProblem: complex
Brick main block, clapboard ell, garage and stable/shed series fill the connected outline.
Five-bay east facade, Federal doorway, attic sash and four main chimneys are correct.
Louvered blinds only on front; soapstone lintels/cornice returns simplified.
520m2 outline matches the nominated connected complex; fit is complex, not wrong.
