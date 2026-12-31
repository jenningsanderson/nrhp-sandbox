---
nrhp_ref: '84000716'
name: Harrington-Birchett House
state: arizona
county: maricopa
city: Tempe
address: 202 E. 7th St.
gers_id: 02f41557-0c26-46c7-85ce-59053692a5c2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.93644507
lat: 33.4235016
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000716.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000716.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000716
sculpt: sculpt.py
anchor:
  lon: -111.93644507
  lat: 33.4235016
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000579d30bcedfb5bc07e48090b38b640404a2e5adbeffb5bc0968ad70638b64040c18f6ad8effb5bc00f43ab9333b64040c136e2c9eefb5bc039c2589533b640407acf3758eefb5bc0a4e8dc4834b64040985eacb9edfb5bc039a8b34934b64040579d30bcedfb5bc07e48090b38b64040
  bbox:
  - -111.9365147
  - 33.423449
  - -111.9363846
  - 33.4235853
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000716 — Harrington-Birchett House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1895 Victorian cottage remodelled 1931 Period Revival/Tudor: irregular plan, steep asphalt-shingle hipped roof, wall dormer with lancet louvered vent at east end of front, front steps back at central entry and east end, single door in semi-elliptical decorative-brick arch, casement/double-hung wood windows, stucco walls, rear porch; double garage rear not modelled. NPS Text Section 7 + Photos viewed.

## Match decision

Chosen GERS `02f41557-0c26-46c7-85ce-59053692a5c2` v2, score 32.6, dist 32.4 m,
area 169.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. REJECT nearest College Avenue Commons 3212m2 point-in-footprint (wrong modern complex); reassignment to exact-name Harrington-Birchett House candidate 32.6 score/32.4m/169m2, stepped outline matches stepped front. identity_held reassignment convergence (name+size+stepped plan).
Anchor = footprint ring vertex-mean (-111.93644507, 33.42350160), never the NRHP point [-111.93604628999998, 33.423399062000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): compact stepped cottage (one main hip + lower front hip, rear porch), full wall dormer with lancet vent; side/rear rows reduced.

Palette WALL [0.88, 0.84, 0.76, 1] ROOF [0.42, 0.38, 0.34, 1] ACCENT dark glass, TEXTURE stucco.
Heights eave 3.4 m / total 6.2 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 84000716 Harrington-Birchett House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: two overlapping hip roofs over a deep 11.5x14.3 m mass read as a long house, not the compact stepped-front cottage in the photo; wall dormer/lancet vent is token-sized
footprintProblem: none

## Critique
Stepped front, stucco palette, arched entry panel, rear door and dormer are present and openings are visible on both renders. But the east block's hip collides with the main hip, the semi-elliptical decorative-brick arch is just a dark arched panel offset from the stepped centre, and side/rear window rows are invented-regular. Identity rests on exact-name reassignment (32.4 m), so footprint is capped at 3 despite the stepped outline fitting.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Windows regular, no overlap; silhouette hip+dormer present but dormer is a small gablet, not a wall dormer; chimney present, no signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: identity rests on exact-name reassignment, capping footprint fit; side/rear window rows remain invented-regular and the semi-elliptical decorative-brick entry arch is a dark arched panel
footprintProblem: none

### Critique
Stage-5 fix works in part: one main hip plus lower front hip reads more compact/stepped than stage-3, the wall dormer with lancet vent is now full-size, and a small rear porch is present. Front stepped facade, stucco palette and casement/double-hung openings match Section 7/photo in outline; roof pitch still reads shallower than the steep photo hip and the chimney/dormer compete in the opposite render.

### Regression / detail check
Regression vs stage-3: improved, no new complexity without evidence; windows regular, no overlaps; silhouette dormer/chimney present, no signage expected. Footprint cap retained as before (exact-name reassignment).
