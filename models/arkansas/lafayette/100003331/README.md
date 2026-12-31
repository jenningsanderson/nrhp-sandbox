---
nrhp_ref: '100003331'
name: Gulf Oil Company Filling Station
state: arkansas
county: lafayette
city: Stamps
address: 131 Main St.
gers_id: 0190812c-48f0-4e17-afde-c374e239a046
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.50018321
lat: 33.36251418
eave_height_m: 3.6
total_height_m: 4.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003331
sculpt: sculpt.py
anchor:
  lon: -93.50018321
  lat: 33.36251418
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000046ff1543036057c048d1b99168ae40409f8c96a8036057c0708cae1c6bae40405d97d013056057c023dbf97e6aae40408100be80036057c08d26176360ae4040dbf236db016057c0e00acd1a61ae4040bdbfe6c1026057c048a9dfe066ae4040b87878cf016057c08af4914a67ae40402315c616026057c065d0bf1369ae404046ff1543036057c048d1b99168ae4040
  bbox:
  - -93.5003099
  - 33.3623165
  - -93.5001105
  - 33.3626438
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 2678b1e5-7222-416c-bdad-dc553b07aa6d
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003331 — Gulf Oil Company Filling Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge Scores: 3/3/3/2/3 = 2.8, Verdict: HELD, footprintProblem: merged;
stage-5 fix done, awaiting independent re-judge (no final scores claimed).

## Evidence (Section 7 read; photos in Text PDF viewed; Photos PDF not digitized)

Section 7 pp.4-6 read; colour photos embedded in the Text PDF viewed (front/SE
and front elevations). Photos PDF endpoint returns a ~2 KB placeholder PNG
(not digitized), so no separate Photos PDF exists. c.1930 one-story
white-painted brick station, flat roof/parapet, blue/white/orange Gulf colours;
southern office with central 15-light door flanked by plate glass under a large
canopy on two brick columns (dentiled cornice, stuccoed parapet), northern
two-bay service addition with roll-up doors and matching cornice/parapet;
SE pair of 9/1 windows + ladies door, rear men's door/windows, NW two 2/2
windows. Later metal shed/canopy south of office is a separate structure.

## Match decision

Chosen GERS `0190812c-48f0-4e17-afde-c374e239a046` v4, score 90.0, dist 0.0 m
(point-in-footprint), area 362.8 m², margin 60.2 over next candidate,
sources Microsoft ML Buildings. Identity confident, but footprint is
**merged**: the polygon also contains the southern metal shed (model u
0.3..20.4); only the station (service u-14.8..-5.9, office u-5.9..0.3,
canopy to v6.9 in the sculpt frame, u at -75.3° SSE, front +v NE) is modelled.
Anchor = footprint ring vertex-mean (-93.50018321, 33.36251418), never
the NRHP point (-93.500255994, 33.36255743).

## Model / stages / palette / heights

1. Massing: service + office blocks rooted in footprint axes, flat tar roofs,
   canopy slab on two brick columns.
2. Openings: two bay doors, office door + plate glass, SE/NW/rear windows
   and restroom doors per Section 7.
3. Refinement: orange parapets, dentiled-cornice bands, column caps, blue base.
4. Judge gate (stage 3): HELD 2.8; largest discrepancy — flat tar roof
   rendered saturated Gulf navy.
5. Fix: accent desaturated to dark slate-grey tar (0.23,0.24,0.26) so roofs
   read tar, not navy — the 4-material palette (wall/roof-orange/trim/
   accent) has no separate tar + navy slots, so blue survives only as the
   dark base/glass/door tone; orange weathered; white sectional bay doors
   with 12-light (4x3) upper grids and sectional joints; canopy parapet
   front 4.55->4.30 m and returns 4.55->4.05 m; rear + SE parapets added;
   wall baseColorFactor (light texture) so white brick renders white.
   Regression check vs stage 3: openings/bay rhythm unchanged, no new
   features invented; signage and rear shed addition still absent.

Palette white brick / weathered Gulf orange parapet / dark slate tar accent. Heights eave
3.6 m, total 4.75 m from photo proportion (no measured heights; Overture
3.09 m is below parapet, unused). Gaps: small shed-roofed rear addition at the
office/service junction and signage lettering not modelled; rear/SE openings
follow Section 7 text. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 100003331 Gulf Oil Company Filling Station

Scores: 3/3/3/2/3 = 2.8
Verdict: HELD
Largest discrepancy: The flat tar roof is rendered in saturated Gulf navy (accent material), dominating the aerial view; the nomination lists tar roofing and blue only as a corporate accent/base colour, so the roof should be dark grey/black tar, not blue.
footprintProblem: merged

Independent judge (did not sculpt). Evidence: nomination Section 7 (pp.4-6) and colour photos embedded in the Text PDF in cache-ar1-0 (front/SE and front elevations; Photos PDF not digitized), README/sculpt.py, and candidate render. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3 — not met.

- Massing/roof (3): Correct one-story office + northern two-bay service block + projecting pump canopy on two brick columns, flat roof behind parapet. But the canopy parapet returns run the full depth at ~1.0 m above the slab, forming an enclosed orange tray taller than the faded stuccoed parapet band in the photos, and parapet is missing on rear/SE edges.
- Openings/bays (3): Counts/placement follow Section 7 — central office door flanked by plate glass, two service bays, SE 9/1 pair + ladies door, NW 2/2 pair, rear men's door/windows. However the roll-up bay doors read as dark glass windows, not the white sectional doors with 12-light upper grids in the front photo, and the 15-light office door is generic.
- Features (3): Canopy columns with caps, dentiled-cornice bands and orange parapets are present and identifiable. No Gulf signage lettering, no small shed-roofed rear addition at the office/service junction (both acknowledged gaps); canopy parapet over-height noted above.
- Materials/color (2): White-painted brick, Gulf orange parapet and blue base are the right palette in code, but walls render pale tan and, decisively, the large flat roof uses the navy accent — in the photos/nomination the roof is tar and blue is only trim/base. Orange is also more saturated than the weathered parapet, though the service parapet is bright orange in the front photo.
- Footprint fit (3): Score-90 point-in-footprint match with large margin, identity confident, but the Overture polygon is merged with the later southern metal shed/canopy; only the station portion is modelled, correctly excluding the shed. Trimmed portion aligns with the documented building, hence 3 rather than lower.

Regression/detail check: Window regularity is correct per elevation (SE pair, NW pair, plate-glass pair) with no invented regular grid; silhouette details checked — brick canopy piers (not posts), flat parapet roof (no hip/gable), no chimney/dormer/spire invented, signage absent rather than fabricated. Fix priority: recolour roof slabs to dark tar grey (separate from blue accent), make bay doors white sectional, lower canopy parapet returns.

## Final re-judge (stage 5, independent — did not sculpt)

Final scores: 4/4/3/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Uniform saturated orange parapet now rings all elevations (including rear/SE), whereas the photos show a faded stuccoed canopy parapet with bright orange mainly on the service front, and the Gulf blue survives only as a dark slate base/glass tone rather than blue.
footprintProblem: merged

Evidence: nomination Section 7 and colour photos in cache-ar1-0 (g100-24/25), README/sculpt.py, and a fresh render of the stage-5 candidate (render5-100003331.png). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3 — not met (mean 3.4).

- Massing/roof (4): Stage-5 fixes verified — canopy front parapet lowered to 4.30 m and returns to 4.05 m, rear/SE parapets added; one-story office + northern two-bay service block + projecting canopy on two brick columns, flat roof behind parapet, all read correctly. Canopy returns still form a shallow tray and column caps are small orange pyramids rather than brick pier caps.
- Openings/bays (4): Bay doors are now white sectional doors with 12-light (4x3) upper grids and sectional joints, matching the front photo and Section 7; central office door flanked by plate glass, SE 9/1 pair + ladies door, NW 2/2 pair, and rear men's door/windows unchanged and correct in count/rhythm.
- Features (3): Canopy columns, dentiled-cornice bands and parapets identifiable; still no Gulf signage lettering, no soldier-course column patterning, and no small shed-roofed rear addition at the office/service junction.
- Materials/color (3): Decisive stage-3 defect fixed — flat roof now renders dark slate tar, not Gulf navy, and white-painted brick renders white. But orange is uniform/saturated on every parapet (faded on the canopy in photos) and blue is effectively lost to the slate accent.
- Footprint fit (3): Score-90 point-in-footprint match, identity confident, but polygon remains merged with the later southern metal shed/canopy; only the station portion is modelled, correctly excluding the shed.

Regression/detail check: Opening regularity remains correct per elevation with no invented grid; silhouette checked — brick canopy piers, flat parapet roof, no hip/gable/chimney/dormer/spire invented, signage absent rather than fabricated. No stage-5 regression in openings or massing; the orange parapet ring is the new over-extension to watch.
