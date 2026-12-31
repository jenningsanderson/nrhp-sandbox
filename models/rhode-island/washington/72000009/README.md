---
nrhp_ref: '72000009'
name: St. Paul's Church
state: rhode-island
county: Washington
city: North Kingstown
address: 76 Main St.
gers_id: 742d0e8e-79cc-4591-ba28-4882e83c6289
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.45006276
lat: 41.57154425
eave_height_m: 7.8
total_height_m: 25.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000009
sculpt: sculpt.py
anchor:
  lon: -71.45006276
  lat: 41.57154425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000044317903ccdc51c0311e4a592bc9444062d1be03cddc51c02085460b2bc9444091f69a79cddc51c09b5203722ec94440665710b9cfdc51c0ada987c32dc9444043e0ede6cedc51c08670ccb227c9444019eb7651cfdc51c0da40159227c9444090f06206cfdc51c04cd41c6a25c9444067463f1acedc51c0b7706ab125c944408b36c7b9cddc51c0f4948be722c94440ebd4a6fbcadc51c0a0aa9dbc23c9444044317903ccdc51c0311e4a592bc94440
  bbox:
  - -71.4501784
  - 41.5713777
  - -71.4498891
  - 41.5717299
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 039833b5-dffa-4420-9a94-be4f2a0ec7d1
  judge_agent: 8b92961b-60cf-4937-ada9-0eb31a838951
  fix_agent: f916d9d6-5193-4a82-9d96-311be96333ff
  rejudge_agent: 807ad4f2-3a76-4bfd-ac03-0b1e1c008e7a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000009 — St. Paul's Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1847 Thomas Tefft carpenters' Romanesque church: six-bayed nave under gable roof, tower with bell turret/clock left of projecting central entrance in tripartite facade, narthex addition, horizontal clapboard, tall narrow arched openings, corbel strips, wooden pilasters defining side bays, rosette in front gable, side chapel with arched entrance (Section 7).
- Photos viewed: tall spire over clock tower/belfry, nave arched side windows, low entrance porch, side chapel gable with arched double door and rosette/corbel table.

## Match decision

Chosen 742d0e8e named 'Saint Pauls Episcopal Church' score 41.7 dist 16.5m area 562.3m2; outline merged with parish hall south (modelled subordinate), nave/tower in northern part. Rejected 01ba77e0/ed3a52da nearer unnamed neighbours east across Main St.
Chosen GERS 742d0e8e-79cc-4591-ba28-4882e83c6289 (Overture version 2, area 562.3m2).
Anchor = footprint ring vertex-mean
(-71.45006276, 41.57154425), never the NRHP point (-71.44971654099999, 41.57152275100003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Nave eave 7.8m/ridge 11.8m, tower 13.5m/spire 21.0m from photo proportions; no Overture height for named footprint (neighbour ML 8.27m not used).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.
Complexes model the matched/principal building only, rest flagged above.

## Stage-5 fix (2026-12-31)

Judge fixes applied: nave sides opened with tall narrow arched windows per bay between wooden pilasters with corbel strips/table; clock faces, belfry openings and front-gable rosette added proud of the walls; spire slimmed and heightened over the clock tower; parish hall subordinated (lower, plainer, fewer/smaller windows, clearly secondary merged mass); side chapel arched entrance with rosette/corbel table and narthex clarified; explicit white-clapboard wall base colour; segmented walls, proud openings.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-5.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Stage-7 fix (2026-12-31)

Parish hall subordinated (eave 3.6->2.7 m, ridge 5.4->4.0 m, set back with a clear gap, fewer/smaller windows) so it no longer competes in the foreground; clock tower moved within the footprint to the left of the projecting central entrance, restoring the tripartite facade of photo c-5 (tower left, entrance centre, nave gable/rosette right); side chapel lowered. Merged-footprint flag remains.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-7.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Stage-9 fix (2026-12-31, final)

Spire rebuilt tall and slender (radius 2.1->1.5 m, height 6.6->8.35 m, top 21.9->25.9 m) over distinct stages: banded clock stage (smaller clock discs, bands above/below), flared skirt, square belfry stage with arched openings on all four faces and corner pilasters, belfry cornice. Parish hall further subordinated (shortened/narrowed within the merged footprint, eave 2.7->2.3 m, ridge 4.0->3.3 m, wider gap, fewer/smaller windows). Merged-footprint flag remains; footprint/GERS/anchor unchanged.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-9.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with nomination photo c-5. Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Judge reviews

# 72000009 — St. Paul's Church — Independent Judge

Final scores: 3.5/2.5/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: The merged parish hall dominates the foreground as a plain rectangular block while the nave's tall arched side windows, clock faces and rosette are missing, weakening the Tefft Romanesque church in the photos.
footprintProblem: too-big

Independent critical judge (did not sculpt this model). Compared `render.png`
against nomination Section 7 text and the main exterior photo(s) in the
evidence cache, with the README match decision/identity flags noted.

## Justification

- Massing 3.5: Six-bayed nave under a gable roof with tower left of the projecting central entrance (tripartite facade, Section 7) is recognisable and the spire is present, though stocky/short against the photo's tall spire over clock tower/belfry; side chapel and narthex volumes are muddled.
- Openings 2.5: Tall narrow arched openings defining the side bays are absent on the visible nave wall (blank), clock faces and front-gable rosette do not read, and the parish hall's rectangular windows are the only legible openings.
- Features 3: Tower, spire, entrance porch and chapel gable with arched door exist in outline; corbel strips/tables, wooden pilasters defining bays and rosette detail are missing.
- Materials 3: Pale horizontal-clapboard colour and dark roof match the photos; no clapboard texture or trim contrast.
- Footprint 2.5: Named church footprint is merged with the parish hall to the south (modelled subordinate, per README), so too-big/merged — the hall block competes with the nave instead of reading as a later addition.

## Regression / detail pass

Parish-hall rectangular windows over-regularised in the foreground while the nave's regular arched rhythm is omitted — emphasis inverted. Silhouette: spire correct in kind (not a statue/cupola error) but too short and thick, losing the photo's vertical accent.

## Concrete fixes

1. Open the nave sides with tall narrow arched windows per bay, separated by wooden pilasters with corbel strips; add clock faces, belfry openings and front-gable rosette.
2. Slim and heighten the spire to photo proportions over the clock tower.
3. Subordinate the parish hall (lower, plainer, clearly secondary) and clarify side chapel arched entrance with rosette/corbel table and the narthex addition.

## Independent re-judge — stage-5

Re-judge scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: The merged parish hall still competes in the foreground and the tower sits too central, weakening the tripartite facade with tower left of the entrance in photo c-5.
footprintProblem: too-big

Justification: Massing 3.5: six-bayed nave, tower with slim heightened spire, side chapel and narthex recognisable (Section 7, photo c-5), but tower reads central rather than left of the projecting entrance and the parish hall remains a foreground block. Openings 4: tall narrow arched nave windows per bay, clock discs, belfry openings and chapel rosette implemented vs stage-3's blank nave wall; clock faces lack hands/numerals. Features 3.5: wooden pilasters, corbel strips/table and chapel arched entrance present but faint; spire proportion now matches photo. Materials 3.5: white horizontal clapboard and dark roof match photos, without clapboard texture. Footprint 2.5: named church footprint merged with parish hall south (modelled subordinate), so too-big; hall still competes with the nave. Improved on stage-3 (2.90) with no regression, held on footprint. Candidate hash verified equal to rounds/stage-5.gltf (md5 match) by the re-judge; render.png compared with nomination Section 7 and main exterior photo(s) in the evidence cache. Independent re-judge did not sculpt or fix this model.

## Independent re-judge — stage-7
Re-judge scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: The spire reads as a short thick cone where photo c-5 shows a tall slender spire over distinct belfry and clock stages, and the merged parish hall still stretches across the foreground.
footprintProblem: too-big

Justification: Massing 3.5: six-bayed nave, tower now left of the projecting central entrance with nave gable/rosette right restores the tripartite facade of photo c-5/Section 7, and the parish hall is subordinated (lower eave/ridge, set back with gap, fewer/smaller windows) versus stage-5; side chapel lowered, but spire proportion regresses toward stocky. Openings 4: tall narrow arched nave windows per bay, clock discs, belfry openings and chapel/front rosettes read; clock faces lack hands/numerals and discs are oversized. Features 3.5: wooden pilasters, corbel strips/table and chapel arched entrance present but faint. Materials 3.5: white horizontal clapboard and dark roof match photos, without clapboard texture. Footprint 2.5: named church footprint merged with parish hall south, so too-big despite subordination. Net improvement in composition on stage-5 (3.40, same mean) with spire-proportion regression noted, held on footprint. Candidate hash verified equal to rounds/stage-7.gltf (md5 match); render.png compared with Section 7 and main exterior photos. Independent re-judge did not sculpt or fix this model.

## Independent re-judge — stage-9
Re-judge scores: 4/4/3.5/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: The merged parish hall still sits in the footprint as a detached low block with a large dark roof, and the now-slender spire is near-black where photo c-5 shows a light-toned spire over large clock faces.
footprintProblem: too-big

Justification: Massing 4: six-bayed nave, tower left of the projecting central entrance restoring the tripartite facade of photo c-5/Section 7, and the rebuilt tall slender spire over distinct banded clock and square belfry stages with flared skirt fixes stage-7's short thick cone; the parish hall is further subordinated (lower, shortened, wider gap). Openings 4: tall narrow arched nave windows per bay, belfry arched openings on the visible faces, clock discs and rosettes read; clock discs are now small against the large faces in c-5 and lack hands/numerals. Features 3.5: wooden pilasters, corbel strips/table, belfry corner pilasters/cornice and side-chapel arched entrance present but faint. Materials 3.5: white horizontal clapboard matches the photos without texture, but roof and spire are darker than the light shingled spire/roof in c-5. Footprint 2.5: identity is the named church, but its footprint is merged with the parish hall south, so too-big despite subordination. Improved on stage-7 (3.40) with no material regression; mean meets 3.5 but held on footprint under the pass bar (mean >= 3.5, no category < 3, footprint >= 3). Candidate sha256 verified equal to rounds/stage-9.gltf; render.png compared with Section 7 and photo c-5. Independent re-judge did not sculpt or fix this model.
