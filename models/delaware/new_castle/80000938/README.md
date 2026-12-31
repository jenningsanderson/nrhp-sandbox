---
nrhp_ref: '80000938'
name: Rodney Court
state: delaware
county: new_castle
city: Wilmington
address: 1100 Pennsylvania Ave.
gers_id: 7b1e7317-7112-4720-b8ad-fb36aae7591f
overture_version: 2
status: finished
lon: -75.5571552909091
lat: 39.75234821818182
eave_height_m: 18.5
total_height_m: 20.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000938.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000938.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000938
anchor:
  lon: -75.5571552909091
  lat: 39.75234821818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000d8bedb17abe352c0b63176c24be04340c0064488abe352c03944dc9c4ae04340f35a09dda5e352c0be068e1546e04340644799c3a4e352c052e8065449e043400333f0eda7e352c0b63176c24be04340f8e3f6cba7e352c0e5c97f924ce043409e3cd11aa8e352c0cc2555db4de04340eb7a585ea8e352c085e920544ee043403430f2b2a6e352c0d6d5d3fd52e0434086f766e5a8e352c075f574bf54e043405b1025b5abe352c0d9637d5e4ce04340d8bedb17abe352c0b63176c24be04340
  bbox:
  - -75.5573552
  - 39.7521388
  - -75.5569314
  - 39.7525863
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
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

# 80000938 — Rodney Court

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, status held pending judge.

## Evidence

"six-story L-shaped apartment building"; "Light-colored tapestry bricks set in common bond"; "Fenestra steel casement multi-paned windows"; "Cast-stone trimmings highlight the central bay section above the marquise"; "elaborate cast-stone classically-styled parapet flanked by large cement urns"; "scalloped marquise with an amber-colored textured-glass awning"; penthouse (former social hall) on flat roof. Photos pp.1-10 viewed: L-plan, ornate central bay in inner corner, regular casement bays, marquee entrance.

## Match decision

Top candidate accepted: exact name, point-in-footprint, score 115. L footprint with chamfered inner corner matches text/photos exactly. Chosen GERS 7b1e7317-7112-4720-b8ad-fb36aae7591f v2, score 115.0, dist 0.0 m, area 778.2 m2, Overture height 12.318330764770508, name 'Rodney Court', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Rodney Court'"]. NRHP point [-75.55713487299994, 39.75246217500006] (never the anchor). Anchor = footprint ring vertex-mean (-75.5571552909091, 39.75234821818182), unverified. No Mapillary used; NPS photos sufficient.

Identity confidence: confident (exact/near-exact Overture name + footprint form agreement) unless footprint problem noted above.

## Model / stages / heights

Form modelled: L-plan prism from footprint outline, six floors of casement bays on inner and outer faces, central entrance bay on chamfered inner corner with marquee, cast-stone bands, parapet with urns, rooftop penthouse set back.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, chimneys/dormers/porches as documented; lettering not modelled.

Heights: Six stories: eave/parapet 18.5 m, central-bay parapet 20.4 m (Overture height 12.32 m is well below six stories, not used).
Uncertainties: Penthouse footprint/size inferred from photos; rear bay rhythm follows front; urns simplified to cylinders. Unseen elevations follow the documented bay rhythm.

## Judge reviews

# Judge review — 80000938 (NJ17, separate critical judge)

Final scores: 3.5/4.0/3.5/4.0/4.5 = 3.9
Verdict: PASS
Largest discrepancy: Two oversized windowless penthouse blocks replace the single rooftop social-hall penthouse.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-NC16; wall material has no baseColorFactor (texture only), so texture average colour was checked against the sculpt WALL palette, with roof/trim/accent baseColorFactors as noted.

Identity: confident — exact Overture name 'Rodney Court', point-in-footprint, and the chamfered-inner-corner L plan matches nomination/photos. Massing/openings: six-storey L prism with regular casement bays on inner and outer faces and central chamfer bay/marquee read correctly; deducted for the doubled penthouse mass, solid-box central parapet with four cylinder urns (text: parapet flanked by urns), and axis-aligned dark marquee instead of scalloped amber-glass marquise. Materials: WALL brick texture averages ~(0.71,0.61,0.50) for light tapestry brick, cream cast-stone trim baseColor (0.88,0.83,0.72), dark flat roof — palette sound. Footprint fit strong; rear bay rhythm assumed.
