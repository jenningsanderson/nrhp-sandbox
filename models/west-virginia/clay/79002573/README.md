---
nrhp_ref: '79002573'
name: Old Clay County Courthouse
state: west-virginia
county: clay
city: Clay
address: Main St.
gers_id: 1225856e-7372-4e12-8d1f-e605550716c4
overture_version: 1
status: finished
held_reason: null
lon: -81.08339565
lat: 38.46028955
eave_height_m: 8.2
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002573.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002573.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002573
anchor:
  lon: -81.08339565
  lat: 38.46028955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a6f27684534554c05ea85725ec3a43408cb8a57a574554c08cf27112ef3a4340d2bdf330594554c06b48dc63e93a4340ecf7c43a554554c03dfec176e63a4340a6f27684534554c05ea85725ec3a4340
  bbox:
  - -81.0835688
  - 38.4601582
  - -81.0832225
  - 38.4604209
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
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

# 79002573 — Old Clay County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).
Render in `render.png`.
Stage 5 fix round (WV3b HELD): low pale hipped roof with explicit deck/balustrade and domed coupled-column cupola; shallow setback bays with recessed upper panels and rustication joints; broken-pediment portico with floor/steps landing on the plinth. `rounds/stage-5.gltf` = `candidate.gltf`, pending re-judge.

## Evidence

1902 Old Clay County Courthouse (Frank L. Packard): square pressed blond-brick building, three central bays each elevation flanked by shallow single-bay setbacks, raised rock-face limestone basement, rusticated first story, rock-face beltcourse between floors, flathead first-floor windows vs arched second-floor windows in recessed panels, broken-pediment portico-front-piece with coupled Roman Doric columns at arched entrance, dentiled/modillioned cornice, hipped roof with deck surmounted by domed cupola with coupled columns each side. Photos viewed: front/side with 5 arched upper windows, small portico, cupola; rear detail with eyebrow dormer and compound chimney.

## Match decision

Top candidate score 35.8, dist 4.2 m, 494 m2 near-square 23.4x21.2 m on Main St hilltop, no Overture name; next named candidate 316 m away. Identity accepted on location/form; new courthouse across street is separate. Confidence medium-high.
Anchor = footprint ring vertex-mean (-81.08339565, 38.46028955),
never the NRHP point [-81.08327080799995, 38.46017746000007]. Footprint 493.9 m2,
dist 4.2 m, score 35.8, sources ['OpenStreetMap'],
name None. Second candidate: 0bf3b746 score 25.0 area 217.8 name 'Clay County Public Services Distrist'.
Confidence: medium-high. Footprint problem: none.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.2 m, total 14.2 m. Eave 8.2 m / total 14.2 m (cupola dome) from raised basement + two stories + hipped deck roof + cupola in Section 7/photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# JUDGE — 79002573 Old Clay County Courthouse

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-wv3 (1902 square pressed blond-brick courthouse, three central bays flanked by shallow single-bay setbacks each elevation, raised rock-face limestone basement, rusticated first story, beltcourse, flathead first-floor vs arched second-floor windows in recessed panels, broken-pediment portico-front-piece with coupled Roman Doric columns, dentiled/modillioned cornice, hipped roof with deck and domed cupola with coupled columns each side, rear compound chimney); photos 79002573-3/-5 front/side and -1 rear detail; render.png and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 2.5 | Square two-storey block present, but the dark hipped roof is a broad dominating pyramid; in photos the hip is low and barely rises above the cornice, with a distinct deck. Shallow setback bays are absent — walls are one flat square. |
| Openings/bays | 3.5 | Five arched upper and flathead lower windows per elevation and arched entrance match photos; recessed panels/rustication around openings do not read, basement windows token. |
| Features | 2.5 | Beltcourse, cornice band, chimney and coupled portico columns present, but the signature domed cupola is sunken into the roof as a small cone on a hidden drum — no coupled-column lantern or dome read; portico is a small flat canopy and its steps float detached from the plinth in render. |
| Materials/color | 3.5 | Blond brick and pale limestone basement/trim correct family; roof far too dark/heavy against the pale standing-seam hip in photos. |
| Footprint fit | 4.0 | 494 m2 near-square 23.4x21.2 m footprint, walls trace its extents, 4.2 m from NRHP point on Main St hilltop; identity medium-high, no merge evident. |

Final scores: 2.5/3.5/2.5/3.5/4.0 = 3.20
Verdict: HELD
Largest discrepancy: Roof/cupola silhouette — an oversized dark pyramid swallows the low hipped-with-deck roof and the prominent domed, coupled-column cupola that identifies the building in every photo.

Specific fix instructions:
- Lower hip pitch/height and lighten roof material; make the flat deck explicit and raise a proper cupola: open coupled-column lantern on a drum with a hemispherical dome, sized to photo proportions.
- Model the shallow single-bay setbacks flanking the three central bays (step wall plane in/out) instead of a flat square, and add recessed panels behind arched second-floor windows.
- Rebuild portico-front-piece with broken pediment at entrance scale and land its steps on the basement plinth (no floating steps).
- Regression/detail pass: window regularity/bay rhythm correct, no irregular-window regression; silhouette detail error is cupola-as-cone, fix per above. No prior judged round.

footprintProblem: none

## Re-judge (stage 5, independent)
Evidence re-checked: cache-wv3 nomination/photos 79002573-3/-5, README stage-5 note, sculpt.py and render.png (candidate.gltf = rounds/stage-5.gltf). Low pale hip (1.2 m rise) to explicit deck/balustrade, domed coupled-column cupola, shallow setback bays with recessed arched panels/rustication, and broken-pediment portico landing on the plinth all read in render/code; regression check: five-bay arched/flathead rhythm regular, no irregular-window or silhouette-substitution regression. Remaining weakness is cupola/portico finesse at render scale.
Scores: Massing/roof 3.5, Openings/bays 3.5, Features 3.5, Materials/color 3.5, Footprint fit 4.0.
Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Cupola dome/lantern and portico remain coarse at render scale (lattice-like dome, small portico), though their documented forms and proportions are now present.
footprintProblem: none
