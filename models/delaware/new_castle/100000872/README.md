---
nrhp_ref: '100000872'
name: George Read, II, House
state: delaware
county: new_castle
city: New Castle
address: 42 The Strand
gers_id: e7de5ab9-853b-4898-89ca-9a7a48420b6d
overture_version: 2
status: finished
lon: -75.56156777692307
lat: 39.65969760769231
eave_height_m: 8.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000872.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000872.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000872
anchor:
  lon: -75.56156777692307
  lat: 39.65969760769231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006eae505aeee352c06156838b70d4434066aec21cf3e352c046a0b07a76d443400042dab5f3e352c088f19a5775d44340f5b06197f2e352c0dc2340f273d4434084b064d8f2e352c06621f07673d4434079c3c771f1e352c08440d3b771d44340b4d8dc87f2e352c03ec857a76fd443408b620333f0e352c08dfb45bf6cd4434038674469efe352c0d4bb783f6ed4434080e89326efe352c045a56cec6dd443407a4265b2eee352c0c136e2c96ed44340e5f5bb0befe352c014bf73396fd443406eae505aeee352c06156838b70d44340
  bbox:
  - -75.5617499
  - 39.6595687
  - -75.5614229
  - 39.6598657
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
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

# 100000872 — George Read, II, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NHL nomination Sec.7 + Photos 1-3 viewed (standard Text/Photos PDFs in cache are 2 KB stubs; cached NHL PDF is the evidence source). Federal/Adamesque, 1804: "three attached, telescoping blocks. The main block is two-and-one-half stories high and measures 49'-2\" across its front and 48'-0\" deep"; second block 21x32 ft, 3.5 stories; third 16x26 ft, 2 stories; "truncated side gable roof topped with a widow's walk", clay tile; "five-bay façade is defined by strict symmetry", Palladian window with iron balcony over raised entry, "Paired brick chimneys connected by tall masonry bridges rise from the north and south ends of the roof", pedimented dormers, Flemish-bond facade.
No Mapillary used; nomination evidence sufficient.

## Match decision

Top candidate accepted (score >= 34 rule): GERS e7de5ab9-853b-4898-89ca-9a7a48420b6d v2,
score 62.1, dist 32.9 m, area 361.2 m2,
Overture height 7.828303813934326, name "George Read II House",
evidence ['polygon-overlap 1.00 of footprint', "name-sim 1.00 'George Read II House'"], sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: confident — exact Overture name, NRHP polygon overlaps footprint 1.00, telescoping plan and dimensions match NHL text.
NRHP point [-75.56128316838792, 39.659346538504444] (never the anchor). Anchor = footprint ring
vertex-mean (-75.56156777692307, 39.65969760769231), unverified.

## Model / stages / heights

1. Massing: Main block 16.1x15.6 m (footprint; documented 15.0x14.6 m) with truncated gable, widow's-walk deck+balustrade+urn posts, dormers, paired bridged chimneys, Palladian centre bay, entry platform/steps; two telescoping rear ell blocks stepping down NW.
2. Openings/features: doors/windows/bays per Sec.7 and photos above.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys, dormers/porches as documented; lettering not modelled.

Eave 8.4 m, total 11.6 m (see sculpt.py SPEC note).
Unseen elevations follow the documented bay rhythm.

## Uncertainties

Footprint main block ~1 m larger each way than documented dimensions (Overture outline kept as root); NHL Photos 1-3 (facade/south, entrance, west/south) viewed after initial render and confirm form; stage-3 re-saved = candidate after clay-tile roof colour muted toward photos (noted here per brief). Render checked: clay-tile roof, dormers, widow's walk, Palladian bay read.

## Judge reviews

# Judge review — 100000872 (Delaware New Castle tranche NJ2, wave 1)

Separate critical judge; did not sculpt this model. Evidence: README.md + sculpt.py, cached nomination text/photos in cache-NC2, candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ2/ and viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Final scores: 4.0/4.0/4.0/3.5/3.5 = 3.8
Verdict: PASS
Largest discrepancy: Main block is ~1 m oversize each way vs documented 49'-2" x 48'-0", and the truncated roof reads as a full gable with the widow's-walk deck laid over it.
footprintProblem: none
Identity confidence: confident

Justification: Massing: three telescoping blocks stepping down NW, main 2.5-story block with widow's-walk deck/balustrade/urn posts, ell blocks lower. Openings: strict 5-bay symmetry, raised central entry with fanlight, Palladian window over entry, cellar windows, exposed west 3 bays, regular ell fenestration. Features: paired bridged chimneys at both roof ends, pedimented dormers front/rear, Palladian balcony rail, wide entry steps, modillion cornice band. Materials: Flemish-bond brick, muted clay-tile roof and pale trim consistent with NHL Photos 1-3. Footprint: exact name, NRHP polygon overlap 1.00; Overture main block larger than documented dimensions, kept as root. Evidence from cached NHL PDF (standard Text/Photos are stubs).
