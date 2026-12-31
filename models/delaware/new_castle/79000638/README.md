---
nrhp_ref: '79000638'
name: U.S. Post Office, Courthouse, and Customhouse
state: delaware
county: new_castle
city: Wilmington
address: 11th and Market Sts.
gers_id: b0243563-99bd-4a83-b0cf-b8482b7afed0
overture_version: 3
status: finished
lon: -75.5464454
lat: 39.7467004
eave_height_m: 11.0
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000638
anchor:
  lon: -75.5464454
  lat: 39.7467004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000073adac23fde252c09764d30094df4340f1a95269fae252c098a7cefe9bdf43403eb48f15fce252c0628ed4319ddf43402f8100be00e352c0288d87ad8fdf434022b028dbf6e252c043bf5bc587df4340c09d9f3df2e252c07ec0a84995df43403ce75dabf3e252c05ab67b5e96df43407c574e8cf6e252c0224619bb8edf434073adac23fde252c09764d30094df4340
  bbox:
  - -75.5469203
  - 39.7463309
  - -75.5460352
  - 39.7469847
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000638 — U.S. Post Office, Courthouse, and Customhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf` (massing / openings / materials);
stage-3 = candidate (byte-identical copy), status held pending judge.
No Mapillary used; NPS nomination photos sufficient.

## Match decision

Identity confidence: confident after reassignment — chosen candidate name 'Wilmington Post Office, Courthouse and Customs House' (name-sim 0.84), U-plan court footprint matches Photos 9-14. Chosen GERS b0243563-99bd-4a83-b0cf-b8482b7afed0 v3,
score 51.8, dist 9.2 m, area 1835.9 m2,
Overture height 25.01239776611328, name 'Wilmington Post Office, Courthouse and Customs House', evidence ['dist 9.2m', "name-sim 0.84 'Wilmington Post Office, Courthouse and Customs House'"].
NRHP point [-75.54634939199997, 39.74665692700006] (never the anchor). Anchor = footprint ring
vertex-mean (-75.5464454, 39.7467004), unverified.

## Evidence

Sec.7: "The first and second stories forming the main-block of the building are approximately the same height as the Library. The third floor is contained in a clear story emerging from the primary mass of the building and set back... three-story cut stone structure... neo-classical design... six large stone pillars across the main entrance flanked by bronze lights on each side of the front entrance steps up from Eleventh Street... Exterior walls of the court are in cream-colored brick." Photos 9-14 exterior.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys/dormers/portico features as documented; lettering not modelled.

Form modelled: U-plan cut-stone main block (south bar + King/Market wings around open court), two tall stories with pilastered south facade, six-pillar entrance portico with steps and bronze light posts, set-back third clerestory story, belt course/rusticated base, rear loading-dock canopy in court.
Heights: eave 11.0 m, total 15.2 m (see sculpt.py
height note). Rendered with pipeline/render_gltf_png.py and viewed;
dormer/cross-gable placement fixed after render check, stage-3 re-saved
= candidate.

## Uncertainties

MATCH REASSIGNED: top candidate 2cd6894c (score 90, point-in-footprint) is the 12-story 'Wilmington Trust Headquarters', wrong building — rejected on name/height; NRHP point falls in that tower footprint, chosen building is 9.2 m away. Clerestory bay rhythm and court openings inferred from photos. Overture height 25.0 m not used. Anchor unverified.

## Judge reviews

# Judge NJ16 — 79000638 (separate critical judge, did not sculpt)

Final scores: 4.0/3.5/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: Set-back clerestory third storey is a blank-sided slab with windows only on the south face, and cream-brick court walls are not differentiated.
footprintProblem: none

Identity: confident after reassignment — chosen footprint carries the historic post-office/courthouse name and U-plan court matching Photos 9-14; rejected point-in-footprint candidate is the Wilmington Trust tower, correctly excluded.
Justification: U-plan south bar with King/Market wings, two tall storeys, main cornice and set-back third storey give correct neoclassical massing; thirteen regular south bays, pilasters, tall two-storey windows and side/court openings plausible, clerestory rhythm inferred; six-pillar entrance portico with entablature, steps and bronze-light posts present, loading-dock canopy placed in court rather than clearly at rear; WALL ashlar [0.80,0.76,0.68] apt for cut stone, dark roof plausible, court brick missing; footprint-rooted U fits well. Regularity good.
