"""
TDX 路況資訊工具模組

涵蓋：v2 Road/Traffic — VD/CCTV/CMS/ETag/ETagPair/Section/SectionLink/SectionShape/Live/CongestionLevel/News
道路類型：City / Freeway / Highway
附加：Authority, ETC統計, 有聲號誌(APS)

共 16 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

_ROAD_TYPES = {"city", "freeway", "highway"}


def _road_segment(road_type):
    return {"city": "City", "freeway": "Freeway", "highway": "Highway"}.get(road_type, "City")


def _traffic(resource, road_type="city", city=None, item_id=None, *, prefix="/v2/Road/Traffic",
             alternative=None, road_name=None, service="basic", **kw):
    seg = _road_segment(road_type)
    path = f"{prefix}/{resource}/{seg}"
    if road_type == "city" and city:
        path = f"{prefix}/{resource}/City/{city}"
    if item_id:
        path += f"/{item_id}"
    elif alternative and road_type == "freeway":
        path = f"{prefix}/{resource}/Freeway/Alternative/{alternative}"
    elif road_name and road_type == "freeway":
        path = f"{prefix}/{resource}/Freeway/RoadName/{road_name}"
    return api_get(path, service=service, **kw)


def _live(resource, road_type="city", city=None, item_id=None, *, alternative=None, road_name=None, service="basic", **kw):
    return _traffic(resource, road_type, city, item_id, prefix="/v2/Road/Traffic/Live",
                    alternative=alternative, road_name=road_name, service=service, **kw)


# ===========================================================================
# 靜態偵測器資料
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_vd(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼 (road_type=city 時)"),
    vd_id: Optional[str] = Field(default=None, description="VD 偵測器ID"),
    near_by: Optional[str] = Field(default=None, description="附近查詢 lat,lon,dist_m"),
    alternative: Optional[str] = Field(default=None, description="替代道路（freeway 用）"),
    road_name: Optional[str] = Field(default=None, description="道路名稱（freeway 用）"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得車輛偵測器(VD)基本資料。"""
    if near_by:
        parts = [p.strip() for p in near_by.split(",")]
        params = {"$spatialFilter": f"nearby({parts[0]},{parts[1]},{parts[2] if len(parts)>2 else '500'})"}
        return api_get("/v2/Road/Traffic/VD/NearBy", service="advanced", params=params,
                       top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    return _traffic("VD", road_type, city, vd_id, alternative=alternative, road_name=road_name,
                    service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_vd_live(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    vd_id: Optional[str] = Field(default=None, description="VD 偵測器ID"),
    alternative: Optional[str] = Field(default=None, description="替代道路"),
    road_name: Optional[str] = Field(default=None, description="道路名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得 VD 偵測器即時資料。"""
    return _live("VD", road_type, city, vd_id, alternative=alternative, road_name=road_name,
                 service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_cctv(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    cctv_id: Optional[str] = Field(default=None, description="CCTV ID"),
    near_by: Optional[str] = Field(default=None, description="附近查詢 lat,lon,dist_m"),
    alternative: Optional[str] = Field(default=None, description="替代道路"),
    road_name: Optional[str] = Field(default=None, description="道路名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得 CCTV 即時影像資料。"""
    if near_by:
        parts = [p.strip() for p in near_by.split(",")]
        params = {"$spatialFilter": f"nearby({parts[0]},{parts[1]},{parts[2] if len(parts)>2 else '500'})"}
        return api_get("/v2/Road/Traffic/CCTV/NearBy", service="advanced", params=params,
                       top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    return _traffic("CCTV", road_type, city, cctv_id, alternative=alternative, road_name=road_name,
                    service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_cms(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    cms_id: Optional[str] = Field(default=None, description="CMS ID"),
    near_by: Optional[str] = Field(default=None, description="附近查詢 lat,lon,dist_m"),
    alternative: Optional[str] = Field(default=None, description="替代道路"),
    road_name: Optional[str] = Field(default=None, description="道路名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得資訊可變標誌(CMS)基本資料。"""
    if near_by:
        parts = [p.strip() for p in near_by.split(",")]
        params = {"$spatialFilter": f"nearby({parts[0]},{parts[1]},{parts[2] if len(parts)>2 else '500'})"}
        return api_get("/v2/Road/Traffic/CMS/NearBy", service="advanced", params=params,
                       top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    return _traffic("CMS", road_type, city, cms_id, alternative=alternative, road_name=road_name,
                    service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_cms_live(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    cms_id: Optional[str] = Field(default=None, description="CMS ID"),
    alternative: Optional[str] = Field(default=None, description="替代道路"),
    road_name: Optional[str] = Field(default=None, description="道路名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得 CMS 即時顯示資料。"""
    return _live("CMS", road_type, city, cms_id, alternative=alternative, road_name=road_name,
                 service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_etag(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    gantry_id: Optional[str] = Field(default=None, description="ETag 門架ID"),
    near_by: Optional[str] = Field(default=None, description="附近查詢 lat,lon,dist_m"),
    alternative: Optional[str] = Field(default=None, description="替代道路"),
    road_name: Optional[str] = Field(default=None, description="道路名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得 ETag 門架基本資料。"""
    if near_by:
        parts = [p.strip() for p in near_by.split(",")]
        params = {"$spatialFilter": f"nearby({parts[0]},{parts[1]},{parts[2] if len(parts)>2 else '500'})"}
        return api_get("/v2/Road/Traffic/ETag/NearBy", service="advanced", params=params,
                       top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    return _traffic("ETag", road_type, city, gantry_id, alternative=alternative, road_name=road_name,
                    service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_etag_pair(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    pair_id: Optional[str] = Field(default=None, description="ETag 配對ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得 ETag 配對基本資料。"""
    return _traffic("ETagPair", road_type, city, pair_id, service=service,
                    top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_etag_live(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    pair_id: Optional[str] = Field(default=None, description="ETag 配對ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得 ETag 即時旅行時間。"""
    return _live("ETag", road_type, city, pair_id, service=service,
                 top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_section(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    section_id: Optional[str] = Field(default=None, description="路段ID"),
    resource: str = Field(default="Section", description="Section/SectionLink/SectionShape"),
    alternative: Optional[str] = Field(default=None, description="替代道路"),
    road_name: Optional[str] = Field(default=None, description="道路名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路段基本/路段連結/路段線型資料。resource: Section/SectionLink/SectionShape。"""
    return _traffic(resource, road_type, city, section_id, alternative=alternative, road_name=road_name,
                    service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_live(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    section_id: Optional[str] = Field(default=None, description="路段ID"),
    alternative: Optional[str] = Field(default=None, description="替代道路"),
    road_name: Optional[str] = Field(default=None, description="道路名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得道路即時路況（速度/旅行時間）。"""
    seg = _road_segment(road_type)
    if road_type == "city" and city:
        path = f"/v2/Road/Traffic/Live/City/{city}"
        if section_id:
            path += f"/{section_id}"
    else:
        path = f"/v2/Road/Traffic/Live/{seg}"
        if section_id:
            path += f"/{section_id}"
        elif alternative:
            path += f"/Alternative/{alternative}"
        elif road_name:
            path += f"/RoadName/{road_name}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_congestion_level(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼 (road_type=city)"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得道路壅塞等級。"""
    return _traffic("CongestionLevel", road_type, city, service=service,
                    top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_news(
    road_type: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路況最新消息。"""
    return _live("News", road_type, city, service=service,
                 top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_authority(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路況業管機關。"""
    return api_get("/v2/Road/Traffic/Basic/Authority", service=service,
                   top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_etag_stats(
    metric: str = Field(default="M03A", description="統計指標: M03A/M04A/M05A/M06A/M07A/M08A"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得 ETC 統計資料（國道計程收費）。指標：M03A(5分鐘車流)/M04A(旅行時間)/M05A(旅次)/M06A(OD)/M07A(高架)/M08A(30秒)。"""
    return api_get(f"/v1/ETagStats/{metric}/NFB", service=service,
                   top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_traffic_aps(
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得有聲號誌(APS)資料。不帶 city 查業管機關。"""
    if city:
        path = f"/v1/Traffic/Road/APS/City/{city}"
    else:
        path = "/v1/Traffic/Road/APS/Authority"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
