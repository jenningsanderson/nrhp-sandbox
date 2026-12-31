---
nrhp_ref: '03001411'
name: Jones, Everret, House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 210 Brownell Howland Rd.
gers_id: e03bafab-4e7c-44b3-9978-4300b1d92e54
overture_version: 4
status: finished
held_reason: null
lon: -105.90070878333333
lat: 35.72327828333333
eave_height_m: 3.4
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001411.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001411.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001411
sculpt: sculpt.py
anchor:
  lon: -105.90070878333333
  lat: 35.72327828333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000076f409eaa5795ac0273f98ca91dc4140827ae9dca3795ac0c0b56ede93dc4140d7677341a2795ac091a79b7a93dc4140bfc980fda1795ac0ef75525f96dc41408fb57526a3795ac0eed176a796dc4140b84b2c3aa3795ac0193db7d095dc414035af8ff3a3795ac07ea603fe95dc41403539c65fa4795ac0549d1f9095dc414047e9d2bfa4795ac095a01a8a96dc41409ab67f65a5795ac04ef454e295dc4140db183be1a5795ac0fa939d2397dc414069d086b2a6795ac0e33d624f96dc41408d614ed0a6795ac0a2de420d95dc41404bb1a371a8795ac09db1796693dc41402191b6f1a7795ac06257491a92dc4140dab6de25a7795ac0a9efa1e991dc414010711871a6795ac0811a081390dc41401c7e9296a5795ac0fdab7df090dc414076f409eaa5795ac0273f98ca91dc4140
  bbox:
  - -105.900906
  - 35.7231468
  - -105.9005121
  - 35.7233624
publishable: true
footprint_problem: offset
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
  sculptor_agent: f3348c60-2df9-427b-8268-8b02445d482f
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001411 — Jones, Everret, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1951 John Gaw Meem Pueblo Revival residence (additions 1955/1959/1970), one-story flat-roofed earth-colored stucco over concrete block/hollow clay tile, asymmetrical three-zone massing: bedroom wing south stepped forward, recessed central entrance portal, service wing/garage east angled forward, central mass minimally higher. Projecting viga ends and corbel brackets, round portal posts, flagstone terraces/portals (northwest terraces), steel casement windows some with exposed wood lintels, large wood-framed picture-window alcove north of living room, decorative wood panel doors, pedimented entry surround, canales through parapets, corner fireplaces. Original 3,495 sq ft plus ~700 sq ft additions. Photos 1,3,5,7,9 viewed (front, terrace railing/gate, entry court, portal).

Nomination availability: Nomination Text digitized and read (Section 7); Photos digitized and viewed. Mapillary not used.

## Match decision

Chosen GERS e03bafab-4e7c-44b3-9978-4300b1d92e54 v4 (Microsoft ML Buildings), the sole candidate, score 0.0, dist 48.5 m, area 391 m2 in matches (382.5 m2 recomputed). Score is low only because the NRHP point (-105.900800342, 35.72384505) sits ~48 m north of the roof; identity converges: footprint area matches the nomination floor area (3,495+~700 sq ft = ~390 m2), it is the only building within 400 m in the Overture dump (next 299 m away), and the address geocode for 210 Brownell Howland Rd (35.72127,-105.90152) is on the same ridge road south of the house. The identical point/candidate also appears under Dodge-Bailey (07000414), whose nomination copied this UTM (13 418580 3953490); that ref was reassigned to its own Sun Mountain footprint, leaving this footprint to Jones. Assumptive only in that the point is offset; no competing footprint exists.
Anchor = footprint ring vertex-mean (-105.90070878333333, 35.72327828333333), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted masses in footprint frame (u at 26.3°, envelope 34.0×17.0 m, centre offset (0.7,0.0)).
2. Openings/features: doors/windows per Section 7/photos as specified in sculpt.py.
3. Refinement: portals/bands/chimneys/towers/steps as documented; lettering not modelled.

Heights eave 3.4 m / total 3.9 m: One story from Section 7/photos; central mass 3.7 m, wings 3.2-3.4 m parapets. No Overture height.
Gaps/inference: ML outline includes terrace/portal edges, so massing is inset within the 36.4x20.0 m envelope; exact room-by-room stepping and the 1959 guest-quarters angle are approximated from Section 7/photos. Unseen elevations follow documented steel-casement rhythm.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Projecting viga ends with corbel brackets on front/rear parapets, framed picture-window alcove with regular glazing, NW and entry flagstone terraces with low wall, thicker round portal posts; earth stucco wall colour now explicit, pale flat roofs.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: enlarged viga ends/corbels and portal posts, picture-window mullion grid + transom, pedimented entry gablet, denser casements.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 03001411 Jones, Everret, House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`03001411-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Viga ends/corbel brackets, picture-window alcove and terraces are token or absent
footprintProblem: offset

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Three-zone one-story massing with recessed portal matches Section 7 in outline and footprint area (~383 m2 vs ~390 m2 documented) strongly supports identity despite NRHP point 48.5 m north. Openings are sparse, earth stucco is generic beige in render, and the defining Meem details do not read.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photos. Viga ends/corbels, picture-window alcove, terraces and thicker portal posts now present; earth stucco explicit, pale roofs. Detail still small at model scale and openings sparse; NRHP point offset unchanged.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Meem viga/corbel and picture-window detail still token at scale
footprintProblem: offset

## Re-judge (stage 6)
Candidate == stage-6; render vs contact photos. Enlarged viga ends/corbels, picture-window mullion grid/transom, thicker portal posts, entry gablet and denser casements now read at scale (az125/305); earth stucco/pale roofs explicit. NRHP point offset remains.
Re-judge scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: NRHP point offset from footprint, identity by area/address
footprintProblem: offset
