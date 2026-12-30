"""Read a few buildings from Overture's public files without downloading a whole state.

For one GERS ID, Overture's registry is quicker: uvx overturemaps gers <id>
"""
from concurrent.futures import ThreadPoolExecutor

BUCKET = "overturemaps-us-west-2"


def buildings_near(points, columns, degrees, ids=None):
    """(release, rows) from the newest release: buildings within `degrees` of any lon/lat point.

    Only the parts of the files that cover a point are read. `ids` keeps just those GERS IDs.
    """
    import pyarrow as pa, pyarrow.compute as pc, pyarrow.fs as fs, pyarrow.parquet as pq
    s3 = fs.S3FileSystem(anonymous=True, region="us-west-2")
    ls = lambda path: s3.get_file_info(fs.FileSelector(f"{BUCKET}/{path}"))
    release = max(i.base_name for i in ls("release/") if i.type == fs.FileType.Directory)

    def parts(path):
        meta = pq.ParquetFile(path, filesystem=s3).metadata
        col = {meta.row_group(0).column(i).path_in_schema: i for i in range(meta.num_columns)}
        found = []
        for g in range(meta.num_row_groups):
            s = lambda k: meta.row_group(g).column(col["bbox." + k]).statistics
            x0, x1 = s("xmin").min - degrees, s("xmax").max + degrees
            y0, y1 = s("ymin").min - degrees, s("ymax").max + degrees
            inside = [(x, y) for x, y in points if x0 <= x <= x1 and y0 <= y <= y1]
            if inside: found.append((path, g, inside))
        return found

    def read(part):
        path, g, inside = part
        f = pq.ParquetFile(path, filesystem=s3)
        if ids is not None:
            keep = pc.is_in(f.read_row_group(g, columns=["id"], use_threads=False)["id"], value_set=pa.array(list(ids)))
        else:
            box = f.read_row_group(g, columns=["bbox"], use_threads=False)["bbox"].combine_chunks()
            side = {k: pc.struct_field(box, k) for k in ("xmin", "xmax", "ymin", "ymax")}
            keep = pa.array([False] * len(box))
            for x, y in inside:
                keep = pc.or_(keep, pc.and_(
                    pc.and_(pc.less(side["xmin"], x + degrees), pc.greater(side["xmax"], x - degrees)),
                    pc.and_(pc.less(side["ymin"], y + degrees), pc.greater(side["ymax"], y - degrees))))
        if not pc.any(keep).as_py(): return []
        return f.read_row_group(g, columns=columns, use_threads=False).filter(keep).to_pylist()

    files = [i.path for i in ls(f"release/{release}/theme=buildings/type=building/") if i.path.endswith(".parquet")]
    with ThreadPoolExecutor(16) as pool:
        todo = [p for found in pool.map(parts, files) for p in found]
        return release, [r for rows in pool.map(read, todo) for r in rows]
