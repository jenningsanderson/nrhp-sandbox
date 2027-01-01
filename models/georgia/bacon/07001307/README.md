---
nrhp_ref: '07001307'
name: Bacon County School
state: georgia
county: bacon
city: Alma
address: 504 N Pierce St.
gers_id: 72fc4186-0720-4161-ad7a-95bb9d273f9b
overture_version: 2
status: finished
held_reason: null
lon: -82.46243721
lat: 31.54504233
eave_height_m: 4.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001307
sculpt: sculpt.py
anchor:
  lon: -82.46243721
  lat: 31.54504233
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000005ffa4d17989d54c04a044fc69d8b3f40171a3ed8989d54c0ed7a0ed18d8b3f40637d03939b9d54c0343b41518f8b3f40816500039c9d54c0d9565815868b3f40d5b14ae9999d54c033ea10ee848b3f4022c2bf089a9d54c0e7b45d57828b3f40f9b8db9a999d54c00bd3f71a828b3f40760536429a9d54c01237024c748b3f40c9a4d0c39a9d54c0e8137992748b3f400aab67f79a9d54c01a34f44f708b3f405397e71c979d54c0b041ba336e8b3f4030ef16ed969d54c001481229728b3f40ee89bf37979d54c0e9335651728b3f404e250340959d54c05deb41f79b8b3f40fb57569a949d54c09318a99c9b8b3f40fc123b64949d54c0eadb3818a08b3f40d0848142989d54c0a7cccd37a28b3f40472bad75989d54c0566a51fa9d8b3f405ffa4d17989d54c04a044fc69d8b3f40
  bbox:
  - -82.4626472
  - 31.5446503
  - -82.4621821
  - 31.545444
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 7cfaefce-f3b8-4ee6-87e4-691d437e7d5b
  judge_agent: ce66972c-40a4-407c-b29d-eec628c88f29
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001307 — Bacon County School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1933-34 T-shaped brick Colonial Revival school, five-part plan: central two-story gable main block 3 bays entry portico 3 arched openings concrete keystone surrounds, 3 double doors fanlights, quoins/string courses/dentil cornice; one-story flat-roof classroom wings 3 bays x4 windows quoins; hip-roof end pavilions arched windows concrete keystones; large hip-roof auditorium stem rear arched windows. Photo 1 viewed (long front, central gable, chimney).

## Match decision

Chosen GERS `72fc4186-0720-4161-ad7a-95bb9d273f9b` v2, score 90.0, dist 0.0 m,
area 1815.1 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in-footprint margin89.6 area1815.1m2 T/five-part footprint matches.
Anchor = footprint ring vertex-mean (-82.46243721, 31.54504233), never the NRHP point
(-82.46249400099998, 31.54499124700004). Identity confidence: high (score/name/point convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -99°,
   u -44.1..41.5 m, v -19.2..17.5 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage-5, judge largest discrepancy): classroom wings given continuous trim-backed window bands with enlarged regular windows (front and rear), pavilion arches enlarged, portico rebuilt with three large arched openings, double doors, fanlight discs, deeper entablature and larger columns; quoins now in trim.
   Regression check vs stage-3: changes are evidence-documented features only,
   window rhythm kept regular, no added complexity without evidence.

Heights eave 4.4 m / total 10.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.5, 0.28, 0.2, 1], ROOF [0.3, 0.29, 0.28, 1],
ACCENT [0.86, 0.82, 0.72, 1], texture brick. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 07001307 Bacon County School

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (photos 1-2 viewed (long front elevation)); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-07001307.png /
judge-render180-07001307.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 4/2/3/4/5 = 3.60
Verdict: HELD
Largest discrepancy: classroom-wing fenestration (three bays of four windows per wing) and the central entry portico's three arched openings do not read — wings are long near-blank bars in both renders
footprintProblem: none

Massing/roof: five-part T plan is convincing — central two-story gable block, one-story flat-roof wings, hip-roof end pavilions, hip-roof auditorium stem, chimney. Openings/bays: window count/rhythm far below Section 7 and photos 1-2; pavilion arched windows token. Features: entry portico arches/double doors/fanlights, quoins, string courses and dentil cornice weak or absent at render scale. Materials/color: red brick + dark roof + concrete trim palette correct. Footprint fit: score 90 point-in-footprint, T/five-part footprint matches, margin large.
Regression/detail check: windows regular where present; silhouette — central gable + chimney correct, no cupola/signage documented; fix is regular repeated wing windows, not added complexity. Mean reaches the bar but openings < 3 holds it.

## Re-judge rj-ga7 (independent, separate from sculptor/fixer)
Evidence: Section 7 text + photos in cache-ga7 (text-only where Photos PDF is a not-digitized placeholder: wheeler/80001263, bacon/80000967); candidate.gltf rendered with pipeline/render_gltf_png.py both isometric sides and compared with evidence and rounds/stage-3.gltf. Candidate hash verified equal to rounds/stage-5.gltf. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Renderer ignores wall baseColorTexture (walls tan); materials scored from palette/texture.

Final scores: 3/3/3/4/5 = 3.60
Verdict: PASS
Largest discrepancy: classroom-wing roofs read as dark pitched planes versus the documented/photo flat roofs, and wing window bands are pale with individual 3-bays-x-4 rhythm only partly legible
footprintProblem: none

Stage-5 adds continuous trim-backed wing window bands front/rear, enlarged pavilion arches, and a portico with three large arched openings, double doors, fanlight discs, deeper entablature, larger columns and trim quoins — fixing stage-3's near-blank wings. Five-part T plan, central two-story gable block, hip end pavilions and rear auditorium stem read; chimney present as in photo. Brick/concrete-trim palette correct. Regression vs stage-3: documented features only, regular rhythm, no spurious detail/signage. Passes bar despite wing-roof pitch and pale bands.
