---
nrhp_ref: '14000386'
name: American Legion Hall, Post 32
state: wyoming
county: Big Horn
city: Greybull
address: 130 N. 5th St.
gers_id: 1de664f0-8c12-409d-a027-652f5e4e14d6
status: finished
lon: -108.0541657
lat: 44.49056915
eave_height_m: 3.7
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000386
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.0541657
  lat: 44.49056915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000070000003aef5a9d77035bc0cce039a5cd3e4640fefe83fe78035bc00ea2b5a2cd3e46404be1e6f978035bc0a603a3dcc73e46406a1d0bc075035bc02381abe1c73e4640f3bbfac275035bc021ff7167cb3e46401070ad9b77035bc0ce001764cb3e46403aef5a9d77035bc0cce039a5cd3e4640
publishable: true
held_reason: null
---

# 14000386 - American Legion Hall, Post 32

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **PENDING-JUDGE**.

## Evidence

Section 7: 1922 wood-frame hall 34x54 ft, 12 ft plate, painted beveled siding, E-W ridge medium-pitch asphalt gable, exposed rafter tails; east gable facade (centred door, flanking 1/1 sash, shingle gable over ogee trim, 3-pane gable window, flag pole, 3 steps); south 5 sash, north 3, west gable window; 27x13 ft annex north-west, lower plate, paired west sash, east entry+sash. Photos PDF not digitized; captions only.

## Match decision

REASSIGNED: matches-file NRHP point ~270 m south (top candidate there, 133 m2, is not this hall); named Overture footprint 'American Legion Hall, Post 32;American Legion Hall' 1de664f0 (238.3 m2, centroid at published coords 44.490521,-108.054138; L-shape = hall + NW annex) accepted on name+address+plan. Footprint slightly larger than stated 34x54 ft + annex — modelled to outline.

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

12 ft (3.66 m) floor-to-plate per Section 7; medium-pitch gable ridge ~6.6 m (Overture height 5.38 m is between eave/ridge).

## Gaps

Siding colour not stated (painted; pale assumed); ridge height estimated from medium pitch; no photos digitized to verify.

## Judge reviews

# Judge — 14000386 American Legion Hall, Post 32 (stage 3)

Independent judge, not the sculptor. Evidence: Section 7 (1922 wood-frame
hall 34x54 ft, 12 ft plate, painted beveled siding, E-W ridge medium-pitch
asphalt gable, exposed rafter tails; east gable facade with centred door,
flanking 1/1 sash, shingle gable over ogee trim, 3-pane gable window, flag
pole, 3 steps; south 5 sash, north 3, west gable window; 27x13 ft annex at
north-west, lower plate, paired west sash, east entry + sash). Photos PDF
not digitized; captions only, so colour/ridge height are unverified. White
triangular shards in the render are render artifacts, not geometry.

Identity flag: IDENTITY CORRECT, MATCH REASSIGNED — named Overture footprint
'American Legion Hall, Post 32' at the published address/coords with L-plan
hall + NW annex; the matches-file NRHP point ~270 m south is not this hall.

| Category | Score /5 |
|---|---|
| Massing | 3.5 |
| Openings | 4.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 3.5 |
| **Mean** | **3.7** |

Verdict: PASS

Pass bar met (mean >= 3.5, no category < 3, footprint >= 3). Opening counts
and placement follow Section 7 closely on every elevation: east door +
flanking sash + gable window + steps + flag pole, south 5, north 3, west
gable window, annex paired west sash and east entry + sash; rafter tails,
siding courses, ogee trim line and concrete foundation are present.

## Largest discrepancy

Annex and main-block proportions against the stated dimensions: the main
hall is modelled about 15.6x12.0 m (roughly 51x39 ft) against 34x54 ft, so
the hall is too wide for its length, and the annex is about 6.6x7.5 m
against 27x13 ft (8.2x4.0 m) with a cross-gable ridge running north-south —
Section 7 gives the annex a roof of similar pitch/construction at a lower
plate, not a prominent cross-gable, and in the render the annex roof reads
as a second hall behind the first. The footprint is somewhat larger than
the stated plan and was modelled to outline, which explains but does not
erase the proportion error. Secondary: east shingle gable is the same pale
material as the siding (shingle texture/colour not distinguished, ogee trim
only a thin line), siding courses are applied to south/east only, and the
pale siding colour and 6.6 m ridge are assumed without photos.

## Fixes

1. Narrow the main hall toward the stated 34 ft width (or document why the
   footprint outline overrides it) and check the 12 ft plate / medium-pitch
   ridge proportion in elevation.
2. Reshape the annex toward 27x13 ft and give it a lower-plate roof of
   similar pitch/construction to the main roof rather than a tall
   north-south cross-gable.
3. Differentiate the east shingle gable material from the beveled siding
   and strengthen the ogee molding line beneath it.
4. Extend beveled-siding courses to north, west and annex elevations.
5. Verify siding colour and ridge height when photos digitize; keep the
   assumed pale colour labelled until then.
