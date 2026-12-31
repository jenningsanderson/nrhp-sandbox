---
nrhp_ref: '77000826'
name: O'Connor, Cornelius, House
state: nebraska
county: dakota
city: Homer
address: E of Homer
gers_id: 90286e91-d828-4723-9d11-cc4b317c3c2b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; assumptive/low-margin match, see README
lon: -96.4625965
lat: 42.31121425
eave_height_m: 7.6
total_height_m: 8.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000826.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000826.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000826
sculpt: sculpt.py
anchor:
  lon: -96.4625965
  lat: 42.31121425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006893c3279d1d58c046d09849d4274540edf318e5991d58c0cae2fe23d3274540d5cbef34991d58c038ba4a77d7274540516b9a779c1d58c0e52b8194d82745406893c3279d1d58c046d09849d4274540
  bbox:
  - -96.462717
  - 42.311131
  - -96.462476
  - 42.311297
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; assumptive/low-margin match, see README
  sculptor_agent: 8f7d9644-1f9c-4599-9eb8-f3b908dd0a9e
  judge_agent: 0f4302f1-42c9-4618-b3d5-a6311682af88
  fix_agent: a2898091-4603-4475-b2e2-42f3322acf05
  rejudge_agent: 283667b5-eb97-420c-98e0-08333359f396
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000826 — O'Connor, Cornelius, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD stage-3 (2/3/3/3/3 = 2.8); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1: Italianate brick, ell plan, rear addition, bracketed cornice, hooded windows, quoins, two scroll-saw north porches (simplified to posts/rail/flat porch roofs). Roof form low hip inferred - barely visible in photo; flagged.

## Match decision

Chosen GERS `90286e91-d828-4723-9d11-cc4b317c3c2b` v4. score 32.1, dist 7.9m, area 253.0m2, nearest by far; assumptive nearest<=25m, identity_held flag (rural, address only 'E of Homer'). Rotated rectangle 16.8x15.0m at -13.3deg; ML rectangle does not show ell notch, ell modelled as recessed east front section per photo.
Anchor = footprint ring vertex-mean (-96.4625965, 42.31121425), never the NRHP point [-96.46238425599995, 42.31124013900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -13.3°), roof per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/entry/steps as documented; lettering not modelled.
4. Judge gate (HELD, 2/3/3/3/3 = 2.8): largest discrepancy — near-flat roof behind the wide
   bracketed cornice modelled as a tall hip (7.6→9.1 m) spanning the full rectangle, burying
   the ell/rear-addition plan; footprintProblem: wrong-shape.
5. Fix: near-flat low hips per block (main 7.6→8.25 m, ell 7.3→7.85 m), ell recess deepened
   1.4→2.8 m inside the rectangular ML footprint so the ell + rear-addition plan reads,
   cornice/brackets follow the notch (no longer floating across the recess), ell porch widened
   to shelter door and window together, white brick window hoods added on the north front,
   quoins segmented instead of full-height cream pillars, glazed east bay window (back parlor,
   Section 7/Photo 3) added with the east wall window behind it removed, ground-floor centre
   window overlapping the main door removed. Two rear chimneys retained at low-roof height —
   visible in Photo 4 (south/east), which the judge did not cite. Regression vs stage-3 render:
   roof no longer dominates, ell step and bay read, openings regular, no new undocumented
   features; scroll-saw porch work remains simplified posts/rail.

Heights: eave 7.6/total 8.25m (near-flat hip) from two tall stories + Photos 1-4; Overture height 5.53m rejected as underestimate. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm. Mapillary not used for form (NPS text/photos sufficient).

## Judge reviews

# Judge — 77000826 O'Connor, Cornelius, House (independent judge, did not sculpt)

Evidence: nomination Section 7 + Photo 1 (north facade) from cache-ne1-3; candidate.gltf
render (wall texture not shown by renderer, palette judged from sculpt.py).
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2/3/3/3/3 = 2.8
Verdict: HELD
Largest discrepancy: the near-flat roof barely visible behind the wide bracketed cornice in Photo 1 is modelled as a tall hip (7.6 m eave to 9.1 m) spanning the full rectangle, dominating the silhouette and burying the ell/rear-addition plan.
footprintProblem: wrong-shape

Critique: North front rhythm is right — 3-bay main block, recessed 2-bay ell to the east,
tall narrow arched windows, two porches, main door centred under its porch. But the ell is
only recessed 1.4 m and the rectangular ML footprint (16.8x15.0 m) is filled as one block, so
the documented ell-shaped main body plus rectangular rear addition never reads; the cornice
band and front brackets run straight across the ell recess at the main-block plane and float
in front of the ell facade. The ell porch is too narrow and offset west, covering the door
only, whereas Photo 1 shows it sheltering door and window together; scroll-saw porch work is
simplified to posts/rail (acceptable) but the prominent white brick window hoods with
keystones are absent and the brick quoins are rendered as full-height cream corner pillars,
which the photo does not show. Side/rear 3-bay window grids are invented rhythm and the
documented bay window in the back parlor is missing. Brick palette is plausible. Match is
assumptive (identity_held, rural "E of Homer", 7.9 m, nearest by far); the footprint problem
is shape (rectangle vs ell+addition), not proven wrong building.

Regression/detail check: openings are regular, no overlap defects; silhouette details checked
— two chimneys are invented (not documented/visible), bracket row floats over the ell recess,
no dormers/signage in evidence and none modelled.

## Re-judge — stage-5 fix (independent judge, did not sculpt/fix)

Evidence: nomination Section 7 + Photos 1-4 from cache-ne1-3; stage-5 and stage-3
renders compared (candidate.gltf = stage-5.gltf; palette from sculpt.py).
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: the ell/rear-addition plan still reads as two stacked rectangular blocks filling the rectangular ML footprint (only the 2.8 m north-east recess is cut out), and the east/south elevations remain largely blank or invented rhythm, so the documented ell-shaped main body plus distinct rear addition is only partly legible.
footprintProblem: wrong-shape

Critique: The stage-5 fix addresses the prior largest discrepancy — the tall
full-rectangle hip is gone, replaced by near-flat per-block hips (7.6→8.25 m main,
7.3→7.85 m ell) behind the cornice as in Photos 1-4, the ell recess is deepened,
cornice/brackets follow the notch instead of floating across it, the ell porch now
shelters door and window together, white window hoods are present on the north
front, quoins are segmented rather than full-height cream pillars, and the glazed
east bay window (back parlor) is added. Still held: massing remains boxy against
the ell plan, scroll-saw porch work is simplified to flat roofs/posts/rail, hoods
and brackets are front-only, side/rear window grids are invented rhythm, and the
match remains assumptive/identity_held (rural "E of Homer", 7.9 m) with a
rectangular footprint that does not show the ell notch. Brick palette is plausible.

Regression/detail check vs stage-3: clear improvement, no regression — roof no
longer dominates, ell step and bay read, ground-floor centre window overlapping
the main door removed, no occluded opening behind the bay, openings regular with
no overlap defects. Silhouette details checked: the two rear chimneys are in fact
visible in Photo 4 (south/east), correcting the prior judge's "invented" note;
no dormers or signage in evidence and none modelled; bracket row no longer floats
over the ell recess.
