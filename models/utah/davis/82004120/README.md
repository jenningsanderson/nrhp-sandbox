---
nrhp_ref: 82004120
name: Barnes, John George Moroni, House
state: utah
county: davis
city: Kaysville
address: 42 W. Center St.
gers_id: 684f091b-7963-46b8-988b-ade1cd85fff8
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.9396084
lat: 41.03516355
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004120
anchor:
  lon: -111.9396084
  lat: 41.03516355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cb7ad6da20fc5bc049731a587d8444406c729deb20fc5bc0b7ce64a483844440186e0a7522fc5bc052932a9b8384444030b0d87022fc5bc082efece18184444035c6980524fc5bc01db4b2d881844440052bf3fb23fc5bc066ce44227e8444401efd2fd722fc5bc00dcbfa287e8444402a1e17d522fc5bc025f95b4c7d844440cb7ad6da20fc5bc049731a587d844440
  bbox:
  - -111.9396986
  - 41.0350738
  - -111.9395053
  - 41.0352674
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004120 — Barnes, John George Moroni, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1884/1896 William Allen 2-story brick multi-hip+gable, irregular massing 2 sections; tower projects furthest on north facade: 3-part bay, rounded bellcast roof, windows both floors each section, 3 brick stringcourses, gable dormer on tower ogee bargeboard + round-arch window; recessed hip sections behind tower (entrance doors both floors, broad rounded-arch screened opening + canopy), third section 2 sash/floor, massive brick porch 1920s, west 2 windows/floor, east beveled corner, rear complex sleeping porch/extensions, 7 chimneys, asbestos shingles. Photos p.1 viewed (north facade, tower+porch).

## Match decision

Point-in-footprint score 90, 0.0 m, 276 m2 L-trace; accepted. Chosen GERS 684f091b-7963-46b8-988b-ade1cd85fff8, score 90.0, dist 0.0 m,
area 275.6 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.9396084, 41.03516355), never the NRHP
point [-111.93963273299994, 41.03516927600003]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 6.8 m, total 11.2 m. Eave 6.8/hip 9.6 m, tower bellcast cone 11.2 m, photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004120.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004120.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004120


- Overture 2026-12-16.0 footprint 684f091b-7963-46b8-988b-ade1cd85fff8 (embedded FOOTPRINTS + WKB in sculpt.py)

## Judge reviews

# Judge — 82004120 Barnes, John George Moroni, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Massive 1920s brick porch reads as small canopy and tower gable dormer/ogee bargeboard is weak.
footprintProblem: none
Fix instructions: Build full brick porch mass, restore tower dormer with round-arch window and stringcourses; keep bellcast tower and section rhythm.
Regression check: Windows dense regular; chimneys grounded; porch undersized not solid; silhouette tower/sections correct; overlaps at recessed sections.
