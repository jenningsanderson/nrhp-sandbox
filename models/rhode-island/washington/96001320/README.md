---
nrhp_ref: '96001320'
name: Gardner, R. R., House
state: rhode-island
county: Washington
city: South Kingstown
address: 700 Curtis Corner Rd.
gers_id: f0d19b7f-dd02-4616-abcc-28b3f3550339
overture_version: 2
status: held
lon: -71.5317693
lat: 41.4532085
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001320.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001320.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001320
sculpt: sculpt.py
anchor:
  lon: -71.5317693
  lat: 41.4532085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000859a7c0e07e251c0638bee6a03ba4440f60da72707e251c087eb072b04ba4440fce483f906e251c0d4e4733804ba4440503f034507e251c01586127706ba4440de66e03609e251c0568f45e405ba4440f0479bf408e251c0818af4ec03ba44406c0abf2f09e251c0e0922ddc03ba444025ff380609e251c0dbef9aa102ba4440f5ea2d2f0ae251c0641b5d4a02ba444060144e1c0ae251c0646314ba01ba44405f6dd62a0be251c0294b636a01ba4440000979f30ae251c08f5ec3c2ffb94440556ccceb08e251c089111d5d00ba444073b389dd08e251c08987e6f0ffb944400ec63eb706e251c053b6a39300ba444050e3defc06e251c0586da3a602ba44402cae3b2707e251c09f330e9a02ba44406781d14007e251c0ec12d55b03ba4440859a7c0e07e251c0638bee6a03ba4440
  bbox:
  - -71.5319316
  - 41.4531177
  - -71.5316599
  - 41.4533223
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-shape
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
  sculptor_agent: bbba6410-f327-4d28-9498-0ad0f06d0ea7
  judge_agent: d04d2671-5bd4-4207-b18d-ebf1b272e6e4
  fix_agent: eb0309b4-c1a6-4403-b4aa-4a4caaa4509f
  rejudge_agent: 65d2b58a-ee78-4671-8b1e-4d989192c3a0
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001320 — Gardner, R. R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && ~/.local/bin/uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- R.R. Gardner House 1896 Queen Anne: 3-by-4 bay 2.5-story cross-gable facing north, large exterior fieldstone chimney east, pedimented north facade gable patterned shingles floral carving/date 1896 (plain band, no text) wood X between gable windows, pedimented east/west cross-gables pattern shingles, full porch facade wrapping east first bay turned posts brackets hipped roof modillion frieze balustrade granite steps, entrance westernmost bay extra-wide panelled door, bay windows first-floor facade, SE sunroom plate glass, early-20c 2-story flank-gable ell rear SW + 1-story 2-bay garage south, granite foundation clapboard/shingle asphalt roof, 1/1 6/6 paired sash shutters. Photo1 facade/porch/garage. Barn SE, schoolhouse west, sheds south (not modelled).

## Match decision

REASSIGNED outside top candidates: all top-5 score0 106-132m (8b6cd643 SE barn, b5601327/a692e65d west schoolhouse duplicates, sheds) rejected. Chosen f0d19b7f v2 area280m2 merged house+ell+garage NW cluster, barn SE and schoolhouse W convergent with text; overlapping duplicate 64e62fe2 rejected as duplicate fragment. Assessor first-floor 1841sqft+porch/garage supports merged area. Identity held/provisional.
Chosen GERS f0d19b7f-dd02-4616-abcc-28b3f3550339 (Overture version 2).
Anchor = footprint ring vertex-mean (-71.53176929, 41.45320853), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/cross-gable top 10.2m 2.5-story Queen Anne photo; Overture h4.9 rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (2026-12-31, judge fixes applied; still held)

Explicit white clapboard, contrasting patterned-shingle accent gables, white
trim, granite-grey foundation base colours; walls panelized, openings proud.
Cross-gables rebuilt as pedimented shingle gable walls intersecting main roof
(roof-material slab removed); facade gable windows, wood X and plain date band
added. Wrap porch (hipped roofs facade+east bay, posts, brackets, frieze,
balustrade, granite steps), paired sash + shutters, facade bay windows,
extra-wide door, glazed SE sunroom, ell enclosed porch modelled; garage
closed with two panelled doors (no hollow void; not visible in facade render).
House/ell/garage are distinct volumes in sculpt.py within the unchanged
merged footprint/GERS/anchor. Facade-facing render.png. Held, publishable
false, no score.

## Stage-7 fix (2026-12-31, second fix iteration; still held)

Stage-5 re-judge headline addressed: oversized dark cross-gable roof mass
swallowing the pedimented patterned-shingle gables. The two full overlapping
roof rectangles are replaced by a true valley-cut cross-gable: main ridge
9.6 m, cross ridge lowered 9.9 -> 9.0 m and narrowed (v 0.8..6.2 ->
1.3..5.7), overhangs 0.35 -> 0.18 m, each roof plane clipped to its visible
upper-envelope part along valley lines from the shared eave corners to where
the cross ridge meets the main slopes. Pedimented shingle gables (facade,
rear, east/west cross) are now fully exposed accent triangles with trim rake
boards, horizontal shingle-course lines, a full-width pediment base band and
a date band sized inside the facade pediment; cross-gable windows sized
inside the narrowed pediments. Ell/garage/porch roof overhangs and ridges
trimmed slightly. Stage-5 base colours, panelization and opening offsets
kept; footprint/GERS/anchor unchanged (merged house+ell+garage identity
still provisional, barn/schoolhouse/sheds not modelled). Candidate =
rounds/stage-7.gltf (hash-matched), facade render.png viewed vs nomination
photo. Held, publishable false, no score.

## Stage-9 fix (2026-12-31, final fix iteration; still held)

Stage-7 re-judge headline addressed: overscaled dark roof planes, smooth
east chimney slab and black porch base dominating the light Queen Anne
facade. Main ridge lowered 9.6 -> 9.3 m, cross ridge 9.0 -> 8.7 m and
narrowed (v 1.3..5.7 -> 1.45..5.55), roof/porch overhangs 0.18 -> 0.08 m
(ell/garage 0.10 m, ridges trimmed), valley-cut geometry recomputed so
the pedimented shingle gables stay fully exposed; gable windows, wood X
and plain date band resized inside the lowered pediment. Roof tone
lightened 0.30 -> 0.55 medium-grey asphalt toward the nomination photo
(accent 0.38 -> 0.48 toward its light patterned shingles/fieldstone;
wall/trim colours and panelization kept). The porch deck/base and
foundation bands, in that tone, now read as the documented
random-ashlar granite grey instead of near-black. East fieldstone
chimney slimmed 1.2 -> 0.95 m, top 10.65 -> 10.0 m, with stepped
plinth/eave shoulder, light mortar coursing bands, staggered stone
joints on the east face, projecting cap slab and flue block.
Footprint/GERS/anchor unchanged (merged house+ell+garage identity still
provisional, barn/schoolhouse/sheds not modelled). Candidate =
rounds/stage-9.gltf (hash-matched), facade render.png viewed vs
nomination photo. Held, publishable false, no score.

## Judge reviews

# Judge — 96001320 Gardner, R. R., House

Final scores: 2.5/2/2.5/2.5/3 = 2.5
Verdict: HELD
Largest discrepancy: The Queen Anne cross-gable facade, pedimented patterned-shingle gables and wrap porch are not legible — the render is a dark intersecting roof mass with a hollow garage and clipped sunroom.
footprintProblem: wrong-shape

## Justification
- Massing (2.5): Section 7: "3-by-4 bay, 2-1/2-story, cross-gable" house, east exterior fieldstone chimney, rear SW 2-story flank-gable ell + 1-story 2-bay garage. Volumes/chimney are present, but the E-W cross-gable is built as a roof-material wall band producing an oversized dark slab; roof intersections swallow the gable pediments seen in photo 1.
- Openings (2): Paired 1/1 and 6/6 sash, shutters, bay windows, westernmost extra-wide door and SE plate-glass sunroom are documented. Visible elevations are largely blank; the few windows/sunroom are bowtie-clipped, shutters/bays are not readable, garage opening is a hollow triangular void.
- Features (2.5): Full facade porch wrapping east bay (turned posts, brackets, hipped roof, modillion frieze, balustrade, granite steps), floral carving/date 1896, wood X in gable. Porch is only flat roof + thin posts at the render edge, no balustrade/frieze legibility; date/X/patterned shingles absent as readable features.
- Materials (2.5): Clapboard + decorative shingle, granite foundation, asphalt roof, fieldstone chimney. Walls render beige with no clapboard/shingle distinction (no wall base colour in glTF), chimney is smooth brown, foundation band token.
- Footprint (3): README identity provisional/reassigned; chosen 280 m2 footprint merges house+ell+garage, barn/schoolhouse/sheds excluded. Convergence is plausible but merged shape cannot separate house/ell/garage cleanly, hence wrong-shape.

## Regression / detail pass
Over-complicated roof geometry creates silhouette errors (dark slab cross-gable, hollow garage) while regular paired-window/shutter rhythm is lost/clipped. No spire/statue error; porch detail regressed to posts-only.

## Concrete fixes
1. Rebuild cross-gables as true pedimented gable walls (patterned-shingle colour/texture, date band, wood X) intersecting a clear main roof; remove roof-material wall band.
2. Model wrap porch on facade+east bay with hipped roof, posts, brackets, frieze and balustrade facing the render camera; add granite steps.
3. Fix window plane offsets (bowtie clipping), add paired sash + shutters, facade bay windows, extra-wide door and glazed SE sunroom; close garage with proper doors/walls.
4. Explicit white clapboard, contrasting shingle gables, granite foundation and fieldstone-textured east chimney colours.
5. Split/annotate merged footprint volumes so house, ell and garage footprints match the 280 m2 polygon without overlap voids; facade render for re-judge.

## Independent re-judge — stage-5
Re-judge scores: 3/3.5/3.5/3/3 = 3.2
Verdict: HELD
Largest discrepancy: The oversized dark cross-gable roof mass still swallows the pedimented patterned-shingle gables, so the Queen Anne roofscape reads heavier and less articulated than in the nomination/photo.
footprintProblem: wrong-shape
Justification: Massing 3 — Section 7's 3-by-4-bay 2.5-story cross-gable house with large east exterior chimney, rear ell and garage is present and the stage-3 roof-material wall slab is removed, but intersecting roof planes dominate, the facade pediment is partly buried, and ell/garage are not legible in the facade render. Openings 3.5 — paired sash with shutters, facade bay windows, extra-wide western door and glazed SE sunroom now read with no bowtie clipping, fixing stage-3's blank/clipped elevations; gable windows' white frames are crude. Features 3.5 — wrap porch with hipped roof, posts, balustrade, frieze and granite steps, plus facade-gable wood X and plain date band, are now modelled (stage-3 posts-only porch fixed); brackets/turned-post and floral-carving detail remain token. Materials 3 — explicit glTF base colours verified (white clapboard wall, white trim, dark roof, brown accent for shingle gables/chimney), ending the uniform beige of stage 3, but shingle-vs-clapboard contrast is a flat brown, the fieldstone chimney is smooth brown, and the foundation band is dark rather than granite-grey. Footprint 3 — the 280 m2 merged house+ell+garage polygon is plausible (barn/schoolhouse/sheds excluded, assessor area supportive) but still merges three volumes into one wrong-shape outline with identity provisional. No new over-complication beyond the roof intersections; candidate hash-matches rounds/stage-5.gltf.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3/3 = 3.3
Verdict: HELD
Largest discrepancy: The valley-cut now exposes the pedimented shingle gable, but the overscaled dark roof planes, smooth east chimney slab and black porch base still dominate the light Queen Anne facade in the nomination photo, within a merged provisional footprint.
footprintProblem: wrong-shape
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5 — Section 7's 3-by-4-bay 2.5-story cross-gable house with large east exterior chimney, rear ell and garage reads better than stage-5: the true valley-cut, lowered/narrowed cross ridge and reduced overhangs leave the facade (and partly the side) pedimented patterned-shingle gables fully exposed with rake trim, course lines and base band, fixing the stage-5 headline, but roof mass remains disproportionately tall/dark against the walls, the chimney is an oversized smooth slab, and ell/garage are not legible in the facade render. Openings 3.5 — paired sash with shutters, gable windows flanking the wood X, extra-wide western door and glazed SE sunroom are proud and unclipped with no regression from stage-5; first-floor facade bay windows read nearly flat behind the porch and gable-window frames/X are crude and cluttered. Features 3.5 — wrap porch with hipped roof, posts, balustrade, frieze band and granite steps, plus exposed pediments, wood X and plain date band, are legible; turned posts/brackets, modillions and floral carving remain token and the blank date band is over-prominent. Materials 3 — white clapboard, contrasting shingle-gable accent, white trim and dark asphalt roof are distinct, but the accent/chimney brown is far darker than the photo's light patterned shingles/fieldstone, the chimney has no stone texture, and foundation/porch base renders near-black rather than granite grey. Footprint 3 — candidate hash-matches rounds/stage-7.gltf and the 280 m2 merged house+ell+garage polygon remains plausible with barn/schoolhouse/sheds excluded, but identity is still provisional/reassigned and one merged outline cannot cleanly separate the three volumes, hence wrong-shape; no new over-complication or silhouette regression beyond the retained roof/chimney scale.

## Independent re-judge — stage-9
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: The lightened roof and grey porch base help, but the still-overscaled cross-gable roof mass and single dark-brown accent for patterned shingles, shutters and fieldstone chimney keep the facade heavier and less differentiated than the documented light Queen Anne house, within a merged provisional footprint.
footprintProblem: wrong-shape
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5 — candidate hash-matches rounds/stage-9.gltf (sha256 4b9c35b5…481a); Section 7's 3-by-4-bay 2.5-story cross-gable house, large east exterior chimney, full facade porch wrapping the east bay, rear ell and garage are present, and lowered ridges/narrowed cross-gable/reduced overhangs improve on stage-7 with the pedimented gable still fully exposed and no regression, but roof planes remain disproportionately large against the two wall storeys and ell/garage are barely legible in the facade render. Openings 3.5 — paired sash with shutters, gable windows flanking the wood X, western extra-wide door and first-floor windows are proud and unclipped as at stage-7; second-floor paired windows/shutters are overscaled and dark, facade bay windows read nearly flat behind the porch, and the SE sunroom glazing is not legible from this view. Features 3.5 — wrap porch with hipped roof, posts, balustrade, frieze band and granite steps, exposed pediment, wood X and plain date band remain legible; turned posts/brackets, modillion frieze and floral carving are token, and the X/date treatment is crude. Materials 3.5 — verified glTF base colours (wall 0.93/0.91/0.86, roof 0.55/0.53/0.50, trim 0.96/0.94/0.90, accent 0.48/0.40/0.33): medium-grey asphalt and granite-grey porch base/foundation fix stage-7's near-black base and dark roof, and the slimmed east chimney now has coursing bands, stepped shoulder, cap slab and flue, but one flat brown accent conflates patterned shingles, louvered shutters and fieldstone, coursing reads as white stripes rather than stone joints, and clapboard has no texture. Footprint 3 — the 280 m2 merged house+ell+garage polygon remains plausible with barn/schoolhouse/sheds excluded, but identity is still provisional/reassigned and one merged outline cannot cleanly separate the three volumes, hence wrong-shape. No new over-complication or silhouette regression versus stage-7; mean 3.4 fails the 3.5 pass bar despite no category below 3.
