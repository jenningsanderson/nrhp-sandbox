---
nrhp_ref: 80000304
name: Sewall, Edward, Garrison
state: new-hampshire
county: rockingham
city: Exeter
address: 16 Epping Rd.
gers_id: 88f9df26-1336-4388-9231-07460c169cdc
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-7 assumptive reassigned corrected
  address): NPS point ~1.05km north of 16 Epping Rd, reassigned footprint identity/rematch
  unproven, model at documented size exceeds square 86m2 footprint (JUDGE, mean 3.00
  HELD)'
lon: -70.960116975
lat: 42.983827225
eave_height_m: 5.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000304
sculpt: sculpt.py
anchor:
  lon: -70.960116975
  lat: 42.983827225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f7b624271bd51c05da21fb2ed7d454096630d7272bd51c06dbf21f9ef7d4540952fc3da73bd51c086072868ee7d454054e7acaa72bd51c0e02a4f20ec7d45401f7b624271bd51c05da21fb2ed7d4540
  bbox:
  - -70.9601962
  - 42.9837685
  - -70.9600378
  - 42.9838859
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-7 assumptive reassigned
    corrected address): NPS point ~1.05km north of 16 Epping Rd, reassigned footprint
    identity/rematch unproven, model at documented size exceeds square 86m2 footprint
    (JUDGE, mean 3.00 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000304 — Sewall, Edward, Garrison

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: assumptive match, identity_held; awaiting independent judge.
No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Clapboard four-bay main block 40x22ft, off-center door, gable roof, two
interior chimneys in end positions, flanked by porches either side; northern
portion is the 1676 garrison (32x22ft), southern added c.1730-1751; 1.5-story
rear addition c.1810; larger rear addition c.1880 with stickwork porch.
Photo 1: front (east) elevation, photographer facing W, 8/77 — two-story white
clapboard, steep dark gable roof, two pale end chimneys, four upper sash,
off-center door.

## Match decision

Assumptive, identity_held. All tranche candidates REJECTED: the NPS point
(-70.960844, 42.993367) is ~1.05 km north of 16 Epping Rd / Park Street
Common (42.98389, -70.96028); tranche candidates are 147-284 m industrial
footprints (7,630 / 2,830 m2 etc.) around that wrong point — wrong
identity/size. Reassigned from the local Overture 2026-12-16.0 extract at the
corrected address: GERS `88f9df26-1336-4388-9231-07460c169cdc` v1, OSM house,
86 m2, 8.8x9.7 m, ~15 m from corrected coords, south side of Epping Rd facing
Park Street Common. Caveat: footprint is squarer/smaller than the 40x22ft
main block plus rear additions (area ~ main block alone), so identity stays
held for judge/finalize verification.
Anchor = footprint ring vertex-mean (-70.960117, 42.983827), never NRHP point.

## Model / stages / palette / heights

1. Massing: main block (front, 6.7 m/22ft deep) + rear additions, steep
   gable roofs, inside the 8.8x9.7 m footprint (u at 37.0°, front at v=-4.85).
2. Openings/features: four-bay front with off-center door, regular sash on
   front/sides/rear per Section 7/photo.
3. Refinement: two end chimneys + rear chimney, side porches, cornice/
   foundation bands, door head, steps; white clapboard, dark roof.

Eave 5.6 m, ridge 8.3 m, total 9.0 m (chimneys), from photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Stage 5 fix (addressing judge largest discrepancy)

Modelled at documented size: 40x22ft (12.2x6.7m) main block plus c.1810 and c.1880 rear additions in sequence behind it, even though this exceeds the square 86m2 footprint -- rematch/identity remains held, footprint fit unproven. Full side porches flanking the main block and a stickwork rear porch (columns, rail, brackets) replace token slabs. Judge 2/3/2/3/2=2.4 HELD, too-small footprint.

## Judge reviews

# Judge review — 80000304 Sewall, Edward, Garrison
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Verify identity and rematch to a footprint covering the 40x22ft main block plus both rear additions; do not compress them into the square 86m2 house footprint.
footprintProblem: too-small
Four-bay front, off-centre door and two end chimneys follow Section 7/photo, but the plan is far too square for a 40x22ft main block with two rear additions.
Rear additions are squeezed into the same small footprint, making massing/roof read as a tall compact house rather than the long garrison in Photo 1.
Flanking side porches and the c.1880 stickwork porch are only token front-corner slabs.
White clapboard/dark roof are right; identity remains unproven because the NPS point is ~1.05km off and size convergence is only to the main block alone.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Model at documented size exceeds the square 86m2 footprint; identity/rematch unproven
footprintProblem: too-small
Improvement vs prior 2.4: 40x22ft main block plus c.1810/c.1880 rear additions in sequence replace the compressed square plan; full side porches and stickwork rear porch replace token slabs.
Four-bay front, off-centre door and two end chimneys regular; no window/silhouette regression vs stage 3.
Held on footprint fit: exceeding the matched footprint is honest modelling, not a verified match.
