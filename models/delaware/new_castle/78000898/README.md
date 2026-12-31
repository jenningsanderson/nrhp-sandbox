---
nrhp_ref: '78000898'
name: Rumsey Farm
state: delaware
county: new_castle
city: Middletown
address: W of Middletown on DE4
gers_id: 14bb142f-d703-4860-b8be-b902b69b82c6
overture_version: 4
status: finished
lon: -75.74918757142858
lat: 39.44156442857143
eave_height_m: 10.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000898.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000898.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000898
anchor:
  lon: -75.74918757142858
  lat: 39.44156442857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000083dbdac2f3ef52c08d63247b84b84340e3175e49f2ef52c07c60c77f81b84340a376bf0af0ef52c0698d412784b843406ccd565ef2ef52c09c3237df88b84340b35f77baf3ef52c0bb7f2c4487b843408acc5ce0f2ef52c098dd938785b8434083dbdac2f3ef52c08d63247b84b84340
  bbox:
  - -75.749253
  - 39.441452
  - -75.749026
  - 39.441677
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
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

# 78000898 — Rumsey Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

Identity confidence: confident — point-in-footprint, score 90.0, dist 0.0 m, area 255.9 m2 (ML footprint, unnamed; L plan + south facade fit text/photos). Chosen GERS 14bb142f-d703-4860-b8be-b902b69b82c6 v4,
score 90.0, dist 0.0 m, area 255.9 m2,
Overture height 3.349480152130127, name None, evidence ['point-in-footprint', 'dist 0.0m'].
NRHP point [-75.74910422699998, 39.44149222000004] (never the anchor). Anchor = footprint ring
vertex-mean (-75.74918757142858, 39.44156442857143), unverified.

## Evidence

Text: "Rumsey is L-shaped in plan... The roof is relatively flat"; "box cornice protrudes; however, enlarged Georgian dentils compose the bracket course"; "facade is broken by five lights on each floor. Both of the endwalls in the main block have windows flanking the chimneys. The rear wall of the wing has no fenestration"; 6/6 sash floors 1-2, 3/3 third; front porch square Doric columns, rear porch in inner angle, Doric corner pilasters, clapboard. Photos 1-3 viewed.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, cornices, porches,
   chimneys/dormers as documented; lettering not modelled.

Form modelled: Three-story white clapboard main block five-bay south facade, low flat/hip roof, dentil bracket cornice, corner pilasters, small Doric front porch; north wing at east end forming L, rear porch in inner-angle notch, end chimneys, blank rear wing wall.

Heights: eave 10.2 m, total 11.2 m (see sculpt.py
SPEC note for derivation).

## Uncertainties / footprint problems

ML footprint outline simplified to two rectangles; wing height/openings partly inferred from Photo 3. Overture ML height 3.35 m plainly wrong for three stories, unused.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised (candidate re-copied to stage-3 where noted).

## Judge reviews

# Judge — 78000898 Rumsey Farm (NJ12, separate critical judge)

Final scores: 3.5/4.0/3.5/4.0/3.5 = 3.70
Verdict: PASS
Largest discrepancy: The documented side porch is missing, and the low hip roof reads as a heavy dark slab rather than a near-flat roof hidden behind the box cornice.
footprintProblem: none

Identity confidence: confident — point-in-footprint (score 90.0) and the L plan, three-story five-bay south facade and inner-angle rear porch match text/Photos 1–3, despite the unnamed ML footprint.
Justification: Massing/roof 3.5 — three-story main block, low roof and north wing forming the L are correct; wing height is inferred. Openings/bays 4.0 — five lights per floor on the facade, endwall windows flanking chimneys, and blank rear wing wall all follow the text; shutters absent. Features 3.5 — dentil bracket cornice, Doric corner pilasters, small front porch and rear inner-angle porch present; side porch omitted and porch entablatures simplified. Materials/color 4.0 — white clapboard with dark low roof matches photos. Footprint fit 3.5 — ML outline simplified to two rectangles but plan, area and orientation fit; porches project outside it as expected.
