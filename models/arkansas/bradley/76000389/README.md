---
nrhp_ref: '76000389'
name: Bradley County Courthouse and Clerk's Office
state: arkansas
county: bradley
city: Warren
address: Courthouse Sq.
gers_id: e736c266-c5e9-4e7e-bbbf-d0549049fcb3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.06376317
lat: 33.61489695
eave_height_m: 8.5
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000389.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000389.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000389
sculpt: sculpt.py
anchor:
  lon: -92.06376317
  lat: 33.61489695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000adcbdf73160457c0075dc2a1b7ce4040428bb674160457c0d95427b1b5ce404084ae8e2d150457c0afd579afb5ce4040e3cdd02e150457c045fde4deb2ce4040e3cdd02e150457c09f1ad423b2ce4040d767cefa140457c09f1ad423b2ce4040a2c739fb140457c076fd82ddb0ce4040fcb9b255130457c04c7ed5dbb0ce40404a46297c110457c08e3f51d9b0ce40404a46297c110457c08720bd97b1ce404039ded38b100457c0f360e696b1ce4040b03fe488100457c04ea72b8eb9ce4040f5a85379160457c060e40a94b9ce4040bf08bf79160457c072df6a9db8ce40406bc2ac06170457c0079f419eb8ce40406bc2ac06170457c03d9e961fb8ce404036221807170457c0075dc2a1b7ce4040adcbdf73160457c0075dc2a1b7ce4040
  bbox:
  - -92.0639055
  - 33.614772
  - -92.0635092
  - 33.6150384
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000389 — Bradley County Courthouse and Clerk's Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

1903 two-storey brick courthouse by Frank W. Gibb, pavilion roof, two brick colours, rusticated first floor, brick quoins/pilasters, cut-stone water table/belt courses, central core projecting slightly flanked by wings/towers. South facade three sections: central white eaves balustrade, one-storey flat-roof portico on Tuscan columns with balustraded roof, recessed entry cut-stone arch/keystone + Tuscan pilasters, first-floor double-hung windows with awnings, three paired second-floor windows with round-arched multi-light transoms/keystones separated by four brick pilasters with stone bases/Doric capitals, sign band. East 2.5-storey tower: single windows first, paired tall slender + small arched second, arched openings on Corinthian columns + denticulated cornice + pavilion roof top. Dominant SW three-stage clock tower: paired arched windows, dentil/modillion cornices, four-faced round clock flanked by coupled Tuscan brick pilasters, cupola arched openings/dentiled cornice/hexagonal roof/finial. Hipped wings east/west entries with 1.5-storey gabled bays. North three sections, three arched centre windows. Clerk's Office 1890 one-storey pavilion-roof brick east of courthouse (separate footprint). Photo viewed.

## Match decision

Chosen GERS e736c266-c5e9-4e7e-bbbf-d0549049fcb3 v4, score 90.0, dist 0.0 m, area 858.7 m2, sources OpenStreetMap, Microsoft ML Buildings. point-in-footprint score 90, margin 63.8; 858.7 m2 complex outline 36.7x29.4 m = core/wings/towers. Separate 100.1 m2 footprint 13.8 m east is consistent with Clerk's Office and was NOT merged/sculpted (one GERS per model; flag for coordinator). Identity high, footprint complex.
Anchor = footprint ring vertex-mean (-92.06376317, 33.61489695), never the NRHP point (-92.06359200299994, 33.61484523400003).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u=east v=north in anchor-relative coords (bbox x=-13.2..23.5 y=-13.8..15.6); main core x=0..18, SW clock tower x=-1..6 y=-13.8..-6, SE tower x=16..23.5, west/north wings lower, portico/balustrade/clock discs/cupola stage 3. Heights inferred from photo/Overture 12.1 m.
Heights eave 8.5 m / total 19.0 m inferred from storeys/photo proportion (Overture height: 12.086048126220703). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 76000389 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 2.5/2/3/3/2.5 = 2.6
Verdict: HELD
Largest discrepancy: east and north window rows float in air beyond the tower/core walls (segments run past the modelled massing)
footprintProblem: complex

Clock tower with disc clocks, cupola/finial, south portico/balustrade, sign band and paired arched upper windows are attempted, but the west/north wing is a large undifferentiated block, the east tower lacks its arched Corinthian top stage, pavilion roofs are flattened hips/pyramid, two brick colours/rustication are lost in one wall material, and several openings are detached from any wall in the render. Clerk's Office (separate footprint) is not modelled. Regression/detail: south windows regular, clock discs present on S/W only, cupola silhouette too small; floating windows are a clear regression-class defect.
