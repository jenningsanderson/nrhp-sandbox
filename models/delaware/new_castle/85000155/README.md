---
nrhp_ref: '85000155'
name: Reynold's Candy Company Building
state: delaware
county: new_castle
city: Wilmington
address: 703 N. Market St.
gers_id: 2b5c0a12-8bb8-430a-9900-d9f2f63506f9
overture_version: 1
status: finished
lon: -75.549985075
lat: 39.742906850000004
eave_height_m: 12.2
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000155
anchor:
  lon: -75.549985075
  lat: 39.742906850000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004ab148b835e352c02e0e1df11adf4340558a784636e352c0c477071d19df43409a91e63430e352c06725523f14df4340889cbe9e2fe352c08ac7eafb15df43404ab148b835e352c02e0e1df11adf4340
  bbox:
  - -75.5501877
  - 39.7428054
  - -75.5497815
  - 39.7430097
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000155 — Reynold's Candy Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 byte-equal to candidate (`cmp` verified), pending judge. Status held.

## Evidence (Section 7, quoted)

"Three-story, three-bay commercial building with a rectangular plan. Bearing wall brick construction... A curved cast metal canopy over front doors is supported by four tie-rods. On the second and third floors is an ornate white terra-cotta facade incorporating the Italian Renaissance detailing... Ornate terra-cotta panels with stylized vine pattern relief are between second and third floor windows. The building has a flat roof with ornate denticulated terra-cotta cornice." Lot: "Beginning at a point 20 feet north of the northwestern corner of North Market Street and West Seventh Street; thence westerly... 117.6 feet; thence northerly along North Shipley Street 21.7 feet... southerly along North Market Street 21.5 feet".

Reynold's Candy Company Building (703 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 + Photos p.1 viewed. 1929 three-story three-bay bearing-wall brick, white terra-cotta Italian Renaissance Market facade, curved cast-metal canopy on tie-rods over recessed central twin doors flanked by wood-frame display windows, sign band + transom, paired central 1/1 windows floors 2-3 (3rd central segmental arch), ornate vine-relief terra-cotta panels between floors, denticulated cornice, flat roof. Shipley (rear) red brick: basement door, tall multi-pane 1st, three 8/8 windows floors 2-3, metal fire escape.
MATCH DECISION (shared-footprint trap): top candidate 405e012d Braunstein's Building (652.5 m2, score 38.8, 14.4 m) REJECTED - it is the even-numbered east-side 704-706 building across Market St. Reynold's lot is 21.5 ft wide x 117.6 ft deep, west side, beginning 20 ft north of NW corner Market/W.7th. Chosen 2b5c0a12 (named Cavanaugh's Restaurant, a later use; score 33.3, dist 6.7 m, 243.4 m2) is 7.0 m frontage x 35.8 m depth west-side between the 701 corner footprint (abf91d3e Dunkin') and the merged 705-707 footprint (33f0b1d7, 525.9 m2) - lot dimensions and street sequence converge. Frame u S->N along Market frontage (62 deg), v into building to Shipley St.; facade v=-17.9, rear v=+17.9. Anchor = chosen footprint ring vertex-mean, unverified.
No procedural generator; explicit dimensions from evidence above.

Identity confidence: confident (reassigned; lot dims + street sequence, later-use name). Chosen GERS 2b5c0a12-8bb8-430a-9900-d9f2f63506f9 v1,
score 33.3, dist 6.7 m, area 243.4 m2,
Overture height None, name "Cavanaugh's Restaurant", evidence ['dist 6.7m'].
NRHP point [-75.54970421999997, 39.742856705000065] (never the anchor).
Anchor = footprint ring vertex-mean (-75.549985075, 39.742906850000004), unverified.
No Mapillary used; NPS photos sufficient. Render checked vs nomination photo(s).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/canopy/bay/chimneys/dormers as documented; lettering not modelled.

Heights: eave 12.2 m, total 12.6 m. 3-story 1929 terra-cotta facade, tall restaurant first floor; eave 12.2/cornice 12.6 m from Photo p.1 proportions; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

Canopy curve approximated flat; sign lettering not modelled; rear fire-escape exact form inferred from text only; anchor unverified.

## Judge reviews

# Judge NJ36 (independent; did not sculpt) — 85000155 Reynold's Candy Company Building

Final scores: 4.0/4.0/3.5/3.5/4.5 = 3.90
Verdict: PASS
Largest discrepancy: Single cream stone wall material wraps the whole block, so the red-brick Shipley rear and brick side walls read as white terra-cotta like the Market facade.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Massing is the documented 3-story, flat-roof, narrow-deep rectangular block (6.8 x 35.8 m) with parapet/cornice. Openings match Section 7 and Photo p.1: display windows flanking recessed twin doors, three bays on floors 2-3 with paired centre windows and segmental-arch centre on the 3rd floor, and three 8/8 windows plus tall first-floor windows and fire escape on the Shipley rear; display windows slightly crowd the door frame. Features present: canopy slab with four tie-rod stubs (flat, not the documented curved cast-metal canopy), sign/transom band, vine-relief panel boxes between floors, denticulated cornice brackets. Materials scored from sculpt.py/glTF palette, not the flat render: stone texture, wall [0.88,0.84,0.76] suits white terra-cotta but is wrong for the red-brick rear; trim cream and dark accent are plausible. Footprint fit is strong: model area and 21.5 ft x 117.6 ft lot dimensions converge on the chosen west-side footprint. Renderer painter-sorting triangles partly cover the narrow facade in the cache render; geometry was checked in sculpt.py and not penalised for that.
Identity: confident — reassigned away from Braunstein's across Market St.; lot dimensions, street sequence and later-use name (Cavanaugh's Restaurant) converge on 703 N. Market St.
