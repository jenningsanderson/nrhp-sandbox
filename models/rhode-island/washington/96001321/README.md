---
nrhp_ref: '96001321'
name: Willow Dell
state: rhode-island
county: Washington
city: South Kingstown
address: 2700 Cmdr. Oliver Hazard Perry Hwy.
gers_id: 91d66f1f-efbb-4df1-ad7e-2fda31b66d50
overture_version: 2
status: held
lon: -71.5502971
lat: 41.3966821
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001321
sculpt: sculpt.py
anchor:
  lon: -71.5502971
  lat: 41.3966821
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d731aeb838e351c0bd2bcc8cc8b244402a8c2d0439e351c0e3cb9fcac4b244404e62105839e351c05a44b9d9c4b24440f475cf7039e351c054a1269fc3b24440e92c0ec237e351c06c87d052c3b2444043194fa937e351c0722a638dc4b244409cc0745a37e351c02431f77fc4b244404966f50e37e351c0ff902342c8b244402b36412f37e351c07c0e2c47c8b24440965f611c37e351c0c3161637c9b244401308e00b38e351c06941de61c9b24440dd7e541e38e351c02239f471c8b24440d731aeb838e351c0bd2bcc8cc8b24440
  bbox:
  - -71.5503809
  - 41.3965858
  - -71.5502355
  - 41.3967707
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: bbba6410-f327-4d28-9498-0ad0f06d0ea7
  judge_agent: d04d2671-5bd4-4207-b18d-ebf1b272e6e4
  fix_agent: 1c74b31f-07b2-44a9-b01c-ebc473126f82
  rejudge_agent: beff92f2-527c-41e7-8b72-afb2ecac8d58
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001321 — Willow Dell

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && ~/.local/bin/uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Willow Dell/Weeden Farm 1752: 1.5-story flaring gambrel main block faces east, large brick center chimney corbelled cap, 5-bay facade center entrance 5-light transom plain pilasters fluted caps, natural wood shingles painted trim, 12/12 and 6/6 sash, three dormers (SAH/photo), 19c 2-story 3-by-2 rear west ell, 1945 1.5-story gambrel south ell shed porch set back from facade, granite/stone foundation asphalt roof. Photo1 view NW facade: long shingled facade, dormers, south ell/arch. Stable east, garage west, cow barn/barn-garage SW (not modelled).

## Match decision

Chosen 91d66f1f v2 score14.7 dist25.3m area158m2 N-S long footprint = main+south ell merged, east facade convergent. Nearest 09c77fc9 (E-W, score25.7 dist14.3) rejected as west ell/stable-or-outbuilding ambiguous, not main east-facing block; 44a6d906 The Barn SW rejected. West ell not modelled. Identity held/provisional.
Chosen GERS 91d66f1f-efbb-4df1-ad7e-2fda31b66d50 (Overture version 2).
Anchor = footprint ring vertex-mean (-71.55029711, 41.39668215), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/gambrel top 8.2m 1.5-story gambrel photo; Overture h5.0 rejected as total.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (2026-12-31, judge fixes applied; still held)

Explicit weathered wood-shingle wall, painted white trim, dark glazing/brick,
stone-grey foundation base colours; walls panelized, openings proud. True
flaring gambrel profile (steep flared lower pitch, shallow upper pitch) for
main and lower, set-back south ell; three dormers on facade slope, regular
5-bay facade with centre door/pilasters/transom, arched south-ell opening
under shed porch, centre chimney on ridge with stepped corbelled cap.
West rear ell NOT added (judge fix 1 alternative taken): chosen footprint is
main+south ell only and the nearest west candidate was rejected as ambiguous,
so adding it would invent footprint — footprint held instead. Flag: as
modelled the facade (v+) faces WNW in plan coords vs text "faces east";
orientation vs footprint unresolved. Facade-facing render.png. Held,
publishable false, no score.

## Stage-7 fix (2026-12-31, second fix iteration; still held)

Stage-5 re-judge headline addressed in part: the 1945 south ell merged into
one continuous roof/wall with the main block. The ell is now a clearly
separate, lower, set-back volume inside the same merged footprint: eave
4.2 -> 3.9 m, gambrel break 5.9 -> 5.45 m, ridge 7.4 -> 6.85 m (1.35 m
below the main ridge), facade set back 0.8 -> 1.15 m behind the main facade
plane (rear wall unchanged), roof planes near-flush at the junction so the
main block's gambrel end wall stands exposed above the ell roof as a visible
step, plus an ell cornice band stepped below the main cornice, a dark
junction reveal and trim corner boards. Ell openings/porch/dormer moved with
the set-back facade plane; stage-5 base colours, panelization and opening
offsets kept; footprint/GERS/anchor unchanged. NOT fixed (footprint/identity
holds, deliberately not invented around): as modelled the facade faces WNW
in plan coordinates against the text's east-facing house, and the 19th-c.
2-story west rear ell (plus stable/outbuildings) remains unmodelled because
the chosen footprint is main+south ell only -- orientation and plan shape
remain unresolved. Candidate = rounds/stage-7.gltf (hash-matched), facade
render.png viewed vs nomination photo. Held, publishable false, no score.

## Judge reviews

# Judge — 96001321 Willow Dell

Final scores: 3/2/2/3/3 = 2.6
Verdict: HELD
Largest discrepancy: The flaring gambrel, three dormers and 5-bay east facade do not read — the model renders as a long plain steep-gabled barn-like block with two clipped side windows.
footprintProblem: wrong-shape

## Justification
- Massing (3): Section 7: "one-and-a-half story, flaring gambrel roof" main block facing east, large brick centre chimney, 19th-c. 2-story rear west ell and 1945 1.5-story gambrel south ell set back. Long main+south-ell mass and chimney are present, but stacked-gable gambrel approximation reads as a single steep gable, south ell is not distinct, and the west ell is missing entirely.
- Openings (2): Five-bay facade, centre entrance with 5-light transom/pilasters, 12/12 and 6/6 sash; photo 1 shows long shingled facade, dormers and arched south-ell opening. Render shows only two bowtie-clipped windows on the visible long wall, no legible door/transom, dormers hidden/absent in view.
- Features (2): Corbelled chimney cap, pilasters with fluted caps, shed porch on south ell, three dormers. Chimney is a plain red box at the far roof end in view; porch/arch/dormer features are not readable.
- Materials (3): Natural wood shingles, painted trim, asphalt roof, granite/stone foundation. Tan shingle-like walls and dark roof are the closest palette of the tranche, but no shingle/trim contrast and red-brown foundation band is wrong.
- Footprint (3): README identity provisional/assumptive: chosen 158 m2 N-S footprint merges main+south ell, nearest E-W candidate rejected, west ell/stable/outbuildings not modelled. Missing west ell makes the plan shape incomplete, hence wrong-shape.

## Regression / detail pass
Gambrel silhouette regressed to plain gable (detail error akin to spire-vs-statue: defining profile lost); regular 5-bay rhythm made sparse/irregular by clipping and blank walls. Not over-complicated — under-detailed.

## Concrete fixes
1. Build a true flaring gambrel profile (two pitches with eave flare) for main and south ell, with the south ell visibly set back and lower; add the 2-story west rear ell or explicitly hold footprint.
2. Place three dormers on the east gambrel slope, full 5-bay facade with centre door, 5-light transom and pilasters, and regular 12/12 + 6/6 sash on all elevations; fix window offsets/clipping.
3. Centre chimney on ridge with corbelled cap; model shed porch and arched opening from photo 1.
4. Wood-shingle wall colour/texture with painted white trim and stone-grey foundation.
5. Facade-facing (east) render for re-judging; verify merged footprint identity before raising footprint score.

## Independent re-judge — stage-5
Re-judge scores: 3/3.5/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: As modelled the facade faces WNW in plan coordinates against the text's east-facing house, and the 2-story west rear ell is missing, so orientation and plan shape remain unresolved.
footprintProblem: wrong-shape
Justification: Massing 3 — the true flaring gambrel profile (steep flared lower pitch, shallow upper pitch) now reads at the gable end and centre chimney, fixing stage-3's plain steep-gable regression, but main block and 1945 south ell merge into one continuous long roof/wall with the ell neither clearly lower nor set back as Section 7/photo 1 describe, and the west ell is absent. Openings 3.5 — regular 5-bay facade with centre door, transom and pilasters, three dormers on the facade slope plus one on the ell, and sash on the end wall, all proud with no bowtie clipping (stage-3's two clipped windows fixed). Features 3.5 — dormers, pilastered entrance, shed porch and corbelled chimney cap are legible; the south-ell arched opening reads as a flat brown double door under the porch rather than the arched opening in photo 1. Materials 3.5 — explicit glTF base colours verified (weathered wood-shingle tan wall, white painted trim, dark roof/brick accent), a clear improvement on stage-3's low-contrast palette and red-brown foundation, though shingle texture is flat colour. Footprint 2.5 — chosen 158 m2 footprint merges main+south ell only, west ell/stable/outbuildings unmodelled, identity assumptive, and the WNW-vs-east orientation conflict is explicitly unresolved, so footprint is held below the pass bar despite the improved model. Candidate hash-matches rounds/stage-5.gltf.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: As modelled the facade faces WNW in plan coordinates against the text's east-facing house and the 2-story west rear ell is missing, so orientation and plan shape remain unresolved despite the improved south ell.
footprintProblem: wrong-shape
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5 — Section 7's 1.5-story flaring-gambrel main block with large brick centre chimney and 1945 south ell set back from the facade now reads as two volumes: the ell is visibly separate, lower (ridge well below the main ridge, stepped cornice/junction reveal, exposed main gambrel end wall above its roof) and set back behind the main facade plane, fixing the stage-5 continuous roof/wall merge with no regression, though the gambrel flare is clearest at the end wall and weak on the facade slope and the 19th-century west rear ell is still absent. Openings 3.5 — regular 5-bay facade with centre door, five-light transom and pilasters, three facade dormers plus one ell dormer, and 12/12- and 6/6-type sash on facade and end wall are proud and unclipped, as at stage-5. Features 3.5 — dormers, pilastered entrance, shed porch over the south-ell opening and stepped corbelled chimney cap are legible; the ell opening still reads as a flat brown double door rather than the arched opening in photo 1, and pilaster fluting/caps are token. Materials 3.5 — weathered wood-shingle tan walls, painted white trim, dark asphalt roof and brick chimney give the documented palette with flat colour only, and the foundation band is dark grey rather than granite/stone. Footprint 2.5 — candidate hash-matches rounds/stage-7.gltf, but the chosen 158 m2 footprint merges main+south ell only, west ell/stable/outbuildings are unmodelled, identity is assumptive/provisional, and the WNW-versus-east orientation conflict is explicitly unresolved, so footprint stays below the pass bar and the verdict is HELD despite the improved model.
