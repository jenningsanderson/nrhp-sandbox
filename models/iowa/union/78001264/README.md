---
nrhp_ref: '78001264'
name: U. S. Post Office
state: iowa
county: Union
city: Creston
address: Maple St.
gers_id: 12d69bf3-f70b-4bcb-b6fa-23e5343494f7
status: held
held_reason: "Below judge bar (mean 3.20) at stage-5 re-judge: blank slab entablature, two of three lucarnes readable, side bays compressed vs photo, attic windows weak; footprint rear stepped/notched (wrong-shape)."
footprint_problem: wrong-shape
lon: -94.36656334
lat: 41.05901838
eave_height_m: 11.8
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001264
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3, features: 3, materials_color: 3.5, footprint_fit: 3}
  footprint_problem: wrong-shape
  held_reason: "Below judge bar (mean 3.20) at stage-5 re-judge: blank slab entablature, two of three lucarnes readable, side bays compressed vs photo, attic windows weak; footprint rear stepped/notched (wrong-shape)."
  review_status: "independent re-judge 2026-12-31 (did not sculpt) stage-5 HELD mean 3.20 (prior stage-3 HELD 3.20)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.36656334
  lat: 41.05901838
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12 extract
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000f00000065d69ccd749757c04de5a37b8c8744404895174f739757c00b24287e8c8744403c743051739757c0fe0ddaab8f8744405928e329759757c03fcf55a98f8744402fa93528759757c07073cf5f8d874440be4978e7759757c047f4215e8d8744401d69bae8759757c02e36525b8f874440c995d5cf769757c004b7a4598f87444094f540d0769757c0bc04a73e90874440fe012038789757c09285f93c9087444040c39b35789757c00b24287e8c874440cfe27b35769757c05f2283818c87444005831035769757c0b83f72c68b874440d016c6cc749757c0777ef6c88b87444065d69ccd749757c04de5a37b8c874440
  bbox: [-94.3667126, 41.0589531, -94.3664129, 41.0590895]
publishable: false
---

# 78001264 - U. S. Post Office

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here.
Status: **held** (independent re-judge 2026-12-31, stage-5 mean 3.20, HELD; prior stage-3 HELD 3.20; see JUDGE.md). Mapillary not used (nomination text/photos sufficient, or photos not digitized and text detailed for 07000347).

## Evidence (nomination description read; photos viewed where digitized)

Beaux-Arts/Georgian Revival post office: rectangular 3-storey, hipped roof with deck, front 5 bays (sides 5 shorter bays), central 3-bay pavilion advanced slightly, tetrastyle Ionic portico in antis 2 storeys with full entablature/incised name, recessed porch, keystoned jackarches, 12/12 main + 6/6 second sash, attic windows in stone stringcourse, modillion cornice with antefixae, 3 circular lucarnes above cornice. Photo confirms brick, stone basement/trim, portico left/front, side elevation.

## Match decision

Top candidate kept despite named 'Historic United States Post Office' candidate 33911357 282 m away: that footprint is 20x30 m (side longer than front), contradicting nomination 'front five bays, sides five shorter bays'; top is point-in, 25.1x~12 m with south central projection = portico/pavilion, matching photo proportions. No reassignment; named candidate rejected with reason. **footprint_problem: wrong-shape** (prose in held_reason).
Anchor = footprint ring vertex-mean (-94.36656334, 41.05901838),
unverified, never the NRHP point.

## Stages

1. Massing/roof on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch/gothic openings per evidence,
   bay rhythm regularised where elevations unphotographed.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate was stage 3; independent judge HELD mean 3.20 (JUDGE.md).

## Palette / heights

Wall [0.5, 0.28, 0.2, 1], roof [0.3, 0.3, 0.28, 1], accent [0.16, 0.2, 0.24, 1], texture brick.
Wall material carries baseColorFactor (stage-3 write) so brick/wood does not
render pale. Eave 11.8 m, total 14.2 m (documented size /
photo proportion).

## Gaps

Stage-5 fix built, pending independent re-judge; outline rear is stepped/notched (wrong-shape) so main block regularised to bbox, portico projection retained; lucarne placement approximate.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3, features 3, materials/color 3.5, footprint fit 3); footprint_problem `wrong-shape`. Full review in `JUDGE.md`. Rectangular 3-storey brick block, tetrastyle portico (4 columns in script), stone basement/trim and bay rhythm are recognisable and match photo massing. Largest discrepancy: signature Beaux-Arts detail — portico entablature reads as a floating slab on thin columns, roof is a shallow hip with no visible deck, and the three circular lucarnes are discs embedded in the slope rather than hooded openings above the cornice on the front. Attic/stringcourse windows weak. Fix round: thicken columns/entablature, add roof deck, move lucarnes to front above cornice with hoods.

## Stage-5 fix (held pending re-judge)

Thickened portico: columns r=0.5 with base/capital blocks, three-tier entablature (architrave 8.2-8.6, deep frieze 8.6-9.5, projecting cornice 9.5-9.85 m). Hip truncated (top 13.8 m, inset 6.5) to a visible flat roof deck slab with trim coping strips. Three lucarnes rebuilt as hooded circular openings on the front above the cornice (wall cheeks to 12.85 m, gable hood to 13.55 m, disc window on the front face), no longer discs embedded in the slope. Attic windows enlarged/regularised (1.1 m, 9.6-11.35 m) and stringcourse thickened. Regular window sizes/heights kept throughout; wall material carries baseColorFactor (texture/wall colour from stage 3, write stage 5). Rebuilt `candidate.gltf` = `rounds/stage-5.gltf` (byte-identical, cmp-checked) and re-rendered `render.png`. Scores above are the stage-3 judge scores, unchanged; no new score claimed pending independent re-judge.
