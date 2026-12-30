---
nrhp_ref: '66000762'
name: Sheridan Inn
state: wyoming
county: Sheridan
city: Sheridan
address: Broadway and 5th St.
gers_id: 1c30d637-fae2-4c25-80b2-bda254e10ad6
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; merged L+annex outline; wing/annex split estimated, anchor
  unverified
lon: -106.9539359625
lat: 44.806449625
eave_height_m: 7.8
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000762.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000762.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000762
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; merged L+annex outline; wing/annex split estimated, anchor
    unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.9539359625
  lat: 44.806449625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000009000000962d48e908bd5ac0fdeb2642346746401f9e25c808bd5ac0fcd4c27641674640fe97101810bd5ac02682829c416746408d52f82210bd5ac0529d0e643d674640d388f43611bd5ac0cf1a17693d6746407a9cb34f11bd5ac0eb2411d0336746405a0cc3ec0abd5ac03ff559af33674640faec80eb0abd5ac0f7e6374c34674640962d48e908bd5ac0fdeb264234674640
  bbox:
  - -106.9541816
  - 44.8062648
  - -106.953661
  - 44.8066898
publishable: false
---

# 66000762 - Sheridan Inn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix
round); candidate hash equals stage 5.
Rendered with `pipeline/render_gltf_png.py` (`render.png`, fixed isometric
view) and compared with the nomination photos. No generic generator, no
photo textures. Index/county README are the coordinator's; not touched
here. Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**. Nomination PDFs cache-first from NPS
pdfhost (fetched sequentially 2026-12-30, no 429); Mapillary not needed.

## Evidence (Section 7 read; 1975 photos viewed)

- 1893, Thomas R. Kimball; 145 ft long, three-storey L-shaped wood-frame
  inn, 64 bedrooms on floors 2-3 under a gambrel roof, each bedroom with
  its own dormer (69 dormers total; shed-roofed second floor, gabled
  third), roof gradually melting into broad porches on two sides with
  gently sloping board floors, massive stone chimney, 11 tall ground-floor
  facade windows + French doors (SAH summary), later single-storey
  banquet/annex additions to the south/west (1975 photo 6), barns/livery
  long gone and unmodelled.

## Match decision / footprintProblem evidence

Named candidate `1c30d637` "Sheridan Inn": point-in-footprint, NRHP
polygon overlap 1.00 of footprint, 1,804.5 m2, 41.6 x 47.2 m.
FootprintProblem: the outline merges/fills the L-shaped inn wings with
the later SW single-storey annex (only a NW notch remains), so it is not
the inn's L plan. Modelled as east (Broadway) + north (5th St) gambrel
wings meeting at the NE corner with east/north porches and a one-storey
SW annex inside the outline; wing split estimated from photos, anchor
(vertex-mean) unverified. Coordinator: record merged-annex evidence in
index `footprintProblem`.

## Stages

1. Massing: two gambrel wings (two-slope roof quads), porch roofs, SW annex.
2. Openings/features: porch columns, ground-floor window/door rhythm,
   two dormer rows east + north, end/annex windows, stone chimney.
3. Materials/refinement: porch rails, eave/foundation bands, steps, sign.
   Candidate = stage 3.

## Palette / heights

Cream clapboard, dark shingle gambrel, stone chimney/foundation.
Porch roof 3.9-4.6 m, gambrel eave 7.8 m, ridge 12.0 m, chimney 12.9 m.

## Gaps

- Wing depths/porch widths estimated within the merged outline; dormers
  62 of documented 69 (end/overlap slopes omitted, see stage 5).
- Trefoil bargeboards and round-top dormer windows not modelled; annex
  strip extents estimated from 1975 photo 6, not surveyed.

## Judge reviews

# 66000762 Sheridan Inn — Stage 3 Judge Review

Independent judge note: I am not the sculptor. This is an independent critical
judge pass on the stage-3 candidate only; no geometry was changed.
`candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf`
(md5 7f1c672067b77cb53f1427f5c8dcffde for both).

## Evidence summary

Cached nomination description and 1975 photos were read/viewed: 1893,
Thomas R. Kimball, 145 ft long, three-storey L-shaped wood-frame inn, 64
bedrooms on floors 2-3 under a gambrel roof, each bedroom with its own dormer
(69 dormers total; shed-roofed second floor, gabled third), roof gradually
melting into broad porches on two sides with gently sloping board floors,
massive stone chimney, tall ground-floor facade windows and French doors,
later single-storey banquet/annex additions to the south/west (1975 photo 6);
barns/livery long gone. README, render.png and sculpt.py were checked;
triangular shards on walls are triangulation/render artifacts, but the large
flat annex roof and missing dormer rows are real geometry in sculpt.py.

Identity flag: merged
FootprintProblem recommendation: wrong-shape

The named candidate is point-in-footprint with full polygon overlap, so the
site identity is not in doubt, but the 1,804.5 m2 outline merges/fills the
L-shaped inn wings with the later SW single-storey annex, leaving only a NW
notch. It is not the inn's L plan. A merged footprint with an estimated wing
split and unverified anchor must not be passed on the appearance of the
gambrel wings alone.

## Scores

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.50 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.50 is below 3.5, Massing/Openings/Features
are below 3, and Footprint 2.0 is below the required footprint >= 3. Ship
everything with this quality noted; do not withhold the model.

## Largest discrepancy

The SW annex destroys the L. Modelled as a roughly 26 x 33 m one-storey block
under a single flat dark shed roof, it fills the inside of the L, covers more
plan area than either inn wing, and dominates the render as a warehouse slab.
In the 1975 photos the annex is a low, secondary addition and the historic
building reads unmistakably as two gambrel wings around an open corner. As
built, the model's silhouette is a filled rectangle with a gambrel rim — the
opposite of the nomination's L-shaped structure.

## Other discrepancies

- Dormers: sculpt.py places 34 dormers (east and north outer slopes only),
  not the README's ~54 and far from the documented 69. West, south and inner-L
  roof slopes are bare, so whole elevations lose the inn's defining
  one-dormer-per-bedroom rhythm; round-top dormer windows and trefoil
  bargeboards are absent.
- Gambrel ends are flat triangular gable panels, not gambrel profiles; the
  two-slope roof quads meet the annex/porch roofs with hard intersections and
  no "roof melting into porch" transition or sloping porch floor.
- Porches are a roof plane on thin columns with a floating rail and no floor
  deck; ground-floor tall windows/French doors are a uniform slot rhythm
  partly hidden behind the porch roof.
- Massive stone chimney is a small accent block lost in the roof; the sign is
  a blank board. Cream/dark palette is broadly right, but the annex roof in
  the same near-black as the gambrel makes the later addition read as part of
  the historic roof mass.
- Wing depths and porch widths are estimated inside the merged outline; the
  east wing body plus porch extends to the outline edge with no verification
  against the 145 ft length.

## Fixes

1. Fix the plan first: shrink/re-shape the SW annex to its photographed
   secondary extent (or model it as a clearly separate low volume) so the
   L-shaped inn and its inner corner read again; if the merged outline cannot
   support that, keep footprintProblem `wrong-shape`, footprint fit below 3,
   and the anchor unverified in the index.
2. Add dormer rows to all gambrel slopes (outer, inner-L, west and south
   ends) toward the documented 69, shed-roofed below and gabled above, with
   regular bay rhythm — no irregular overlapping dormers.
3. Give wing ends true gambrel profiles, add porch floors with the gentle
   outward slope, and blend porch roofs into the gambrel eave as described.
4. Enlarge the stone chimney to its photographed mass and differentiate
   annex materials/roof tone from the historic gambrel.
5. Re-judge independently; a pass requires the L plan and dormer system, not
   just the two street facades.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer); no geometry changed.
Verified `candidate.gltf` byte-identical to `rounds/stage-5.gltf`
(md5 c69dd0bc6be80f1bcbd76e42681a5200). Checked README/JUDGE/render.png/
sculpt.py against cached nomination text and 1975 photos.

Identity flag: merged
footprintProblem: wrong-shape

Site identity is not in doubt (named, point-in-footprint, full polygon
overlap), but the 1,804.5 m2 outline still merges/fills the L-shaped inn
with the later SW annex. Stage 5 models the annex as south/west strips, yet
their extents are estimated from one 1975 photo, wing depths/porch widths
are estimated inside the merged outline, and the anchor is unverified. A
merged case must not pass on the gambrel wings' appearance alone.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.80 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.80 < 3.5 and Footprint 2.0 < 3, although
no other category is now below 3. Ship with quality noted; do not withhold.

## Largest remaining discrepancy

The merged footprint and its estimated wing/annex split: the L now reads,
but the south annex strip (21 x 11 m) plus west strip still cover a large,
unsurveyed share of the plan under flat accent roofs, so the model asserts
an annex extent and wing depths the evidence does not fix. Until that split
is verified, footprint fit cannot reach 3.

Improved/regressed vs stage 3 (mean 2.50 -> 2.80): improved, no material
regression. Per-fix: (1) annex shrunk from a filled 26 x 33 m block to
secondary south/west strips leaving the inner L corner open, annex roof in
distinct accent tone — done in form, extents still estimated; (2) dormers
added to all gambrel slopes (outer E/N and inner-L W/S), 62 of documented
69 in regular 3.6 m rhythm, shed below/gabled above — done, end/overlap
slopes omitted and inner rows crowd the corner in the render; (3) true
gambrel-profile end walls and porch board floors — done, floors flat not
gently sloping and porch roofs still meet the gambrel with hard
intersections, no roof-melting-into-porch transition; (4) chimney enlarged
to w=1.7 m — partly done, still small/lost in the roof versus the massive
stone chimney in photos, sign still a blank board; (5) independent
re-judge — this section.

Regression/detail check: dormer/window rhythm is regular with no irregular
overlapping dormers; complexity added is evidenced (69 dormers, porches,
annex). Detail pass: round-top dormer windows and trefoil bargeboards
absent, ground-floor tall windows/French doors remain a uniform slot rhythm
behind porch roofs, and cream/dark palette is broadly right with annex now
differentiated.

Next fixes if HELD: (1) verify wing depths, porch widths and annex strip
extents against the 145 ft length/photos or latest Overture, keeping
wrong-shape + unverified anchor until then; (2) enlarge/relocate the stone
chimney to photographed mass, slope porch floors and blend porch roofs
into the gambrel eave; (3) dormer round-tops/trefoil detail and sign
lettering suggestion; then re-judge.
