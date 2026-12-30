---
nrhp_ref: '87000780'
name: US Post Office--Greybull Main
state: wyoming
county: Big Horn
city: Greybull
address: 401 Greybull Ave.
gers_id: ba2d4a73-1680-4bee-a4c7-d9e3f37d8d1f
status: finished
lon: -108.05290482
lat: 44.48860998
eave_height_m: 5.8
total_height_m: 6.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000780.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000780.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000780
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.05290482
  lat: 44.48860998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000000a0044b060035bc09a208f858d3e46403eedf0d764035bc08e16b1998d3e46408be65ce564035bc0085ff305883e464022591bbe60035bc07fa9faf0873e46400a0044b060035bc09a208f858d3e4640
  bbox:
  - -108.0530332
  - 44.4885236
  - -108.0527764
  - 44.4886963
publishable: true
held_reason: null
---

# 87000780 - US Post Office--Greybull Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (all 200,
no 429), Section 7 read, photos viewed; Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: buff-brick post office (1939) on raised concrete basement; symmetrical five-bay flat-arched front (north), centered slightly recessed entry, double doors, nine-light transom fronted by ornate brass grille with low-relief eagle; granite steps/landing flanked by square limestone buttresses with free-standing torch-motif lanterns; identical triple-hung 6-light window bays over plain limestone panels; plain limestone frieze + slightly projecting molded cornice; flat built-up tar roof.
- Photos viewed: front north + east side three-quarter (UNITED STATES POST OFFICE frieze lettering, eagle transom, buttresses/steps, east side tall + narrow windows, basement windows).

## Match decision

Top candidate `ba2d4a73` accepted: Overture name 'United States Post Office', point-in-footprint, score 103.2, 20.14 x 18.82 m, Overture height 5.78 m matching modelled eave. Steps/buttresses/lanterns project north of footprint front edge as built. Anchor unverified.

## Stages

1. Massing: flat-roof block on raised basement to footprint.
2. Openings/features: 5 front bays (4 window bays + recessed entry/eagle transom), granite steps, buttresses + torch lanterns, side tall/narrow windows, basement windows, generic rear openings.
3. Materials/refinement: concrete basement/water table, limestone frieze + lettering ticks, molded cornice cap. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Buff brick, limestone trim/frieze, dark flat roof, brass-toned eagle grille. Eave 5.8 m, cornice cap 6.05 m.

## Gaps

- West/rear elevations mirror east/generic (not photographed in viewed photos).
- Eagle as medallion, lettering as relief ticks.

## Judge reviews

# Judge — 87000780 US Post Office--Greybull Main (stage 3)

Independent judge, not the sculptor. Judged against nomination Section 7
(buff-brick post office on raised concrete basement, symmetrical five-bay
flat-arched north front, centered slightly recessed entry with double
doors and nine-light transom fronted by ornate brass grille with
low-relief eagle, granite steps/landing flanked by square limestone
buttresses with free-standing torch-motif lanterns, identical triple-hung
6-light window bays over plain limestone panels, plain limestone frieze,
projecting molded cornice, flat built-up tar roof) and photos
ph-1/ph-3/ph-5. Triangulation/panel seams in renders discounted as render
artifacts, not geometry. Pass bar: mean ≥3.5, no category <3, footprint ≥3.

| Category | Score |
|---|---|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 4.0 |
| **Mean** | **3.6** |

Verdict: PASS

Identity flag: none — named Overture footprint, point-in, 20.14×18.82 m,
modelled eave matches Overture height; steps/buttresses project north of
the front edge as built. Anchor unverified (routine). Note the supplied
render.png shows rear/side; front was verified from geometry/multi-view.

## Largest discrepancy

The entry feature group — the building's identity — is the weakest part:
the brass eagle grille is a dark disc in roof material over the transom,
not a brass-toned grille with a centered eagle, and the torch lanterns on
their buttresses rise to 3.05 m, roughly a metre taller and thinner than
the squat lanterns in ph-1. A viewer reads "flat-roof buff block with
five bays" correctly, but not Greybull's eagle transom and torch
buttresses.

Other findings: five-bay rhythm and bay positions match ph-1 well;
window-over-limestone-panel bays, recessed entry, frieze with lettering
ticks, cornice cap, raised basement with windows, and flat roof are all
correct in kind. Deductions: triple-hung 6-light sash (18 lights/bay) are
plain dark panes with no muntin division; west elevation mirrors east and
rear openings/loading door are generic/unevidenced; limestone frieze and
basement bands run uniformly around all elevations; lettering is ticks.

## Fixes

1. Rework the transom grille: brass-toned frame/bars with a centered
   eagle relief medallion in brass, nine-light division behind it.
2. Lower and thicken the torch lanterns to photographed proportions on
   their limestone buttresses; check step/landing width against ph-1.
3. Add triple-hung muntin division to the four front window bays (and
   side tall windows) while keeping panes regular.
4. Verify west/rear elevations from imagery or label them generic in the
   README; do not present invented rear loading door as evidenced.
