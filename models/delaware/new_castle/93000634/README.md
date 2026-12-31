---
nrhp_ref: '93000634'
name: Newport National Bank
state: delaware
county: new_castle
city: Newport
address: 100 E. Market St.
gers_id: ed32dc58-3a19-46fd-8e11-caba8d385692
overture_version: 2
status: finished
lon: -75.608134075
lat: 39.7136663
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000634.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000634.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000634
anchor:
  lon: -75.608134075
  lat: 39.7136663
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000763579caeae652c0f43faf2e5ddb4340215c5c3eede652c0770a5e995cdb43404bf5ae8bece652c0ec81fba655db43406a2e3718eae652c069b74c3c56db4340763579caeae652c0f43faf2e5ddb4340
  bbox:
  - -75.6082302
  - 39.7135514
  - -75.608038
  - 39.7137812
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 4.0
  - 4.0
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

# 93000634 — Newport National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 byte-equal to candidate (`cmp` verified), pending judge. Status held.

## Evidence (Section 7, quoted)

"five bays wide, three irregular bays deep, 2-1/2 stories in height with a gable roof... principal facade faces north, toward East Market Street... five-bay rectangular main block was built in 1864... lower, two-story service ell... In 1927... rear ell was broadened and extended... central entrance comprising double-leaf glazed doors surmounted by a transom, set within a Classical surround with flanking pilasters supporting a plain frieze and shallow pediment... bold bracketed cornice... pair of arch-headed dormers... on the north slope of the metal-clad roof... pair of chimneys linked by a parapet rises from each gable peak... lower, two-story wing spans the full width of main block on the south, and extends a distance of four bays."

Newport National Bank (100 E. Market St., Newport).
Evidence: NPS Text Sec.7 + Photos p.1 viewed. 1864 five-bay three-irregular-bay-deep 2.5-story brick (running bond) main block, gable metal/tin roof, north principal facade to E. Market, set back behind small lawn at SE corner Market/Marshall. 1927 ground floor: symmetrical three-bay pressed-brick, central double-leaf glazed doors + transom in Classical surround (pilasters, plain frieze, shallow pediment) up short stone steps, flanking near-square tripartite 1/1 sash over panelled spandrels, narrow belt course, 2nd floor five 2/2 sash, bold bracketed cornice returning at corners, pair of arch-headed dormers (2/2) on north roof slope. Gable ends three irregular bays 2/2, pair of chimneys linked by parapet at each peak over double attic window, moulded rakeboard. Lower two-story rear (south) wing full width, four bays deep (1927, incorporating original service ell), boxed cornice, two-story covered porch with brick columns + balustrade at its north gable end. Noncontributing garage SE not modelled.
MATCH: top candidate ed32dc58 named 'Newport National Bank', score 60.7, dist 4.3 m, 311.0 m2, 13.0 m wide x 23.7 m deep = main block + rear wing. Frame u E->W along north facade (189 deg), v south into building; facade v=-11.86, main/wing junction v=-0.4, rear v=+11.86. Anchor = footprint ring vertex-mean, unverified.
No procedural generator; explicit dimensions from evidence above.

Identity confidence: confident (exact name). Chosen GERS ed32dc58-3a19-46fd-8e11-caba8d385692 v2,
score 60.7, dist 4.3 m, area 311.0 m2,
Overture height 4.901313304901123, name 'Newport National Bank', evidence ['dist 4.3m', "name-sim 1.00 'Newport National Bank'"].
NRHP point [-75.60827400899996, 39.71373078400006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.608134075, 39.7136663), unverified.
No Mapillary used; NPS photos sufficient. Render checked vs nomination photo(s).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/canopy/bay/chimneys/dormers as documented; lettering not modelled.

Heights: eave 7.2 m, total 10.4 m. 2.5-story main block eave 7.2/ridge 10.0, gable-peak chimneys to 10.4 m from Photo p.1; Overture ML height 4.90 m is below eave, not used. Rear wing 2-story eave 6.2.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

Wing roof form (N-S gable) and porch placement at main/wing junction inferred from text; dormer arch approximated; garage (noncontributing) omitted; anchor unverified.

## Judge reviews

# Judge NJ36 (independent; did not sculpt) — 93000634 Newport National Bank

Final scores: 4.5/4.0/4.0/4.0/4.5 = 4.20
Verdict: PASS
Largest discrepancy: The two-story covered porch at the wing junction is embedded inside the solid wing volume, so it is invisible in the model.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Massing matches Section 7 and Photo p.1 well: 2.5-story five-bay main block with metal gable roof, arch dormers on the north slope and paired parapet-linked chimneys at each gable peak, plus the lower full-width two-story rear wing with its own gable and boxed cornice. Openings match the principal facade: central double-leaf door, flanking tripartite ground windows over panelled spandrels, five 2/2 windows on the second floor; gable-end and wing bays are regularised where the nomination says irregular/altered, and the attic double window is a single wide opening. Features present: stone steps, Classical pilasters/frieze/shallow pediment, belt course, bold bracketed cornice; moulded rakeboard absent and the porch hidden (above). Materials scored from sculpt.py/glTF palette, not the flat render: brick texture, wall [0.52,0.33,0.26] suits the running-bond brick, roof [0.42,0.44,0.46] suits the metal roof, cream trim is close to the white painted woodwork. Footprint fit is strong: 13.0 x 23.7 m model against the 311.0 m2 exact-name footprint, main block plus wing.
Identity: confident — exact name match, 100 E. Market St., Newport; noncontributing garage correctly not modelled.
