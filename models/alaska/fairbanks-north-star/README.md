# Fairbanks North Star County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-fairbanks-north-star-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 36 · sculpt scripts: 20 · packages built: 20 · package failures: 0 · census refs without sculpt: 16
- Index counts: `{"entries": 36, "finished": 8, "held": 12, "queued": 0, "unmatched": 16, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000561](02000561/README.md) | City Hall, Old | Fairbanks | `f618c751-efbb-48a3-802f-1b40bf3138e3` | held | HELD | 3.4 |
| [05001196](05001196/README.md) | Constitution Hall | Fairbanks | `ce7d1c24-85cf-4f01-86a0-0f6df79f96fa` | held | HELD | 3.3 |
| [100006828](100006828/README.md) | Gould Cabin | Fairbanks | `592f2dcf-2841-4e5b-ae09-fca1562a510b` | held | HELD | 3.2 |
| [100011138](100011138/README.md) | Chena Building | Fairbanks | `dbf254c0-ccb1-42d8-a272-89c671eba366` | held | HELD | 2.9 |
| [16000001](16000001/README.md) | St. Matthew's Episcopal Church | Fairbanks | `2a105166-6894-4876-95b1-cae44cb18642` | held | HELD | 3.3 |
| [72001542](72001542/README.md) | Thomas, George C., Memorial Library | Fairbanks | `4f40451a-8a9f-40bc-bfed-57f15118fe51` | held | HELD | 3.4 |
| [75002158](75002158/README.md) | Rainey's Cabin | College | `155354d2-dac6-4557-bdf5-835b8433a728` | finished | PASS | 3.5 |
| [76002278](76002278/README.md) | Immaculate Conception Church | Fairbanks | `79a4a822-e08d-46ae-9395-edb796981b7d` | finished | PASS | 3.5 |
| [77001572](77001572/README.md) | Hinckley-Creamer Dairy | Fairbanks | `b79154e5-bee5-45e7-b031-329eb9ab570f` | held | HELD | 3.2 |
| [78003422](78003422/README.md) | Federal Building | Fairbanks | `78aec87c-6055-4dc0-9fe3-d1e327454e91` | finished | PASS | 3.6 |
| [79003757](79003757/README.md) | Wickersham House | Fairbanks | `64bbf8dc-7b0d-49bc-ac06-ef8dc80da3f0` | finished | PASS | 3.6 |
| [80004567](80004567/README.md) | Joslin, Falcon, House | Fairbanks | `1f6ac4a4-56d1-4bec-95c9-7db763df12f2` | finished | PASS | 3.5 |
| [80004569](80004569/README.md) | Oddfellows House | Fairbanks | `968b912c-f067-4fed-be97-3e865d0308b0` | finished | PASS | 3.5 |
| [82004900](82004900/README.md) | Chena Pump House | Fairbanks | `d0a1772c-c8ec-4535-a968-99934d18f193` | held | HELD | 3.2 |
| [82004901](82004901/README.md) | Davis, Mary Lee, House | Fairbanks | `a27488a9-6df3-42a4-8931-9b90ef923d30` | finished | PASS | 3.6 |
| [90000878](90000878/README.md) | Lacey Street Theatre | Fairbanks | `9bae5781-2d43-47cd-997f-d0a18585f2ee` | held | HELD | 3.0 |
| [90001472](90001472/README.md) | Main School | Fairbanks | `9c71ee80-fa9f-4378-af30-571821612b3a` | held | HELD | 3.2 |
| [92000444](92000444/README.md) | Rose Building | Fairbanks | `411054d9-95fe-44fe-ae47-51b404879e46` | held | HELD | 3.1 |
| [95001164](95001164/README.md) | F. E. Company Machine Shop | Fairbanks | `d13563b7-6ced-488c-9250-b4cbf8a8ca1e` | held | HELD | 3.0 |
| [96000095](96000095/README.md) | F. E. Company Manager's House | Fairbanks | `c97b88e8-57bb-40d3-bbf7-189835499f02` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 01000966 Illinois Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 04000186 F.E. Company Gold Dredge No. 5 — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run
- 100011912 Pike's Landing — status unmatched, held: site: tier S, never forced into a building footprint
- 100011920 Growden Memorial Ballpark — status unmatched, held: site: tier S, never forced into a building footprint
- 72001581 NENANA (steamer) — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run
- 78003423 Harding Railroad Car — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run
- 79003753 Chatanika Gold Camp — status unmatched, held: Chatanika Gold Camp CB12 complex (36x72ft bunkhouse/mess, 31x60ft bunkhouse + wing, five corrugated steel two-story buildings), no Overture candidates, tier C
- 79003755 Nabesna Gold Mine Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 80004568 Masonic Temple — status unmatched, held: Masonic Temple demolished 2018 after snow-load collapse, NRHP removal approved 2018 (in Text PDF); candidate footprint is not the temple, do not sculpt, tier C
- 82001619 Clay Street Cemetery (AHRS Site No. FAI-164) — status unmatched, held: site: tier S, never forced into a building footprint
- 84000637 Goldstream Dredge No. 8 — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85002730 Ladd Field — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87000703 Ester Camp Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 92000498 Discovery Claim on Pedro Creek — status unmatched, held: site: tier S, never forced into a building footprint
- 97000400 F. E. Company Housing — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 99000763 F.E. Company Dredge No. 2 — status unmatched, held: structure: tier S, buildings first, never forced into a footprint this run
