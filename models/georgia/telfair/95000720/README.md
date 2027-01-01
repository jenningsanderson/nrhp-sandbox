---
nrhp_ref: '95000720'
name: Telfair County Courthouse and Jail
state: georgia
county: telfair
city: McRae
address: Courthouse Sq.
gers_id: e419f287-3e11-4175-950d-7309ef6c2470
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.89657518
lat: 32.06714383
eave_height_m: 8.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000720.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000720.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000720
sculpt: sculpt.py
anchor:
  lon: -82.89657518
  lat: 32.06714383
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005287cbe05eb954c06f5633219c084040a4a7c82162b954c01adcd6169e08404021f422c962b954c09f6a3ef89a0840407a6d365662b954c0f20c75b39a0840400f2a711d63b954c0d1e6ddfd96084040e54b039a63b954c024415d49970840409d54ea4864b954c0d220600894084040a50925dd60b954c02068bbf8910840405e5d5f3560b954c031992a189508404063ec849760b954c0e3fbe252950840401ce49aa75fb954c07c80eecb990840408ee497665fb954c0285481a4990840405287cbe05eb954c06f5633219c084040
  bbox:
  - -82.8967459
  - 32.0669547
  - -82.8964159
  - 32.0673245
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7cfaefce-f3b8-4ee6-87e4-691d437e7d5b
  judge_agent: ce66972c-40a4-407c-b29d-eec628c88f29
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000720 — Telfair County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1934 Colonial Revival two-story brick courthouse (1904 walls), I-shaped, front narrow side facing southwest, tile roof gable on central portion/flat rear, in-antis portico with three arched entrances, paired Corinthian pilasters, pedimented entrance, arched windows with keystones, stone beltcourse/panels, side/rear pedimented entrances. Photo 1 viewed. 1902 jail is separate building, NOT modelled.

## Match decision

Chosen GERS `e419f287-3e11-4175-950d-7309ef6c2470` v2, score 71.3, dist 4.9 m,
area 667.7 m², sources OpenStreetMap, Microsoft ML Buildings. score71.3 dist4.9m name-sim0.85 'Telfair County Courthouse', margin68, area667.7m2; I-plan footprint matches.
Anchor = footprint ring vertex-mean (-82.89657518, 32.06714383), never the NRHP point
(-82.89644524499994, 32.06710596400006). Identity confidence: high (score/name/point convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 135°,
   u -17.3..16.7 m, v -20.1..21.3 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage-5, judge largest discrepancy): front rebuilt as in-antis portico: three large arched entrances with doors, paired pilasters with capitals, portico columns/entablature/podium and a pedimented gable; central tile gable shrunk so flat side roofs read.
   Regression check vs stage-3: changes are evidence-documented features only,
   window rhythm kept regular, no added complexity without evidence.

Heights eave 8.2 m / total 11.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.52, 0.3, 0.22, 1], ROOF [0.55, 0.32, 0.22, 1],
ACCENT [0.88, 0.85, 0.78, 1], texture brick. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 95000720 Telfair County Courthouse and Jail

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (photo 1 front viewed; photo 2 is caption page; jail is a separate building, not modelled); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-95000720.png /
judge-render180-95000720.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: the front in-antis portico with three arched entrances, paired Corinthian pilasters and pedimented entrance (photo 1) does not read — the front elevation is a flat wall of arched windows with steps, under an oversized tile gable
footprintProblem: none

Massing/roof: I-shaped two-story brick massing is present, but tile gable covers too much of the building and the documented flat rear/side roof portions and front pediment are weak. Openings/bays: side/rear two-story window rhythm is regular and arched first-floor openings are attempted; front arches are windows, not entrances. Features: pilaster strips/panels/beltcourse are token boxes; portico depth, pediment and stone panels missing. Materials/color: brick + red tile + stone trim palette matches nomination/photo. Footprint fit: score 71.3, name-sim 0.85, I-plan footprint matches; 1902 jail correctly excluded as a separate building.
Regression/detail check: windows stay regular across stages; silhouette detail — no cupola/statue is documented and none is invented, chimney present; the missing pediment triangle is the silhouette error to fix, not added ornament.

## Re-judge rj-ga7 (independent, separate from sculptor/fixer)
Evidence: Section 7 text + photos in cache-ga7 (text-only where Photos PDF is a not-digitized placeholder: wheeler/80001263, bacon/80000967); candidate.gltf rendered with pipeline/render_gltf_png.py both isometric sides and compared with evidence and rounds/stage-3.gltf. Candidate hash verified equal to rounds/stage-5.gltf. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Renderer ignores wall baseColorTexture (walls tan); materials scored from palette/texture.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: large tile roof planes still cover portions documented flat beside/behind the central gable, and the narrow in-antis front (three arches, paired Corinthian pilasters, pediment) barely reads in either isometric view
footprintProblem: none

Stage-5 rebuilds the front as in-antis portico with three arched entrances/doors, paired pilasters with capitals, columns/entablature/podium and pedimented gable, and shrinks the central tile gable — features up from stage-3's flat arched-window wall. Side/rear arched+rectangular windows with keystone/beltcourse detail are regular but sparse; stone panels/inscription not legible. Brick/tile/stone palette correct. Regression vs stage-3: documented features only, no window irregularity; silhouette pediment present, chimney small, no signage modelled. Mean just below pass bar on massing/openings legibility.
