---
nrhp_ref: '86003089'
name: Lindsay, J., Barn
state: delaware
county: new_castle
city: Newark
address: Middleton Rd. near Mermaid-Stoney Batter Rd.
gers_id: 4be771f1-57d0-4620-8e5a-30489f4a5a4a
overture_version: 2
status: finished
lon: -75.68790517777778
lat: 39.75124878888889
eave_height_m: 7.8
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003089
anchor:
  lon: -75.68790517777778
  lat: 39.75124878888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000067afe36407ec52c039e7f1c528e04340a884cc3a08ec52c098dbbddc27e043403e78edd206ec52c04617e5e324e043409fe8baf003ec52c08656276728e04340d454055905ec52c0026c9b3d2be0434056197c5006ec52c0f6f12b312ae043403212eb9e06ec52c0e46c95bb2ae04340c62a4aae07ec52c02c955c6a29e0434067afe36407ec52c039e7f1c528e04340
  bbox:
  - -75.6880023
  - 39.7511258
  - -75.6877405
  - 39.7513196
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 86003089 — Lindsay, J., Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photo 5 (view from south) viewed. Two contributing buildings: 1820s stone barn + stone outbuilding (not modelled). Barn: 'large stone building with very finely laid, dark fieldstone walls accented by round-arched doorways and windows with cut stone voussoirs. Large rectangular and square quoins anchor the corners. The datestone in the southwest gable reads: J & S L 182 . Two gable cupolas sit atop the gable roof.' Centre-bay driveway, 'unusually large winnowing door, also arched, opposes the large double door entrance'; 'three doors on the southwest gable end, and three doors and a double door entrance on the southeast elevation.' Photo 5: dark stone, arched SE winnowing door and lower arches, arched SW gable louver, two louvered cupolas, dark roof.

Match decision: Top candidate chosen: score 60.5, dist 1.0 m, name 'J. Lindsay Barn', class barn, 254.6 m2. Main rectangle ~19.3x12.3 m plus NW protrusion read as bridge/ramp-house addition. Stone outbuilding candidate e095d37c (40.1 m2) is the other contributing building, not modelled. Identity confident for barn.
Chosen GERS 4be771f1-57d0-4620-8e5a-30489f4a5a4a v2, score 60.5, dist 1.0 m,
area 254.6 m2, Overture height 6.084765911102295, name 'J. Lindsay Barn', class 'barn',
evidence ['dist 1.0m', "name-sim 0.86 'J. Lindsay Barn'"]. NRHP point [-75.68786549499998, 39.75130890100007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.68790517777778, 39.75124878888889), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: Dark fieldstone bank barn, gable roof ridge NE-SW, round-arched doors/windows with pale voussoirs, three SW gable doors, SE arched winnowing door over three doors+double door, NW bridge/ramp protrusion with double entrance, two louvered cupolas.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   battens/quoins/cupolas/porch as documented; lettering not modelled.

Heights: eave 7.8 m, total 12.5 m. Eave 7.8/ridge 11.0 m, cupolas to 12.5 m total from Photo 5 proportions; Overture height 6.08 m below eave, not used as total.
Uncertainties: NW protrusion function/form inferred from footprint (bridge/ramp house); NE gable openings inferred by symmetry; datestone lettering not modelled.

## Judge reviews

# Judge — 86003089

Final scores: 4.0/4.0/3.5/4.0/4.5 = 4.0
Verdict: PASS
Largest discrepancy: Cupolas are crude dark boxes with pyramid caps rather than louvered gable cupolas, and the NW protrusion form is inferred.
footprintProblem: none

Massing/roof 4.0: large dark stone bank barn, NE-SW gable roof and NW bridge/ramp protrusion in footprint; proportions match Photo 5. Openings/bays 4.0: SE arched winnowing door over three arched doors plus double door, three SW gable arches and arched gable louver match text/photo; NE openings inferred by symmetry. Features 3.5: two cupolas, pale quoin/voussoir emphasis and eave course present; datestone lettering omitted, cupola silhouette simplified. Materials/color 4.0: dark fieldstone palette (0.42,0.38,0.34, stone texture), dark roof and cream trim for cut-stone accents match 'dark fieldstone...cut stone voussoirs'. Footprint fit 4.5: main rectangle plus NW protrusion closely fills the named barn footprint.

Identity: confident — Overture-named 'J. Lindsay Barn', class barn, 1.0 m from NRHP point; stone outbuilding excluded. Separate critical judge, did not sculpt; candidate rendered and compared with cache-NC29 Photo 5 and Section 7.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
