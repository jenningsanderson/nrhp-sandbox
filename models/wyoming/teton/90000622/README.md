---
nrhp_ref: '90000622'
name: Brinkerhoff, The
state: wyoming
county: Teton
city: Moose
address: Teton Park Rd.
gers_id: 96a52a8c-0693-4642-9ac5-59c6119002fe
status: finished
held_reason: null
footprint_problem: one-of-several
lon: -110.59358675
lat: 43.851264900000004
eave_height_m: 5.55
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000622
sculpt: sculpt.py
anchor:
  lon: -110.59358675
  lat: 43.851264900000004
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json)
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000013150555fea55bc07b7c8c03f9ec454030e6f8b2fea55bc04e524fd5f3ec45404f368a51fca55bc0183f8d7bf3ec4540326596f3fba55bc04569caa9f8ec454013150555fea55bc07b7c8c03f9ec4540
  bbox:
  - -110.5936706
  - 43.8511805
  - -110.5935029
  - 43.8513493
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 90000622 - Brinkerhoff, The

Bespoke sculpting script `sculpt.py` (no arguments, clean final model only; writes `candidate.gltf` beside itself, copied byte-identical to `rounds/stage-5.gltf`, sha256 `994b3515c5a2a406a217c31c7301ec56e11c11f29fc6c032e075d1962b68d63d`; stages 1-3 preserved in `rounds/`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth -50, elevation 16) from the nomination-photo viewpoint and visually compared with BR-1. No generic generator, no photo textures, no Mapillary, never Overpass. NPS Text+Photos from the shared Wyoming NPS cache; Section 7 read, photos viewed. Index/county README/JUDGE not touched by this fix round. Status: **held, stage-5 pending re-judge**, publishable false.

## Evidence

Section 7: main lodge (1946, architect Jan Wilding, exaggerated rustic) partial two storey -- dressed varnished log first floor with buttress-like corner treatments and exposed floor-joist tips on the east rear, vertical tongue-and-groove plank second storey to the roofline, V-pattern plank walls under the gables on the one-storey west front, saltbox roof, full-length west deck overlooking Jackson Lake/Mount Moran, north one-bay entry framed by log columns under a log-supported gable, plain east door, wooden shutters; caretaker's cottage one storey SE a few feet away in the same plank siding with wood-shingle gable; non-contributing prefabricated skid shed. Photo BR-1 (east rear 3/4): long east rear facade, dark log below / lighter plank above, shuttered upper window groups and shuttered lower windows, rear door, buttressed corners, small roof vent, no exterior chimney stack. (Cache photo-2 is the interior fireplace.)

## Match decision / footprintProblem

Largest candidate `96a52a8c-0693-4642-9ac5-59c6119002fe` v2 (208.2 m2, 17.6x11.7 m, 42.0 m from NRHP point), long axis N-S with the long east facade as photographed; published coordinates 43.8512,-110.5935 fall on it. The 54.8 m2 candidate SE of it is the caretaker's cottage (Section 7 position) and the 6.6 m2 candidate the skid shed. Lodge modelled only (matched building; FOOTPRINTS/anchor preserved unchanged in stage 5). footprintProblem: `one-of-several`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: saltbox section (two-storey east wall, one-storey west front, ridge offset east, long west slope over the full-length deck with posts). 2 Openings/features: east shuttered groups/lower windows/rear door, west front glass, north log-column entry gable, deck rail. 3 Materials: log courses, stacked buttress corner ends, exposed joist tips, storey/eave bands, stone chimney. 4 Judge gate: mean 3.40 (massing 3.5, openings 3.5, features 3.0, materials 3.0, footprint 4.0), below bar -- largest discrepancies: log/plank contrast absent, invented pale chimney, tall upper storey/steep roof, east lower windows unshuttered and upper groups over-regular, caretaker's cottage unmodelled. 5 Fix: dark log first-storey overlay carried around all sides including gable ends against lighter weathered vertical-plank upper storey with plank battens; dark shutters, buttress log-ends, joist tips, deck/entry log columns; V-pattern diagonal plank strips in both west gable triangles; chimney removed, small roof vent added; east eave 5.9->5.55 m and ridge 7.1->6.55 m (shallower saltbox, wider overhang); east openings re-clustered to BR-1 rhythm (upper wide/pair/triple/triple, lower shuttered windows flanking the door). Render viewed: log-below/plank-above split, dark shutters/corners, joist tips, V gables and vent read against BR-1.

## Palette / heights

Dark varnished log first floor + lighter weathered vertical-plank upper storey/gables, dark wood-shingle roof, dark glazing, pale chinking lines. Log storey to 2.9 m, east eave 5.55 m, ridge 6.55 m, west eave 3.5 m, roof vent top 7.05 m -- Section 7 + BR-1 proportion; footprint height 3.49 m is a partial-height ML value, not used.

## Gaps / unmodelled complex members

Caretaker's cottage contributing but unmodelled (footprint identified above; one-of-several, lodge is the matched building); skid shed non-contributing, unmodelled; west deck detail simplified; interior (two-storey living room, stone fireplace) unmodelled; V-pattern gable strips are schematic chevrons, not full diagonal boarding.

## Judge reviews

# Judge review — 90000622 Brinkerhoff, The (stage 3)

Independent judge (did not sculpt this model). Render compared against
nomination photo BR-1 (east rear 3/4) and Section 7 in the shared Wyoming
NPS cache; README/sculpt.py read. (Cache photo-2 is the interior
fireplace, not the log-corner detail the README calls BR-2.) Verified
`candidate.gltf` == `rounds/stage-3.gltf`
(sha256 `bb6f019b9e1471c8d7e9cfe14d31add0d3e87e6a15f760a8ccf4c51168ff992d`).

Scores: massing/roof 3.5, openings/bays 3.5, features 3.0,
materials/color 3.0, footprint fit 4.0 (mean 3.40)

Verdict: **BELOW BAR — iterate (stage 5), shipped with quality noted**
(bar: mean ≥3.5, no category <3, footprint ≥3; ship everything either
way). Lodge only — `footprint_problem: one-of-several` correctly flags
the unmodelled contributing caretaker's cottage.

Footprint: largest candidate `96a52a8c-0693-4642-9ac5-59c6119002fe`
(208.2 m², 17.6×11.7 m, 42.0 m from NRHP point) is the lodge — long axis
N–S with the long east facade as photographed, published coordinates
43.8512,-110.5935 on it, the 54.8 m² candidate southeast of it matching
Section 7's caretaker's cottage position and the 6.6 m² candidate the
skid shed. Deck strip sits inside the footprint; the north entry gable
protrudes slightly beyond it. Anchor is the footprint ring vertex-mean,
unverified.

What reads well: saltbox section (two-storey east rear, one-storey west
front, ridge offset east), exposed floor-joist tips along the east rear,
four shuttered upper window groups, plain east door, full-length west
deck with posts and rail, north log-column entry.

Largest fixes (stage 5, in order):
1. Materials: the defining log-below / vertical-plank-above contrast is
   absent — one brown wall color with horizontal bands, plain gable
   ends, pale shutters and pale stacked corner blocks. Differentiate
   the upper storey (lighter weathered vertical plank), darken shutters
   and buttress corner log-ends toward the photo, and carry the
   storey split around the gable ends. West-front V-pattern gable
   siding is also missing.
2. Chimney: a large pale stack with no exterior evidence in BR-1 (only a
   small roof vent is visible; the stone fireplace is interior). Remove,
   shrink, or document it. Upper-storey height also reads tall against
   BR-1, where the plank storey is only modestly taller than the log
   storey and the roof is shallower with wider overhang.
3. Openings/completeness: east lower windows lack the shutters BR-1
   shows, upper groups are over-regular versus the photo's clustered
   rhythm, and the contributing caretaker's cottage (footprint
   identified) remains unmodelled.

---

# Independent critical re-judge — stage 5

Independent judge (did not sculpt this model or the stage-5 fix).
Re-read Section 7 and viewed the cached photos (BR-1 east-rear 3/4;
cache photos 2–3 are the interior fireplace/living room, no exterior
chimney evidence) and `render.png` (NE view: east rear + north entry
gable, so the west deck/front is largely occluded). Verified
`candidate.gltf` == `rounds/stage-5.gltf`, sha256
`994b3515c5a2a406a217c31c7301ec56e11c11f29fc6c032e075d1962b68d63d`,
matching the README. GlTF bbox 14.67 × 19.84 m, height 7.05 m
(vent top; ridge 6.55 m per README).

Scores: Massing/roof 3.5, Openings/bays 3.5, Features 3.5,
Materials/color 3.5, Footprint fit 3.5 (mean 3.50)

Verdict: **PASS — explicitly as one-of-several principal only**
(bar: mean ≥3.5, no category <3, footprint ≥3). This passes the
main lodge, the matched/principal building, alone; it is not a pass
for the whole NRHP resource. `footprint_problem: one-of-several`:
the contributing caretaker's cottage SE of the lodge (54.8 m²
candidate, Section 7) remains unmodelled, as does the
non-contributing skid shed. Footprint fit is docked from the
stage-3 4.0 to 3.5 for that incompleteness, the north entry
protruding beyond the footprint, and roof overhangs taking the
model bbox well beyond the 17.6×11.7 m footprint; lodge identity,
N–S long axis, and east-facade orientation remain correct
(GERS `96a52a8c-0693-4642-9ac5-59c6119002fe`).

Stage-5 fixes verified against BR-1/Section 7: the defining
dark dressed-log first storey vs lighter vertical-plank upper
storey now reads on the east facade and around the north gable
end, with plank battens, dark shutters, dark buttress corner
log-ends, and the exposed joist-tip row at the storey break;
the invented pale chimney is gone, replaced by the small roof
vent BR-1 shows; lowered east eave (5.55 m)/ridge (6.55 m) gives
the shallower saltbox and less tall plank storey of the photo;
east openings now follow BR-1's clustered rhythm (upper
wide/pair/triple/triple groups, shuttered lower windows flanking
the plain rear door) instead of the stage-3 regularity.

Regressions / remaining defects (none below the bar, fix next if
iterating): (1) the V-pattern gable siding renders as a thin
black zigzag "M" squiggle on the north gable — schematic chevron
as the README admits, but visually graffiti-like and the clearest
stage-5 regression versus a plain gable; it does not read as
diagonal plank boarding. (2) North gable upper and lower windows
are unshuttered, against Section 7's shutters on first- and
second-storey windows (BR-1's south gable window is shuttered).
(3) East windows are too tall/square with regular muntin grids
versus BR-1's horizontal lights. (4) North entry roof is a
hipped/pyramidal blob, not the log-supported gable of Section 7,
though its log columns are present. (5) Buttress corners remain
stacked square blocks rather than BR-1's tapered log ends;
roof is flat untextured brown (no wood-shingle reading), log
chinking lines are bright and over-regular, upper plank is
pale/uniform with sparse battens. (6) A thin stray-looking
roof-edge line and an isolated NW deck post project beyond the
gable silhouette in the render. No other regression from stage 3:
massing, openings, and materials all improved; nothing that read
well at stage 3 (saltbox section, joist tips, deck/entry
presence) was lost.
