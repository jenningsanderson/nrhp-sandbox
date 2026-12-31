# Bristol County, Rhode Island — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `rhode-island-bristol-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 28 · sculpt scripts: 14 · census refs without sculpt: 14
- Index counts: `{"entries": 28, "finished": 5, "held": 9, "queued": 0, "unmatched": 14, "publishableRefs": 5}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [08000903](08000903/README.md) | Jackson, Benjamin Aborn, House | Barrington | `069ee931-a28f-43d3-b63d-14d64fb18521` | held | HELD | 3.3 |
| [100011435](100011435/README.md) | Allin, General Thomas, House | Barrington | `f983f600-9ea4-4d80-9379-7b508b1cef38` | finished | PASS | 3.6 |
| [70000011](70000011/README.md) | Bristol County Courthouse | Bristol | `0fd919a0-0f40-46cd-8690-95682ca20569` | held | HELD | 3.3 |
| [71000011](71000011/README.md) | Church, Benjamin, House | Bristol | `0b0b9419-e6d0-4fdf-9cf9-62e09bad408f` | held | HELD | 3.6 |
| [71000012](71000012/README.md) | Warren United Methodist Church and Parsonage | Warren | `1ebb0963-9cf6-4b4a-b4c3-02586754eeb4` | held | PASS | 3.8 |
| [72000015](72000015/README.md) | Bristol Customshouse and Post Office | Bristol | `96005301-6652-4a8d-b46a-9359dd257adc` | held | PASS | 3.5 |
| [72000016](72000016/README.md) | Longfield | Bristol | `25a321b6-6d45-46d6-92ae-3fc60712cc2c` | finished | PASS | 3.7 |
| [72000017](72000017/README.md) | Reynolds, Joseph, House | Bristol | `30a3118f-5074-4b59-8938-53a309d636a6` | finished | PASS | 3.7 |
| [73000048](73000048/README.md) | Bristol County Jail | Bristol | `08fa5df1-6e60-4656-a290-12c33c55df01` | finished | PASS | 3.6 |
| [76000037](76000037/README.md) | Belton Court | Barrington | `407ad3ce-5207-41a2-905f-c8b7b3eddc11` | held | HELD | 3.2 |
| [80000074](80000074/README.md) | Blithewold | Bristol | `43916201-4f81-4980-b12e-dbe4b005e290` | held | HELD | 3.4 |
| [88001127](88001127/README.md) | Whalley, William, Homestead | Little Compton | `628011a0-4087-4f6f-bde3-c418260b6a85` | held | PASS | 3.7 |
| [91001024](91001024/README.md) | St. Matthew's Episcopal Church | Barrington | `4467b210-cf2a-490f-a034-1a6cd3b195e3` | held | HELD | 3.4 |
| [96000891](96000891/README.md) | O'Bannon Mill | Barrington | `901f0a15-e33a-4318-9f5f-6c3b461c2936` | finished | PASS | 3.8 |

## Census refs without a sculpt script yet

- 03001000 Warren Waterfront Historic District (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 05000584 Alfred Drowne Road Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 08000152 Jennys Lane Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000887 Allen--West House — status unmatched, held: no defensible footprint in top candidates (all score 0, 106-158m from NRHP point); nomination coordinates 41.771844,-71.312189 not contained by any candidate; documented 27x27ft house+ell matches none; rematch around nomination coordinates needed
- 74000035 Warren Waterfront Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 75000053 Bristol Waterfront Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000038 Mount Hope Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 76000198 Barrington Civic Center — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 77000023 Mount Hope Farm — status unmatched, held: complex (7 contributing buildings), zero candidates within search radius of parcel point; mansion footprint rematch around Metacom Ave site plan needed, not forced
- 80000075 Poppasquash Farms Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001694 Nayatt Point Lighthouse — status unmatched, held: structure: tier S, never forced into a building footprint
- 87001696 Bristol Ferry Lighthouse — status unmatched, held: structure: tier S, never forced into a building footprint
- 88000282 Hog Island Shoal Lighthouse — status unmatched, held: structure: tier S, never forced into a building footprint
- 98000632 Juniper Hill Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
