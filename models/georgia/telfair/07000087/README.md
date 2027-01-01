---
nrhp_ref: 07000087
name: McRae, Max and Emma Sue, House
state: georgia
county: telfair
city: McRae
address: 405 S. Second Ave.
gers_id: f992ad15-af42-49f2-9e97-934360740939
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; reassigned by published coords, NRHP point offset
lon: -82.90039033
lat: 32.06472465
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000087
sculpt: sculpt.py
anchor:
  lon: -82.90039033
  lat: 32.06472465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000af25e4839eb954c063dd2eea49084040fcd698219fb954c0224ac5104a084040af9811de9eb954c0150c9d8d4b08404001d3b36aa1b954c0f7065f984c0840401ea10b8fa2b954c0366b3a4c4508404031ea5a7b9fb954c06c5622f543084040af25e4839eb954c063dd2eea49084040
  bbox:
  - -82.9005468
  - 32.0645739
  - -82.9003
  - 32.0648375
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; reassigned by published coords, NRHP point offset
  sculptor_agent: 7cfaefce-f3b8-4ee6-87e4-691d437e7d5b
  judge_agent: ce66972c-40a4-407c-b29d-eec628c88f29
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000087 — McRae, Max and Emma Sue, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1897 two-story frame Neoclassical Revival house, weatherboard, brick foundation raised ~3ft, monumental two-story front portico (4 square stucco-over-brick columns + pilasters, dentil entablature), one-story side porches each side, hip roof with dormers, interior corbelled chimneys, symmetrical front, central door with Doric surround/transom/balcony above, tripartite 1/1 windows flanking entry, French doors to balcony, 1970s two-story rear addition. Photos 1-2 viewed (front). Shed/garage/pool not modelled.

## Match decision

Chosen GERS `f992ad15-af42-49f2-9e97-934360740939` v4, score 16.6, dist 23.4 m,
area 453.7 m², sources OpenStreetMap, Microsoft ML Buildings. REASSIGNED identity_held: nearest candidate 5bfcad80 (score22.8,17.2m,423m2) rejected; chosen f992ad15 score16.6 dist23.4m area453.7m2 because its centroid (-82.90038,32.06473) matches published house coordinates 32.06472,-82.90028 and footprint includes main block+side porches+rear addition; NRHP point is offset north. Margin small, identity flagged.
Anchor = footprint ring vertex-mean (-82.90039033, 32.06472465), never the NRHP point
(-82.90025748199997, 32.06501038000005). Identity confidence: HELD - see match decision.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -80°,
   u -13.7..16.9 m, v -16.6..9.0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage-5, judge largest discrepancy): symmetrical tripartite front/French doors/balcony and entablature made legible, rear addition fenestrated on three elevations with belt/foundation bands, dormers enlarged; footprint/GERS unchanged (identity_held reassignment still flagged, leaveOffMap stands).
   Regression check vs stage-3: changes are evidence-documented features only,
   window rhythm kept regular, no added complexity without evidence.

Heights eave 7.6 m / total 10.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.92, 0.9, 0.84, 1], ROOF [0.25, 0.25, 0.27, 1],
ACCENT [0.16, 0.2, 0.24, 1], texture clapboard. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 07000087 McRae, Max and Emma Sue, House

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (photo 1 front viewed; photo 2 is caption page); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-07000087.png /
judge-render180-07000087.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint identity is unproven (reassigned, identity_held) and the modelled rear addition is a large blank block while the symmetrical front openings (tripartite windows, central door/balcony/French doors) are not legible
footprintProblem: unsure-match
leaveOffMap: identity_held reassigned footprint (score 16.6, 23.4 m, small margin over rejected nearest) — verify identity before publishing

Massing/roof: two-story main block, hip roof and monumental front portico are present, but the 1970s rear addition reads as an oversized blank wing and dominates one elevation; dormers/chimneys are token. Openings/bays: sparse and irregular against the documented symmetrical front; tripartite 1/1 windows flanking the entry, balcony and French doors do not read. Features: four square portico columns present, but entablature is a thin slab, side porches reduce to one small awning-like roof, raised brick foundation/balcony detail weak. Materials/color: white weatherboard + dark asphalt palette is right. Footprint fit: chosen footprint (453.7 m2) was reassigned over the nearest candidate on published-coordinate grounds with a small margin; as judge I cannot confirm identity from cache evidence alone, so fit is below the bar.
Regression/detail check: stage-3 adds openings/features over stage-1 with no evident over-complication; window placement is regular where present but too sparse (diagonal X in renders is window triangulation, not muntins); silhouette check — portico columns are square as documented, no spurious spire/statue, dormers/chimneys present but undersized; no signage documented.

## Re-judge rj-ga7 (independent, separate from sculptor/fixer)
Evidence: Section 7 text + photos in cache-ga7 (text-only where Photos PDF is a not-digitized placeholder: wheeler/80001263, bacon/80000967); candidate.gltf rendered with pipeline/render_gltf_png.py both isometric sides and compared with evidence and rounds/stage-3.gltf. Candidate hash verified equal to rounds/stage-5.gltf. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Renderer ignores wall baseColorTexture (walls tan); materials scored from palette/texture.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint identity remains unproven (identity_held reassignment, score 16.6/23.4 m, small margin); model-wise the rear addition still dominates and side porches read as awnings
footprintProblem: unsure-match
leaveOffMap: identity_held reassigned footprint (score 16.6, 23.4 m, small margin over rejected nearest) — verify identity before publishing

Stage-5 improves stage-3: symmetrical tripartite front, French doors/balcony and entablature are now present, rear addition is fenestrated on three elevations with belt/foundation bands, dormers enlarged. Massing/roof: two-story hip-roof main block + monumental square-column portico read, but 1970s rear block is still an oversized wing and one-story side porches reduce to thin awning roofs on posts. Openings regular where present; central door/balcony partly hidden behind portico in iso. Materials white weatherboard/dark asphalt correct (renderer ignores wall texture, walls tan). Regression vs stage-3: documented additions only, no irregular-window regression; silhouette dormers/chimneys present, no spurious spire/statue/signage. Footprint unchanged and unconfirmed, so held regardless of model gains.
