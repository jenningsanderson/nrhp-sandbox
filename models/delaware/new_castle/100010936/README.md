---
nrhp_ref: '100010936'
name: Compton Park Apartments
state: delaware
county: new_castle
city: Wilmington
address: 610-650 N. Walnut Street
gers_id: 0ebcf858-5db9-4bc7-82ce-4195fc906ba1
overture_version: 1
status: finished
lon: -75.54662932
lat: 39.74094926
eave_height_m: 9.6
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010936.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010936.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010936
anchor:
  lon: -75.54662932
  lat: 39.74094926
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b01c2103f9e252c05010864bd8de43404a062571fbe252c09c5fde2ddade4340972da3a2fbe252c0de68119bd9de43409d8eb6e0fbe252c0b41776bdd9de4340671c3405fce252c07fd6a13fd9de43405b40683dfce252c09d4b7155d9de4340cc3a2d89fde252c0275591c0d5de434031314c5cfde252c0d4282499d5de434090c3bbb7fde252c0704f464bd4de4340bbaafde7fae252c0179aeb34d2de4340b01c2103f9e252c05010864bd8de4340
  bbox:
  - -75.5467357
  - 39.74079
  - -75.5464485
  - 39.7410333
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010936 — Compton Park Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate (geometry identical;
2-byte slug difference), pending judge. Status held pending independent judge.

## Evidence

NPS PDFs placeholder; Delaware SHPO form read (https://history.delaware.gov/wp-content/uploads/sites/179/2024/07/Compton-Park-Apartments-Nomination_SRB-Review-1.pdf), Section 7 + Photos 1-2, 15-16 viewed (650 N. Walnut). Quoted: "five three-story brick and stucco buildings"; "long elevations...seven bays wide and are symmetrical"; center entrance, flanking "deeply recessed patios...and balconies with simple painted black metal railings" in stucco frames, outer window stacks "framed by brick fins...extend...slightly above the roofline"; Type B (620/630/650) elongated Type A. Other four contributing buildings have separate GERS footprints, NOT modelled here. No Mapillary used.

## Match decision

Top candidate chosen (score 90 >= 34): GERS 0ebcf858-5db9-4bc7-82ce-4195fc906ba1 v1,
dist 0.0 m, area 384.4 m2, Overture height None, floors 3,
name None, evidence ['point-in-footprint', 'dist 0.0m']. Identity confidence: confident for this building — point-in-footprint, floors=3, northernmost = 650 N. Walnut.
NRHP point [-75.54657799999995, 39.74080800000007] (never the anchor). Anchor = footprint ring
vertex-mean (-75.54662932, 39.74094926), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos/log.
3. Materials/refinement: palette/texture, trim, signature features.

Form modelled: One Type B 3-story brick block: center entrances both long faces on steps, stucco-framed balcony bays with slabs/rails/sliding doors, outer window stacks with stucco spandrels + brick fins above roofline, stucco bulkheads/bands, flat parapet roof, W-end paired windows.
Heights: eave 9.6 m, total 9.9 m (see sculpt.py height note).
Render checked with pipeline/render_gltf_png.py; obvious errors fixed
(Parker glass-front/sign cone, St. Nicholas porch steps). Isometric renderer
triangulation shading artifacts remain on large wall planes.

## Uncertainties / footprint problems

ML outline notches on NE side (balcony/fin noise); model rectangular inside outline. Complex-level: 4 of 5 contributing buildings unmodelled under this ref. Anchor unverified.
Which long face is 'north' entrance vs south both modelled per text (ten entrances); exact bay spacing inferred from 22.5 m length.

## Stage 5 fix (judge HELD, largest discrepancy)

Recessed patio/balcony bays were flattened onto a flat wall. Massing is now
segmented: full-depth outer window towers + centre bay, with balcony-bay cores
set back 1.7 m from both long faces, so the recesses, stucco cheeks/back walls
and soffits read as real light-and-shadow loggias (Photos 15-16). Sliding doors
moved onto the recessed back walls; balcony slabs span the recess depth with
railings at the outer plane; ground patio slabs added. Related judge items:
brick fins widened/deepened, entrance stair railings added, roof/parapet cap
thinned and lightened. Bay rhythm, window regularity and overall silhouette
unchanged. Render checked vs Photos 15-16: recessed bays, rails and fins read
correctly (renderer triangulation shading artifacts on large planes remain).

## Judge reviews

# Judge review — 100010936 Compton Park Apartments (NJ3, separate critical judge, did not sculpt)

Final scores: 3.0/3.5/3.5/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: The deeply recessed patio/balcony bays of Photos 15-16 are modelled as a flat wall with protruding slabs and applied stucco frames, losing the building's main light-and-shadow massing.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident for this building — point-in-footprint, Overture floors=3, northernmost building = 650 N. Walnut (Type B); the other four contributing buildings have separate GERS footprints and are unmodelled under this ref, so the complex is only partly represented.

Justification: Delaware SHPO nomination Section 7 and Photos 15-16 (650 N. Walnut) checked in cache-NC3 (NPS PDFs are placeholders); candidate rendered to judge-scratch-NJ3/100010936.png and viewed. Massing 3.0: 3-story flat-parapet Type B block is right, but recessed balcony bays and projecting outer brick window towers/fins are flattened into one rectangular slab with a heavy dark roof cap. Openings 3.5: symmetrical 7-bay long elevations, centre entrances on both faces, balcony sliding doors on three floors, outer window stacks and W-end paired windows match the text/photos and are regular. Features 3.5: stucco balcony frames, slabs/rails, stucco spandrels, brick fins above the roofline, bulkheads and entrance steps present; fins are thin/low versus the photos and entrance railings are absent. Materials 3.5: brick-and-stucco palette with black railings is correct in spec (renderer ignores wall texture); roof/parapet reads too dark and thick. Footprint 3.5: rectangle inside the notched ML outline is a fair read of balcony/fin noise; partial-complex coverage noted above is the larger caveat.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/4.0/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Outer bedroom window bays sit flush between projecting fins rather than set well behind the three central bays as the nomination text describes, and the flat roof still reads as a broad grey lid over the recesses.
footprintProblem: none
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 cddc5304ba5e1d7ed97ac3a741c4a205), rendered to judge-scratch-NR2/100010936.png and compared with SHPO Photos 15-16 (650 N. Walnut) and Section 7 in cache-NC3. The stage-5 fix addressed the prior largest discrepancy: balcony/patio bays are now genuinely recessed 1.7 m loggias with stucco cheeks/back walls, slabs and black railings at the outer plane, sliding doors on the recessed back walls, widened brick fins rising above the roofline, and entrance stair railings added. Massing 3.5: 3-story flat-parapet Type B block with segmented recesses now matches the light-and-shadow composition, docked for flush outer bays and heavy roof cap. Openings 3.5: symmetrical 7-bay long elevations, centre entrances both faces, regular sliding-door and outer window stacks, W-end paired windows; centre stucco band is oversized/blank versus the photos. Features 4.0: fins, stucco spandrels/bulkheads, balcony rails, steps and stair rails all present and regular, no complexity without evidence and no silhouette regression. Materials 3.5: brick/stucco/black-rail palette correct; roof grey still darker/heavier than the light coping in the photos (renderer ignores brick texture). Footprint 3.5: rectangle inside the notched ML outline is a fair read; only this one (northernmost, 650 N. Walnut) of five contributing buildings is modelled under this ref, the other four having separate GERS footprints. Identity confidence: confident for this building (point-in-footprint, Overture floors=3, northernmost = 650 N. Walnut Type B).
