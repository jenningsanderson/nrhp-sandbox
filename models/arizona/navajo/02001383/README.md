---
nrhp_ref: 02001383
name: Hubbell, Lorenzo, Trading Post and Warehouse
state: arizona
county: navajo
city: Winslow
address: 523 W. Second St.
gers_id: 52866568-ccf0-4b37-a698-965ad23dbbba
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned: exact-name candidate 183m from NRHP point,
  nearer unnamed rejected'
lon: -110.7032378
lat: 35.02508853
eave_height_m: 5.2
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001383
sculpt: sculpt.py
anchor:
  lon: -110.7032378
  lat: 35.02508853
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002ab05b5fffac5bc00740811c3983414058b55a1602ad5bc0befd14223b834140a477e05204ad5bc004818417338341407672e19b01ad5bc0b7031a11318341402ab05b5fffac5bc00740811c39834140
  bbox:
  - -110.7033889
  - 35.0249349
  - -110.7030867
  - 35.0252421
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity reassigned: exact-name candidate 183m from
    NRHP point, nearer unnamed rejected'
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001383 — Hubbell, Lorenzo, Trading Post and Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

One-story 50x99ft red-brick trading post/warehouse, north front stepped parapet, central entry, large fixed display window + double-hung windows, moderately sloped gable roof asbestos shingles/clay ridge, sandstone foundation, one brick chimney, large sliding warehouse doors, c.1944 vault NW corner. Photo 1 viewed (signage not lettered).

## Match decision

Chosen GERS `52866568-ccf0-4b37-a698-965ad23dbbba` v2, score 20.2, dist 183.2 m,
area 494.8 m², sources OpenStreetMap, Microsoft ML Buildings. Named candidate 'Lorenzo Hubbell Trading Post and Warehouse' score20.2 dist183.2m area494.8 (15x30m fits 50x99ft); nearer unnamed footprints rejected by exact-name+size convergence; NRHP point offset flagged.
Anchor = footprint ring vertex-mean (-110.7032378, 35.02508853), never the NRHP point
(-110.70394913299998, 35.02679632300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.6×30.0 m frame (u at -24.8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): stepped parapet rebuilt in three steps rising to 9.3 m (towering over the north front as photographed), sign band moved onto the parapet face; total_height_m updated to 9.3 (roof ridge stays 7.6 m). Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 5.2 m / total 7.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 02001383 Hubbell, Lorenzo, Trading Post and Warehouse

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: stepped sign parapet is far too low/small versus the photo, where it towers above the north front; identity also rests on exact-name reassignment 183 m from the NRHP point
footprintProblem: none

## Critique
Long one-story 50x99 ft red-brick block, gable roof, central entry, large display window, side windows, warehouse door, chimney and steps are present. Eave height makes it read taller than one story, side fenestration is sparse/invented-regular, the c.1944 NW vault is missing, and the parapet/sign band barely rises above the roof unlike the dominant stepped, lettered parapet in the photo (lettering itself need not be modelled). Footprint size/name convergence is defensible but the 183 m point offset keeps identity held.

## Regression / detail check
Openings regular, no overlap; silhouette parapet step present but underscaled; chimney present, no dormers expected.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: stepped sign parapet, though raised to 9.3 m, still reads small at the far north front versus the towering lettered parapet in the photo; identity rests on exact-name reassignment 183 m from NRHP point and NW vault is missing
footprintProblem: none

### Critique
Long red-brick block, gable roof, display/double-hung windows, warehouse door and chimney present; parapet improved but front composition remains understated in render.

### Regression / detail check
No regression; openings on walls and regular, chimney present, sign band unlettered (acceptable), dormers none expected.
