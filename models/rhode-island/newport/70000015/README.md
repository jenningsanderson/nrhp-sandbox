---
nrhp_ref: '70000015'
name: Sherman, William Watts, House
state: rhode-island
county: Newport
city: Newport
address: 2 Shepard Ave.
gers_id: 4a7b89ce-716a-4f15-baea-151c12f57292
overture_version: 3
status: finished
lon: -71.3040831
lat: 41.4701515
eave_height_m: 9.2
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000015
sculpt: sculpt.py
anchor:
  lon: -71.3040831
  lat: 41.4701515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000a4e194b979d351c0bb4f447529bc4440696dbf2179d351c0c31e245525bc4440d1d446d073d351c0ce50dcf126bc44402a4bbe2374d351c098a7734529bc4440d604acb074d351c0f17cab1a29bc444000c974e874d351c0d834a5ab2abc4440e810dd5875d351c09745178a2abc4440ed88f9a875d351c019a831c62cbc4440ef213c3572d351c0231631ec30bc4440142c692071d351c016d8086932bc4440192b20a372d351c06e73be3335bc44406b51555774d351c075c69c0c33bc4440830651ad74d351c0b63f619a33bc44403be1253875d351c09f1738ea32bc4440e85894c874d351c0fe39162532bc4440f3e670ad76d351c0176eafbb2fbc4440c3d89d4976d351c01e8d43fd2ebc4440a5468dae77d351c03040ec962ebc444063b323d577d351c070cd1dfd2fbc444057ff31be79d351c0acd161742fbc4440bcc73e6d79d351c0d13deb1a2dbc4440446392367ad351c0cbdcd7dc2cbc444074a213f879d351c037f5262b2bbc4440a4e194b979d351c0bb4f447529bc4440
  bbox:
  - -71.3043343
  - 41.4698893
  - -71.3037797
  - 41.4703736
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 783ccb3d-2719-4799-9c8f-a91d703a1657
  judge_agent: 6d30f998-e2da-467f-b2d9-0ae56d16aea7
  fix_agent: 567c985f-892d-4604-a3e6-e06f0b44428d
  rejudge_agent: f4b5efd0-1873-46e4-89db-4476f585bcd7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000015 — Sherman, William Watts, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone exit 0 and hash-equal 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'large asymmetrically-massed L-shaped two-and-one-half story stone and frame structure with a tall main gable roof and a massive subsidiary front gable'; 'about 60 feet wide and 36 feet deep, with an ell at the southeast corner'; first story pink granite random ashlar, orange sandstone trim, casement window-walls; upper frame/shingle; 'large square fluted red-brick chimney' + very tall west chimney; half-timbered panels with red stucco; low porte-cochere on front gable. Photos confirm tall gables, banded casements, massive chimneys.

## Match decision

score 73.9 dist 13.6 m name 'William Watts-Sherman House' polygon-overlap 1.00 but area 1070.4 m2 / 46x53 m = merged additions, far larger than documented 18.3x11 m house; documented main house inset in west portion, flag too-big/one-of-several, provisional placement.
Chosen GERS 4a7b89ce-716a-4f15-baea-151c12f57292 (Overture version 3, release 2026-12-16.0),
score 73.9, dist 13.6 m, area 1070.4 m2,
evidence ['dist 13.6m', 'polygon-overlap 1.00 of footprint', "name-sim 0.70 'William Watts-Sherman House'"], Overture name 'William Watts-Sherman House'.
Anchor = footprint ring vertex-mean (-71.30408309, 41.47015147), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor on every
   material, panelized walls/roofs, opening planes proud of walls.
Heights: eave 9.2 m, total 14.5 m — 2.5-story stone/shingle house, tall gables; Overture h7.0 low for merged footprint.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks. Held, publishable false, awaiting independent judge.

## Stage-5 fix (judge 3.00 HELD, too-big)
Rebuilt at documented 60x36 ft (18.3x11.0 m) main house + 3.7 m SE ell, inset
in the west portion of the 1070 m2 merged footprint; placement within the
merged footprint is PROVISIONAL (labelled, unverified) and the too-big flag
is kept. Subsidiary front gable now within the documented rectangle (model
bbox ~15.3x18.3 m + documented porte-cochere projection, was ~24x22 m).
Rear (east) and side elevations fenestrated both floors, rear dormer added.
Colours: pink-granite first story, orange-brown shingle upper/string course,
red-stucco half-timber panels, red-brick fluted chimney, stone texture --
within the 4-material (wall/roof/accent/trim) limit. Candidate =
`rounds/stage-5.gltf`, md5 9d2f1569f48ec5332850289701751b33, standalone
exit 0, renders verified. Awaiting re-judge, held, publishable false.

## Stage-7 fix (re-judge 3.20 HELD, too-big, provisional placement)
Documented inset kept unchanged (60x36 ft / 18.3x11.0 m main house + 3.7 m
SE ell, west portion of the 1070 m2 merged footprint; no GERS/footprint/
anchor change, too-big flag kept). Placement evidence, quantified in the
sculpt frame (u east-ish at 11 deg, v north-ish, metres from anchor):
merged footprint spans u -21.3..27.7, v -25.5..20.7; model main house
u -15..-4, v -9.15..9.15, front gable to u -15.6, porte-cochere to
u -18.1, ell east to u -0.3. West front sits 2.2-6.3 m inside the merged
outline's west edge (u -17.2 at v 0.5..8.6, u -21.3 at v -5..0.5), i.e.
inset from the street-side edge rather than filling the merged additions;
south and ell corners fall inside the outline, while the north-east main
corner (u -4, v 9.15) crosses the outline's north notch (boundary
v ~7.4 at u -4) — the merged outline is additions, not the 1875 house,
so exact placement remains PROVISIONAL/unverified and is labelled as
such; no evidence in the nomination fixes the house within the merged
polygon beyond west-front/SE-ell orientation, which the model follows.
Colours separated as explicit materials (no pink/tan wash): pink granite
first story (stone texture, baseColorFactor 0.82/0.60/0.56), orange-brown
shingle upper walls/gables (0.56/0.34/0.18), orange sandstone trim
(0.88/0.53/0.23: string + sill courses, corner quoins, chimney caps),
red stucco half-timber panels (0.56/0.15/0.12: four panels dividing the
front-gable second-floor window tier per Section 7, plus upper side-wall
panels), warm-beige triangular stucco panels flanking the third-story
front windows (0.90/0.76/0.53), red-brick chimneys (0.68/0.31/0.20) with
proud dark fluting grooves on all four faces of the square stack, dark
timber half-timbering/bargeboard/mullions (0.24/0.15/0.09), dark roof and
glass. All panels/bars proud of wall/glass; walls panelized (~0.9 m);
stone texture is a valid embedded JPEG multiplied by the granite colour.
Openings subdivision legible: proud timber 3-light + transom grids on
west window-walls, front-gable banded casements, north/south casements,
and rear/ell glazing. Porte-cochere gained timber fascia, sandstone
capitals/bases. Candidate = `rounds/stage-7.gltf`, md5
dbd3497ac925fbd072a482019c7c1969, standalone exit 0 (python3 and
`uv run python sculpt.py`), hash-equal verified; facade/iso render
`render.png` md5 03e6044291b4afa859c976a5a8660b75 (pipeline renderer,
6684 triangles, 9 explicit materials). Awaiting independent re-judge,
held, publishable false.

## Stage-9 fix (re-judge stage-7 3.40 HELD, too-big, provisional placement)
Placement shift within the merged footprint: the whole documented house
(60x36 ft / 18.3x11.0 m main + 3.7 m SE ell, unchanged; no GERS/footprint/
anchor change) is shifted 6.0 m south in the sculpt frame, main house
now u -15..-4, v -15.15..3.15, front gable to u -15.6, porte-cochere to
u -18.1, ell east to u -0.3 / v -15.15..-10.5. Documented plausibility:
Section 7/8 record a long low service wing added c.1920 on the NORTH
side and later rear additions, i.e. the merged outline's north/east bulk
is additions and the 1875 house sits to the south-west; the shift follows
that. Quantified: 100% of sampled model-plan points (0.25 m grid over
main + ell + porte-cochere) now fall inside the merged outline, vs 89.6%
at stage-7, and no corner crosses the north notch (north-east corner
v 3.15 vs notch boundary v ~3.7 at u -4). Placement remains
PROVISIONAL/unverified and labelled as such; too-big flag kept.
Side elevations rebuilt as grouped casement window-walls (Section 7),
not uniform tall windows: south 4-light + 3-light first-story groups,
3-light + pair + small single above; north 3 + 4 below, pair + small
single + 3 above (asymmetrical rhythm); rear east grouped pairs/triple
of varied heights, ell paired casements; west window-walls tightened to
pairs/triple. All sandstone-framed, glass + timber casement bars/transoms
proud of the walls. North/south gable triangles detailed (were blank
shingle): grouped 3-light attic casements + small flanking squares,
half-timber centre post/collar/diagonal braces/diamond motif, warm-beige
stucco triangles flanking, red stucco apex panel, shingle coursing
narrowing up the triangle. Pink granite is now random ashlar, not
checker tile: plain wall texture plus geometric mortar joints (varied
course heights, irregular staggered verticals, darker pink-brown mortar
material) on every first-story face, proud of granite, behind glass/trim.
Shingle upper walls gained coursing shadow-lines every 0.55 m on all
faces plus decorative cut-shingle diamond bands (alternating warm-beige/
red, Section 7 "shingles cut in various decorative shapes") on west,
south, north, east and the front gable. Dormers rebuilt custom:
shingle cheeks/front (no granite-pink tone), dark gable caps, glass with
timber bars, bodies buried into the roof slopes so no shard pokes
through the rear slope. Bargeboards are continuous clean sloped timber
strips (single quads, no stepped boxes) on the subsidiary front gable,
both main gables and the ell gable, with apex finials. Explicit
baseColorFactor on all 11 materials (stage-7 documented colours kept,
plus mortar/shingle-course tones); walls panelized, all detail proud.
Candidate = `rounds/stage-9.gltf`, md5 3e1654a98dccc01c48f018026d3ae037,
standalone `python3 sculpt.py` exit 0, rebuild hash-equal verified;
facade sheet (west/south/north/east/iso, own orthographic renderer)
`render.png` md5 638b68dc06b2105078c8a3be3b018354, 16376 triangles,
11 explicit materials. Awaiting independent re-judge, held,
publishable false.

## Stage-10 fix (FINAL round; re-judge stage-9 3.40 HELD, too-big)
Placement/GERS/footprint/anchor unchanged: documented house kept at the
stage-9 6.0 m south shift inside the 1070 m2 merged footprint, placement
still PROVISIONAL/unverified and labelled as such (footprint fit capped;
not fixable by sculpting), too-big flag kept. Sampled plan points over
main + widened front gable + enlarged porte-cochere + ell + chimney +
south pent remain 100% inside the merged outline (0.25 m grid).
(1) Texture: invalid TEXTURE="stucco" replaced with valid
plain_texture kind "ashlar" (large granite blocks, not flat solid);
geometric joints rebuilt as larger irregular random-ashlar blocks
(varied course heights, long staggered blocks, pale mortar, alternating
darker/lighter pink granite block-tone plates) so the first story reads
as pink granite ashlar, not regular pink brickwork.
(2) Very tall west chimney carried to the ground (was a plain red slab
ending at the eave): 1.55 m square red-brick stack on a stone plinth,
five stacked recessed panels in dark timber frames with red inner
panels and alternating beige/red diamonds on the west and south faces,
brick band courses, corbelled cap. Porte-cochere enlarged to a bold
gabled composition centred on the front gable (6.2 m wide, 2.5 m deep,
pitched shingle roof, front gablet with red half-timber panel, barge
strips, finial, stone piers, timber posts/beams/joists/brackets,
entrance steps, lantern; was a small flat slab).
(3) Subsidiary front gable strengthened ("massive", "wide and boldly
designed"): widened 7.5 -> 9.0 m, projected 0.5 m further west, eave
10.5 m / peak 14.6 m; long horizontal casement bands strengthened
(three 1.8 m second-story lights divided by four NARROW red-stucco
half-timber panels, four third-story lights, strong timber rails
top/bottom of both tiers, beige triangles flanking). South pent/skirt
eave added across the south elevation below the gable (sloping shingle
pent, timber fascia, corbels, end cheeks; south photo).
(4) Decorative cut-shingle diamond band toned down (smaller beige/
dark-brown diamonds, wider spacing, no red); ell gable detailed
(attic casement pair, half-timber post/collar/diagonals, beige
triangles, red apex panel, coursing; was blank); distinct grey-pink
stone foundation course with orange sandstone water table proud of
the granite on every face (gap at the entrance).
Kept verified-good stage-9 work: grouped casement window-walls,
gable-triangle detail, continuous bargeboards, shingle-cheeked
dormers, documented colour separation; explicit baseColorFactor on
all 14 materials, walls panelized, openings/detail proud.
Candidate = `rounds/stage-10.gltf`, sha256
8521233f0e20c07d450a8a182cd4b7a109fbdeef471804ac294a9bf5c2105276
(md5 199f7bec4c1289ae345b6e0e862c3f8c), verified `rm candidate.gltf &&
~/.local/bin/uv run python sculpt.py` exit 0 and `cmp` byte-identical
to the round file; facade sheet (west/south/north/east/iso, own
orthographic renderer) `render.png` sha256
e934e11284ff0c30d4ab869e6c2a77af17fd3afb82a83826e01411d1078e12b5,
visually checked against nomination photos, 16707 triangles,
14 explicit materials. Held, publishable false, awaiting independent
re-judge; no score claimed.

## Judge reviews

# JUDGE — 70000015 Sherman, William Watts, House (Newport tranche N3, independent judge)

Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Model (~24x22 m, blank rear wall) far exceeds documented 60x36 ft house + SE ell and sits provisionally in the west of a 1070 m2 merged footprint.
footprintProblem: too-big

Scores are Massing/Openings/Features/Materials/Footprint-fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Method: candidate hash verified = rounds/stage-3.gltf; README match/evidence and nomination Section 7 + photos in cache-newport-3 read; own z-buffer renders at az 0/90/180/270 + iso 35/215 (cache-newport-3/judge-renders/70000015-z.jpg) compared with nomination photos. Judge did not sculpt this model.

Identity name-matched ('William Watts-Sherman House') but footprint 1070.4 m2 / 46x53 m is merged additions, flagged too-big; placement provisional. Candidate hash = rounds/stage-3.gltf (md5 b2fc29ce...).
Massing/roof 3: tall main gable + subsidiary front gable, stepped roof and ell suggested; overall bulk too large and rear (az270) is one blank wall under a slab roof.
Openings/bays 3: front casement bands in the subsidiary gable and grouped first-storey casements read; side/rear openings sparse-to-blank, window-wall grouping simplified to regular tall windows.
Features 3.5: porte-cochere slab on posts, half-timber strips, small dormer, two massive chimneys (fluted red-brick stack not red/fluted).
Materials 3: stone ground floor + brown shingle upper explicit, but pink granite reads plain tan, orange sandstone trim and red/beige stucco half-timber panels not coloured as documented.
Footprint fit 2.5: documented house is 18.3x11 m + 3.7 m ell; model bbox ~24x22 m does not inset to that scale, and west placement within the merged footprint is unverified.
Stage-5 fix list: (1) rescale/reposition to documented 60x36 ft + SE ell within the merged footprint with placement evidence; (2) window the rear/side elevations; (3) pink granite, orange trim, red stucco panels, red-brick fluted chimney.

## Independent re-judge — stage-5 (stage-3 rematch for Touro)

Re-judge scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Placement within the 1070 m2 merged footprint is provisional/unverified, and documented colours do not separate: red-stucco half-timber panels and red-brick fluted chimney read pink/tan; porte-cochere is only a slab.
footprintProblem: too-big

Candidate = rounds/stage-5.gltf (stage-5), md5 9d2f1569f48ec5332850289701751b33, hash-equal verified.
Method: candidate md5 verified hash-equal to claimed round; README evidence/match read; nomination Section 7 text + photos in cache-newport-3 read/viewed; own C z-buffer facade renders az0/90/180/270 + iso35/215 (cache-newport-3/rejudge-renders/70000015-rejudge.jpg) compared with photos/text. Judge did not sculpt these models. Scores Massing/Openings/Features/Materials/Footprint-fit; PASS bar mean>=3.5, none<3, footprint>=3.
Identity name-matched; footprint ~1084 m2 / 46x53 m merged additions, too-big flag correctly kept, placement labelled provisional.
Massing/roof 3.5: documented 60x36 ft (18.3x11.0 m) main house + 3.7 m SE ell inset in west portion, tall main gable + subsidiary front gable within rectangle, stepped roof; asymmetry simplified.
Openings/bays 3: front banded casements and casement window-walls suggested, rear/side elevations now fenestrated both floors with rear dormer; side/rear openings are regular tall windows, not grouped casements.
Features 3.5: porte-cochere slab/posts, half-timber panels, small dormer, massive chimneys with fluting strips; porte-cochere and bargeboard detail weak.
Materials 3: pink-granite first story and orange-brown shingle upper present (provisional colours within 4-material limit), but orange sandstone trim, red/warm-beige stucco panels and red-brick chimney not distinctly coloured.
Footprint fit 3: documented-scale inset in merged footprint is the right treatment and too-big is flagged, but west placement is unverified/provisional.

## Independent re-judge — stage-7

Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Placement within the 1070 m2 merged footprint remains provisional/unverified (north-east main corner crosses the outline's north notch), and the side elevations are dominated by a blank shingle gable triangle with uniform tall windows rather than grouped casement window-walls.
footprintProblem: too-big

Candidate = rounds/stage-7.gltf, md5 dbd3497ac925fbd072a482019c7c1969, hash-equal verified (sha256 54437039532d669c2ddacbcd4814e298ab273ac212c0c5c94436bc2edcb8594b); README stage-7 claims checked against the file. Method: nomination Section 7 text + photos in cache-newport-3 read/viewed; own z-buffer facade renders az0/90/180/270 + iso35/215 (cache-newport-3/rejudge7-renders/70000015-rejudge7.jpg, script rejudge7_70000015.py) compared with photos/text; material inventory read from candidate (9 explicit materials, 6684 triangles). Judge did not sculpt this model. Scores Massing/Openings/Features/Materials/Footprint-fit; PASS bar mean>=3.5, none<3, footprint>=3.
Identity name-matched; merged footprint too-big flag correctly kept. Provisional placement is honestly labelled and quantified in the README (west front inset 2.2-6.3 m from the merged outline's west edge, south/ell corners inside, north-east corner crossing the north notch disclosed, no nomination evidence fixing exact position) — honesty credited, but unverified placement caps footprint fit.
Massing/roof 3.5: documented 60x36 ft (18.3x11.0 m) main house + 3.7 m SE ell inset in the west portion, tall main gable + wide subsidiary front gable, stepped roof and small dormer read on the west front (az270); side views (az0/180) show an oversized blank shingle gable triangle and the stepped-down roof/ell asymmetry is simplified.
Openings/bays 3.5: subdivision now legible — proud timber 3-light + transom grids, front-gable second/third-story horizontal casement bands, fenestrated rear/side elevations both floors; but side/rear/first-story openings remain uniform spaced tall windows, not the documented grouped casement window-walls, and rear rhythm is overly regular.
Features 3.5: low porte-cochere on posts centred on the front gable with fascia and sandstone capitals/bases, half-timbering, beige triangular panels flanking third-story front windows, dormer, very tall west chimney and square fluted stack with proud grooves; porte-cochere still reads as a small slab, bargeboard silhouette is jagged/stepped, and a beige dormer shard pokes through the rear roof slope.
Materials 3.5: documented colours now separated as explicit materials and legible in renders — pink granite first story (0.82/0.60/0.56, stone texture), orange-brown shingle upper (0.56/0.34/0.18), orange sandstone trim (0.88/0.53/0.23 string/sill courses and quoins), red stucco half-timber panels (0.56/0.15/0.12) dividing the front window tier, warm-beige stucco triangles (0.90/0.76/0.53), red-brick chimneys (0.68/0.31/0.20), dark timber/roof/glass; granite texture reads pink checker/tile rather than random ashlar, shingle is flat with no decorative cut shapes, and the dormer is granite-pink.
Footprint fit 3: documented-scale inset in the merged footprint is the right treatment, too-big flagged, placement evidence quantified and provisional status honestly disclosed including the notch crossing; exact placement within the merged additions remains unverified, so no higher score.

## Independent re-judge — stage-9

Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Placement within the 1070 m2 merged footprint is still provisional/unverified — the 6.0 m south shift fits the documented house inside the additions outline but no evidence fixes its exact position; the very tall west chimney is a plain red slab ending at the eave and the porte-cochere remains a small slab, versus the ornate panelled chimney and bold front-gable composition in the photos.
footprintProblem: too-big
Stage-10 worthwhile: yes (model-bound fixes remain; placement itself cannot be verified from the nomination)

Candidate = rounds/stage-9.gltf, md5 3e1654a98dccc01c48f018026d3ae037, hash-equal to candidate.gltf verified (README claim correct). Standalone reproduction verified: sculpt.py copied to cache scratch with a pipeline copy, run no-args via ~/.local/bin/uv, exit 0, output byte-identical to candidate.gltf (cmp clean, same md5). Method: nomination Section 7/8 text + photos in cache-newport-3 read/viewed; own painter renders az0/90/180/270 + iso35/215 (cache-newport-3/rejudge9-renders/70000015-rejudge9.jpg) compared with photos/text and the sculptor render.png; material/texture inventory and footprint containment checked independently from the candidate and README WKB. Judge did not sculpt this model. Scores Massing/Openings/Features/Materials/Footprint-fit; PASS bar mean>=3.5, none<3, footprint>=3.
Identity name-matched; merged footprint too-big flag correctly kept, placement labelled provisional.
Massing/roof 3.5: documented 60x36 ft (18.3x11.0 m) main house + 3.7 m SE ell, tall main gable + subsidiary front gable, ell stepped down; but the subsidiary front gable reads narrow/small against the documented "massive"/"wide and boldly designed" two-story front gable, the main roof's documented step-down two-thirds along is absent, and there is no south pent/skirt eave as in the south photo.
Openings/bays 3.5: side/rear elevations are now genuinely grouped casement window-walls of varied group size/height (south 4+3 below, north 3+4, rear pairs/triple, ell pairs), all proud sandstone-framed with timber bars/transoms, and the north/south gable triangles carry grouped attic casements; west front banding is still sparse (red stucco panels wider than the casements they divide) and rear rhythm remains regular.
Features 3.5: clean continuous bargeboards with finials (no stepped jaggedness), custom shingle-cheeked dormers with no granite tone and no rear roof shard, half-timber gable diagonals/diamond, fluted square stack; but the porte-cochere is still a small flat slab on two posts and the very tall west chimney is a plain unpanelled red slab whose base stops at the eave line, far from the ornate panelled stack in the photos; ell gable triangle is blank.
Materials 3.5: documented colours separated as 11 explicit baseColorFactor materials (pink granite, orange-brown shingle, orange sandstone trim, red/warm-beige stucco, red-brick chimneys, dark timber/roof/glass), geometric random-ashlar mortar joints replace the checker tile, shingle coursing and decorative diamond bands present, walls panelized, detail proud; however TEXTURE="stucco" is not a valid plain_texture kind (brick/clapboard/ashlar/stone) and embeds a plain solid wall texture, the ashlar courses read as regular pink brickwork, coursing lines read clapboard-like, and the alternating red/beige diamond band is louder than documented decorative cut shingles. No distinct stone foundation course (granite first story runs to grade).
Footprint fit 3: south shift verified independently — 100% of sampled plan points (0.25 m grid over main + ell + front gable + porte-cochere) fall inside the merged outline at stage-9 vs ~91% at stage-7, no corner crosses the north notch, and the c.1920 north service wing / rear additions make a south-west siting plausible; exact placement remains unverified/provisional within a too-big merged footprint, so no higher score.
Stage-10 fix list (model-bound, one round left): (1) valid plain_texture kind (ashlar/stone) under the geometric joints; (2) panel/ornament the west chimney and carry it to the ground, enlarge/detail the porte-cochere; (3) widen/strengthen the subsidiary front gable banding and add the south pent eave; (4) tone down the diamond band, detail the ell gable.

## Independent re-judge — stage-10

Re-judge scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Placement within the 1070 m2 merged footprint remains provisional/unverified — the documented house fits wholly inside the additions outline at the stage-9 south shift, but no evidence fixes its exact position; secondarily the main roof's documented step-down two-thirds along is still absent and the north/south elevations carry oversized blank red panels.
footprintProblem: too-big

Candidate = rounds/stage-10.gltf, sha256 8521233f0e20c07d450a8a182cd4b7a109fbdeef471804ac294a9bf5c2105276, hash-equal to candidate.gltf verified. Standalone reproduction verified: sculpt.py copied to cache scratch (rejudge10-renders/repro/models/x, with pipeline copy and rounds/stage-3.gltf), run no-args via ~/.local/bin/uv, exit 0, output byte-identical to rounds/stage-10.gltf (cmp clean, same sha256). Method: nomination Section 7/8 text + photos in cache-newport-3 read/viewed; own z-buffer renders az0/90/180/270 + iso35/215 (cache-newport-3/rejudge10-renders/70000015-rejudge10.jpg) compared with photos/text and the sculptor render.png; material/texture inventory and footprint containment checked independently from the candidate and README WKB. Judge did not sculpt this model. Scores Massing/Openings/Features/Materials/Footprint-fit; PASS bar mean>=3.5, none<3, footprint>=3. Stage-10 is the FINAL round; this verdict ships as scored.
Identity name-matched; merged footprint too-big flag correctly kept, placement labelled provisional.
Massing/roof 3.5: documented 60x36 ft (18.3x11.0 m) main house + 3.7 m SE ell, tall main gable with detailed north/south triangles, subsidiary front gable now genuinely wide/bold at 9.0 m projecting west (az270), ell stepped down, and the south pent/skirt eave now reads below the south gable (az0, as in the south photo); but the main roof's documented step-down two-thirds along its length is still absent, and the overall asymmetry remains simplified against the photos.
Openings/bays 3.5: grouped casement window-walls on all elevations (south 4+3, north 3+4, rear pairs/triple, ell pairs), proud sandstone-framed with timber bars/transoms, grouped attic casements in the main and ell gables; front-gable banding strengthened — three long second-story lights divided by four narrow red-stucco half-timber panels, four third-story lights with beige triangles flanking, strong timber rails; rear rhythm remains regular and oversized blank red panels interrupt the north (two) and south (one) second-story walls.
Features 4: the stage-9 deficits are fixed and legible in own renders — the very tall west chimney is now panelled to the ground (five stacked recessed red panels with diamonds in dark frames on west and south faces, brick band courses, corbelled cap, stone plinth at grade, az270/az0), the porte-cochere is an enlarged gabled composition centred on the front gable (pitched roof, front gablet with red panel, posts on stone piers, steps), continuous bargeboards with finials, half-timber diagonals/diamond, shingle-cheeked dormers, detailed ell gable (attic pair, half-timber, beige triangles, red apex), fluted square stack; porte-cochere is still modest against the photo and the chimney diamonds are more decorative than documented.
Materials 3.5: TEXTURE="ashlar" is a valid plain_texture kind and the embedded wall texture is a real large-block ashlar pattern (128x128, non-flat; stage-9's was a single solid colour), geometric joints now form large irregular random-ashlar pink granite blocks with pale mortar and alternating granite tones — reads as granite ashlar, not pink brickwork or flat colour; documented colours separated as 14 explicit baseColorFactor materials (pink granite, orange-brown shingle, orange sandstone trim, red/warm-beige stucco, red-brick chimneys, dark timber/roof/glass, grey-pink foundation), diamond cut-shingle band toned to small beige/dark diamonds, distinct foundation course with sandstone water table proud on every face, walls panelized, openings/detail proud; shingle coursing lines still read clapboard-like and the orange trim framing every opening is louder than the photos.
Footprint fit 3: containment claim verified independently and stronger — 100% of the claimed-rectangle 0.25 m grid (main + widened front gable + enlarged porte-cochere + ell + chimney plinth + south pent, 4931/4931 points) and 100% of all 50121 model vertices in plan fall inside the merged outline from the README WKB; documented scale and south-west siting are plausible given the c.1920 north service wing, but exact placement within the too-big merged footprint remains unverified/provisional, so the score stays capped at 3.
