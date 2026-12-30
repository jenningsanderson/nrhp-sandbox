---
nrhp_ref: '80004057'
name: St. Paul's Episcopal Church
state: wyoming
county: Uinta
city: Evanston
address: 10th and Sage Sts.
gers_id: 5596cdbd-8f4e-417f-ae5a-f397b5785ab0
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; reassigned to named footprint below usual threshold; coordinator-confirmed
  name/address convergence
lon: -110.967779
lat: 41.26600974
eave_height_m: 4.6
total_height_m: 15.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004057
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; reassigned to named footprint below usual threshold; coordinator-confirmed
    name/address convergence
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.967779
  lat: 41.26600974
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000500000098721992eebd5bc0b82231410da244400ecef11bf0bd5bc016dd7a4d0fa24440486aa164f2bd5bc07106da780ba244404354e1cff0bd5bc0372273c009a2444098721992eebd5bc0b82231410da24440
  bbox:
  - -110.9679195
  - 41.2659226
  - -110.9676862
  - 41.266092
publishable: false
---

# 80004057 - St. Paul's Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered (`render.png`,
render from south-west front + tower side (Photo 1 viewpoint)) and compared with the nomination/substitute photos.
No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence

Section 7 + Photos viewed (front of church, west side with rectory adjacent, rectory front): Carpenter Gothic 1884-85, wood frame with beveled drop siding, shingled gabled roof, lancet stained-glass windows, tracery bargeboards supported by cutout brackets, bell tower atop intersecting gables of the side narthex with octagonal witches cap and rectangular louver windows at its base, quatrefoil cutouts in narthex gables (stick style), apse set apart by hipped gable with angled corners -- one large central lancet flanked by two smaller; opposite end three lancets below a large quatrefoil window; plexiglass over stained glass.

## Match decision

**Reassigned from top candidate.** Top candidate `c16d5b1c` (point-in-footprint, score 90, 210.8 m2) rejected: it sits in the SE cluster with the rectory/parish buildings in the photos, and the NRHP point appears offset to the 10th/Sage corner. Named candidate `5596cdbd` accepted: Overture name exactly 'St. Paul's Episcopal Church', 174 m2, 17.5 x 10.5 m nave-scale rectangle on the town grid, 38.8 m NW of the NRHP point; external listing for 949 Sage St gives exact location 41.266069, -110.967665, on this footprint. Score 26.2 is below the usual 34 threshold -- accepted on name + address-location convergence per SKILL explicit-reassignment rule, flagged for coordinator. Anchor unverified.

## Stages

1. Massing: nave with steep gable, angled apse, side narthex with cross gable, octagonal tower + witches-cap spire.
2. Openings/features: front three lancets + quatrefoil disc, side/apse lancets, tower louvers, narthex door.
3. Materials/refinement: white clapboard, foundation/eaves bands, cross finial, corner boards. Candidate = stage 3, PENDING-JUDGE.

5. Fix round (stage-3 judge HELD, mean 3.20; `rounds/stage-5.gltf` =
   candidate, **pending-rejudge**): tower slimmed (r 1.75->1.22) and
   raised with a distinct rectangular-louver stage (4 louvers, sill/
   eave rings), lighter grey shingled spire/roof, proper cross finial;
   angled apse emphasised with larger central + flanking lancets and
   corner boards; front quatrefoil enlarged to a central disc + four
   lobes over the three lancets; tracery bargeboard strips + cutout
   brackets on the front gable, quatrefoil cutouts in both narthex
   gables. Skipped: reassigned-GERS index confirmation (coordinator).

## Palette / heights

White drop siding, grey shingle roof/spire, blue-grey stained glass. Nave eave 4.6 m, ridge 7.8 m, spire 13.8 m.

## Gaps

- Match reassignment (see above) -- coordinator to confirm index GERS change from c16d5b1c to 5596cdbd.
- Tower/narthex position within footprint estimated from photos; footprint is a plain rectangle merging nave+narthex.
- Bargeboard tracery approximated; quatrefoil as disc.

## Judge reviews

# Judge — 80004057 St. Paul's Episcopal Church (Wyoming, Uinta County, stage 3)

Independent judge (not the sculptor), very critical, per SKILL.md judge loop.
Evidence: Section 7 + nomination photos viewed in the NPS cache
(`wyoming-2026-12-30/nps-cache/`; substitutes/not-digitized labelled where
applicable), README/sculpt.py read, `render.png` compared at the photo
viewpoint. Triangulation/render artifacts in the render were not counted
as geometry. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.20** |

Verdict: HELD

Identity flag: REASSIGNED MATCH — top candidate c16d5b1c rejected, named candidate 5596cdbd (exact Overture name, 949 Sage St location) accepted below the usual score threshold; coordinator confirmation still owed. Plain rectangular footprint merges nave+narthex; tower/narthex position estimated. Rectory in photos is not part of the model.

## Largest discrepancy

Silhouette is recognisably the Carpenter Gothic church (steep nave gable, side narthex, octagonal witches-cap tower, front three lancets under a quatrefoil), but the tower is too fat and short with an oversized dark cone swallowing the louver stage, whereas photos show a slender tower, distinct rectangular louver openings at the spire base and a lighter shingled spire. The angled-corner apse with large central + two smaller lancets does not read at the far end, tracery bargeboards on cutout brackets and quatrefoil narthex cutouts — the stick-style identity details — are essentially absent, and the quatrefoil window is a small disc rather than the large grouping in Photo 5.

## Fixes (next round, in order)

1. Slim and raise the tower, separate the louver stage with rectangular louver windows, lighten spire shingles and add a proper cross finial.
2. Model the angled apse explicitly with one large central lancet flanked by two smaller; check side lancet count/rhythm against west-side photos.
3. Enlarge front quatrefoil grouping over the three lancets; add tracery bargeboards, cutout brackets and narthex quatrefoil cutouts.
4. Confirm reassigned GERS in the index; keep white beveled drop siding with a greyer (not near-black) shingle roof.

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical, per repo-root
SKILL.md judge loop. Evidence: README, prior JUDGE.md, sculpt.py,
render.png, and cached Section 7 / nomination photos (front, west
side, rear, apse). `candidate.gltf` verified byte-identical to
`rounds/stage-5.gltf` (sha256 ca8ef330...). Render triangulation
lines were not counted as geometry; sculpt.py was used for
front/narthex features this side render does not show.
Ship-everything/honest-quality rules apply.

Identity flag: **reassigned** — top candidate rejected, named
candidate accepted on exact Overture name + 949 Sage St location
convergence below the usual score threshold; coordinator index
confirmation is still owed. The convergence is strong, but the
reassignment is materially provisional until confirmed and is
flagged separately from component quality. Rectory in the photos is
not modelled (not scored as part of the church).

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 3.0 |
| Mean | 3.30 |

Verdict: HELD

Pass-bar assessment: fails the bar on mean (3.30 < 3.5; no category
< 3 and footprint 3.0 meets its floor), and HELD pending reassigned-
match confirmation.

## Largest remaining discrepancy

The stick-style identity detail is still approximated rather than
modelled: tracery bargeboards are plain trim strips on the front
gable only (no tracery cutouts, none on the narthex gables), the
quatrefoil groupings are flat discs, and in this render the
narthex/tower base is hidden behind the nave so the tower reads as a
slender cone on a barely visible louver cage rather than a bell
tower atop intersecting narthex gables. The brick chimney visible
in the rear photo is absent.

Comparison vs stage 3 (mean 3.20, HELD): **slightly improved**.
Prior fixes: (1) slim/raise tower, separate rectangular louver
stage, lighten spire, cross finial — addressed in sculpt.py
(r 1.22, louver ring stage, greyer shingles, crosses), though louvers
remain small and low-contrast in the render; (2) explicit angled
apse with large central + two smaller lancets, side rhythm —
addressed: apse reads at the far end and four regular side lancets
match the west-side rhythm in kind; (3) enlarge front quatrefoil,
tracery bargeboards/brackets, narthex quatrefoil cutouts — only
partly addressed: quatrefoil enlarged as discs in sculpt.py (not
visible in this side render), bargeboard is a plain strip with
bracket boxes on the front only, narthex cutouts are discs;
(4) confirm reassigned GERS — not addressed (coordinator);
white siding / greyer roof — addressed.

Regression/detail check: opening regularity is good — even side
lancet rhythm, consistent lancet profile, apse hierarchy correct in
sculpt.py; no regular windows became irregular shards (diagonal
render lines are triangulation). Silhouette: steep nave gable,
witches-cap spire and cross finials are correct in kind; missing
rear brick chimney is a silhouette omission vs the rear photo, and
the tower/narthex junction silhouette is weak from this viewpoint.
No signage/dormers invented, correctly. Disc quatrefoils and plain
barge strips are simplification, not complexity without evidence.

Concrete next fixes if HELD: (a) confirm the reassigned GERS in the
index; (b) render/judge from the Photo 1 front three-quarter
viewpoint so front quatrefoil, three lancets, bargeboards and
narthex/tower junction are visible, and strengthen louver contrast/
size; (c) model tracery bargeboard profile and quatrefoil openings
as shaped openings rather than discs/strips, including narthex
gables; (d) add the documented rear brick chimney and stone
foundation character; (e) check tower position within the merged
nave+narthex rectangle against photos.
