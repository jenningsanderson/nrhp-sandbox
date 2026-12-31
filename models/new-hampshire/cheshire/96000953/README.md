---
nrhp_ref: 96000953
name: Drewsville Mansion
state: new-hampshire
county: cheshire
city: Walpole
address: Old Cheshire Trnpke., S end of Drewsville Village common
gers_id: 7020b23e-121d-4683-9e88-76378bab8457
overture_version: 4
status: finished
held_reason: null
lon: -72.39224235
lat: 43.1269527375
eave_height_m: 7.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000953.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000953.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000953
sculpt: sculpt.py
anchor:
  lon: -72.39224235
  lat: 43.1269527375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e50d30f31d1952c09f967a713d904540dc77561c181952c0bd25efd23c9045400096f0df171952c0858abb8b41904540f9b8db9a191952c01473b5ba41904540172eabb0191952c0808b040940904540f8e351851a1952c033c0aa1f409045403489d57a1a1952c00e5a59ec4090454062461dc21d1952c0446d1b4641904540e50d30f31d1952c09f967a713d904540
  bbox:
  - -72.392453
  - 43.1268562
  - -72.3920822
  - 43.1270059
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000953 — Drewsville Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, photos 1, 3, 5, 7)

1880 Stick/Eastlake mansion. Main block 2 stories, 4x3 bays, end to the
turnpike, facade (north) to the common; granite foundation, clapboards,
slate hip roof with iron cresting, brick corbel-cap chimney on the west
slope, paired-bracket cornice. Facade: double-doored central entry and window
west under a 1-story porch (chamfered posts, jigsawn frieze), 1-story
3-sided bay east of entry, two-part window above it, projecting 3-sided
second bay on the porch roof, gabled roof projection above with 3-part
window and cutout gable. West end: two 2-story 3-sided bays flanking blind
openings. South rear of main: 5 bays first floor, 4 above, central 1-bay
porch. Two-story hip wing east of main (irregular north fenestration, gable
wall dormer with decorative truss), two-story gable ell of lesser height at
the east end (decorative trusses, north truss porch; south wing porch on
plain posts). The two-story horse barn to the southeast is the second
contributing building; it is not in the matched footprint and is not modelled.

## Match decision

Chosen GERS `7020b23e-121d-4683-9e88-76378bab8457` v4, score 90.0,
point-in-footprint, dist 0 m, area 387.1 m²; the footprint plan reads as
main block + north-recessed wing + north-projecting ell exactly as described
and photographed: confident, no identity_held flag. The next candidate
(152.9 m², 25.4 m south) is plausibly the horse barn and was rejected for the
mansion. Anchor = footprint ring vertex-mean (-72.39224235, 43.1269527375),
never the NRHP point (-72.392356598, 43.126873253).

## Model / stages / palette / heights

1. Massing: main 16.3x13.0 m hip block, recessed hip wing, lesser gable ell,
   all rooted in the footprint outline (u east at -4°, v north).
2. Openings/features: facade entry/bays, west 2-story bays with blind
   center, south 5/4-bay rear, wing dormer, ell gable/east fenestration.
3. Refinement: granite foundation and bracketed cornice bands, north porch
   with posts/frieze/rails/steps, gabled facade projection, south porches,
   ell truss porch, chimneys, ridge cresting hint.

Light clapboard, slate-gray roof, white trim. Heights: main eave 7.6 m, hip
ridge 10.2 m, gabled projection to 11.6 m total; wing eave 6.4 m; ell eave
5.4 m / ridge 8.0 m — from two-story form and photo proportions. Mapillary
not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 96000953 Drewsville Mansion
Judge agent: separate judge
Scores: M/O/F/Mat/FP = 4/4/3/4/5 = 4.0
Final scores: 4/4/3/4/5 = 4.0
Verdict: PASS
Largest discrepancy: Gabled facade projection reads as a blank protruding tower to 11.6 m; make it a facade-flush dormer gable with apex near the 10.2 m hip ridge as photographed.
footprintProblem: none
Footprint plan (387.1 m2, point-in-footprint) is reproduced almost exactly as main hip block, recessed hip wing and north-projecting gable ell; horse barn correctly excluded as a separate building.
North porch with posts/frieze/rails, projecting bay above it, 1-story east bay, two west 2-story bays with blind centre, south 5/4-bay rear, wing dormer, ell truss porch, brackets, cresting hint and west-slope chimney match Section 7/photos.
West and facade bays lack the glazed side faces shown in photos, and Stick/Eastlake jigsawn/truss ornament is only hinted by plain bands.
Light clapboard, slate-gray hip roof and white trim are correct; chimney/foundation accent is darker than brick/granite but acceptable at this scale.
