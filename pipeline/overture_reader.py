#!/usr/bin/env python3
"""Overture STAC + HTTP range-read GeoParquet helpers for Helena.

Adapted from the Portland Historic Facades prototype. Only overlapping
Parquet row groups are transferred. UTM zone 12N (EPSG:32612) is used
for Helena metric area/distance calculations.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import io
import json
import math
import re
import time
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import quote, unquote, urlparse

import pyarrow.parquet as pq
import requests
from pyproj import Transformer
from shapely import wkb
from shapely.geometry import LineString, MultiPolygon, Point, Polygon, mapping, shape
from shapely.ops import transform as shapely_transform
from shapely.strtree import STRtree

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache"
OUT = ROOT / "public" / "data"
DEFAULT_BBOX = (-112.083282, 46.559223, -111.9352215, 46.6294806)  # Helena locality bbox
USER_AGENT = "HelenaProceduralBuildings/0.1 (open-data research prototype)"
NR_SERVICE = (
    "https://mapservices.nps.gov/arcgis/rest/services/"
    "cultural_resources/nrhp_locations/MapServer"
)
TO_UTM = Transformer.from_crs("EPSG:4326", "EPSG:32612", always_xy=True)
TO_WGS = Transformer.from_crs("EPSG:32612", "EPSG:4326", always_xy=True)


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def clean_text(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    return text or None


def slug_key(value: str) -> str:
    return hashlib.sha1(value.encode("utf-8")).hexdigest()[:16]


class Http:
    def __init__(self) -> None:
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT, "Accept": "application/json"})

    def get_json(self, url: str, params: dict[str, Any] | None = None, timeout: int = 60) -> Any:
        # The egress proxy intermittently drops connections to Wikimedia
        # hosts; a few retries with backoff ride through it.
        last_exc: Exception | None = None
        for attempt in range(5):
            try:
                response = self.session.get(url, params=params, timeout=timeout)
                response.raise_for_status()
                return response.json()
            except requests.RequestException as exc:
                last_exc = exc
                time.sleep(2 * (attempt + 1))
        raise last_exc  # type: ignore[misc]


    def head_ok(self, url: str) -> bool:
        try:
            response = self.session.head(url, timeout=20, allow_redirects=True)
            return response.status_code == 200
        except requests.RequestException:
            return False


HTTP = Http()


# ---------------------------------------------------------------------------
# Overture: STAC discovery + range-read GeoParquet
# ---------------------------------------------------------------------------


class RangeReader(io.RawIOBase):
    """Seekable HTTP range reader with a small block cache.

    DuckDB's httpfs cannot parse this sandbox's egress-proxy URL.  PyArrow
    only needs a seekable file object, and Parquet row-group statistics let us
    avoid transferring most of a several-hundred-megabyte Overture part file.
    The same code is useful outside the sandbox: it is a polite cloud-native
    GeoParquet reader rather than a download-everything script.
    """

    BLOCK = 1024 * 1024

    def __init__(self, url: str) -> None:
        self.url = url
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT})
        head = self.session.head(url, timeout=60, allow_redirects=True)
        head.raise_for_status()
        self.size = int(head.headers["Content-Length"])
        self.pos = 0
        self.cache: dict[int, bytes] = {}
        self.bytes_transferred = 0
        self.requests_made = 1

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def tell(self) -> int:
        return self.pos

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        if whence == io.SEEK_SET:
            self.pos = offset
        elif whence == io.SEEK_CUR:
            self.pos += offset
        elif whence == io.SEEK_END:
            self.pos = self.size + offset
        self.pos = max(0, min(self.pos, self.size))
        return self.pos

    def _block(self, index: int) -> bytes:
        if index not in self.cache:
            start = index * self.BLOCK
            end = min(self.size, start + self.BLOCK) - 1
            last_exc = None
            for attempt in range(5):
                try:
                    response = self.session.get(
                        self.url,
                        headers={"Range": f"bytes={start}-{end}"},
                        timeout=120,
                    )
                    response.raise_for_status()
                    if len(response.content) != end - start + 1:
                        raise requests.RequestException(
                            f"short range read: {len(response.content)} != {end - start + 1}"
                        )
                    break
                except requests.RequestException as exc:
                    last_exc = exc
                    time.sleep(2 * (attempt + 1))
            else:
                raise last_exc  # type: ignore[misc]
            self.cache[index] = response.content
            self.bytes_transferred += len(response.content)
            self.requests_made += 1
            if len(self.cache) > 96:
                self.cache.pop(next(iter(self.cache)))
        return self.cache[index]

    def read(self, size: int = -1) -> bytes:
        if size is None or size < 0:
            size = self.size - self.pos
        size = min(size, self.size - self.pos)
        if size <= 0:
            return b""
        chunks: list[bytes] = []
        remaining = size
        while remaining:
            index = self.pos // self.BLOCK
            within = self.pos % self.BLOCK
            block = self._block(index)
            take = min(remaining, len(block) - within)
            chunks.append(block[within : within + take])
            self.pos += take
            remaining -= take
        return b"".join(chunks)

    def readinto(self, buffer: bytearray) -> int:
        data = self.read(len(buffer))
        buffer[: len(data)] = data
        return len(data)


def bbox_intersects(a: Iterable[float], b: Iterable[float]) -> bool:
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    return ax0 <= bx1 and ax1 >= bx0 and ay0 <= by1 and ay1 >= by0


def overture_latest_release() -> str:
    catalog = HTTP.get_json("https://stac.overturemaps.org/catalog.json")
    return str(catalog["latest"])


def overture_part_urls(release: str, theme: str, type_: str, bbox: tuple[float, ...]) -> list[str]:
    collection = HTTP.get_json(
        f"https://stac.overturemaps.org/{release}/{theme}/{type_}/collection.json"
    )
    item_links = [link for link in collection["links"] if link.get("rel") == "item"]
    boxes = collection["extent"]["spatial"]["bbox"]
    # STAC collection extent: first bbox is the whole collection; the rest
    # align with item links in Overture's catalog.
    urls: list[str] = []
    for link, item_bbox in zip(item_links, boxes[1:]):
        if not bbox_intersects(item_bbox, bbox):
            continue
        item = HTTP.get_json(link["href"])
        asset = item["assets"].get("aws") or next(iter(item["assets"].values()))
        urls.append(asset["href"])
    return urls


def row_group_overlaps(metadata: Any, index: int, bbox: tuple[float, ...]) -> bool:
    row_group = metadata.row_group(index)
    stats: dict[str, Any] = {}
    for column_index in range(row_group.num_columns):
        column = row_group.column(column_index)
        if column.path_in_schema.startswith("bbox."):
            stats[column.path_in_schema] = column.statistics
    if len(stats) < 4:
        return True
    try:
        return (
            stats["bbox.xmin"].min <= bbox[2]
            and stats["bbox.xmax"].max >= bbox[0]
            and stats["bbox.ymin"].min <= bbox[3]
            and stats["bbox.ymax"].max >= bbox[1]
        )
    except Exception:
        return True


def read_overture_type(
    release: str,
    theme: str,
    type_: str,
    bbox: tuple[float, ...],
    columns: list[str],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    cache_name = f"overture-{release}-{theme}-{type_}-{slug_key(repr(bbox))}.json"
    cache_path = CACHE / cache_name
    if cache_path.exists():
        payload = json.loads(cache_path.read_text())
        return payload["rows"], payload["provenance"]

    urls = overture_part_urls(release, theme, type_, bbox)
    rows: list[dict[str, Any]] = []
    provenance: dict[str, Any] = {
        "theme": theme,
        "type": type_,
        "release": release,
        "part_files": urls,
        "row_groups_read": 0,
        "row_groups_total": 0,
        "bytes_transferred": 0,
        "http_requests": 0,
    }
    for url in urls:
        reader = RangeReader(url)
        parquet = pq.ParquetFile(reader)
        available = set(parquet.schema_arrow.names)
        wanted = [column for column in columns if column in available]
        provenance.setdefault("schema", {})[url] = {
            name: str(parquet.schema_arrow.field(name).type)
            for name in parquet.schema_arrow.names
        }
        provenance["row_groups_total"] += parquet.metadata.num_row_groups
        for index in range(parquet.metadata.num_row_groups):
            if not row_group_overlaps(parquet.metadata, index, bbox):
                continue
            provenance["row_groups_read"] += 1
            table = parquet.read_row_group(index, columns=wanted)
            for row in table.to_pylist():
                row_bbox = row.get("bbox") or {}
                if row_bbox and not bbox_intersects(
                    (
                        row_bbox.get("xmin", -180),
                        row_bbox.get("ymin", -90),
                        row_bbox.get("xmax", 180),
                        row_bbox.get("ymax", 90),
                    ),
                    bbox,
                ):
                    continue
                geometry = row.pop("geometry", None)
                if isinstance(geometry, (bytes, bytearray)):
                    row["geometry_wkb_hex"] = bytes(geometry).hex()
                rows.append(row)
        provenance["bytes_transferred"] += reader.bytes_transferred
        provenance["http_requests"] += reader.requests_made

    CACHE.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps({"rows": rows, "provenance": provenance}))
    return rows, provenance


def geom_from_row(row: dict[str, Any]) -> Any | None:
    raw = row.get("geometry_wkb_hex")
    if not raw:
        return None
    try:
        return wkb.loads(bytes.fromhex(raw))
    except Exception:
        return None


def primary_name(row: dict[str, Any]) -> str | None:
    names = row.get("names") or {}
    if isinstance(names, dict):
        return clean_text(names.get("primary"))
    return None


def source_summary(row: dict[str, Any]) -> list[dict[str, Any]]:
    result = []
    for source in row.get("sources") or []:
        if isinstance(source, dict):
            result.append(
                {
                    key: source.get(key)
                    for key in ("dataset", "license", "record_id", "confidence", "update_time")
                    if source.get(key) is not None
                }
            )
    return result


# ---------------------------------------------------------------------------
# National Register records
# ---------------------------------------------------------------------------



def to_utm(geom: Any) -> Any:
    return shapely_transform(TO_UTM.transform, geom)


def to_wgs(geom: Any) -> Any:
    return shapely_transform(TO_WGS.transform, geom)


