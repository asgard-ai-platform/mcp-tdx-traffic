"""
TDX 路段編碼工具模組

涵蓋：v2 RoadLink Link/Shape/Milepost/Node/MilepostInterval 等
含 POST 查詢 (RoadLink 反查)

共 8 個工具
"""

from typing import Optional, List

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get, api_post


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_link(
    road_class: str = Field(default="city", description="道路類型: city/freeway/highway/provincial"),
    city: Optional[str] = Field(default=None, description="縣市代碼 (road_class=city)"),
    road_id: Optional[str] = Field(default=None, description="道路ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路段編碼(Link)資料。"""
    seg = {"city": "City", "freeway": "Freeway", "highway": "Highway", "provincial": "Provincial"}.get(road_class, "City")
    if road_class == "city" and city:
        path = f"/v2/Road/Link/City/{city}"
    else:
        path = f"/v2/Road/Link/{seg}"
    if road_id:
        path += f"/{road_id}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_link_shape(
    road_class: str = Field(default="city", description="道路類型: city/freeway/highway/provincial"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路段線型 GIS 資料。"""
    seg = {"city": "City", "freeway": "Freeway", "highway": "Highway", "provincial": "Provincial"}.get(road_class, "City")
    if road_class == "city" and city:
        path = f"/v2/Road/Link/Shape/City/{city}"
    else:
        path = f"/v2/Road/Link/Shape/{seg}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_node(
    road_class: str = Field(default="city", description="道路類型: city/freeway/highway/provincial"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路段節點(Node)資料。"""
    seg = {"city": "City", "freeway": "Freeway", "highway": "Highway", "provincial": "Provincial"}.get(road_class, "City")
    if road_class == "city" and city:
        path = f"/v2/Road/Node/City/{city}"
    else:
        path = f"/v2/Road/Node/{seg}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_milepost(
    road_class: str = Field(default="freeway", description="道路類型: freeway/highway/provincial"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得里程標(Milepost)資料。"""
    seg = {"freeway": "Freeway", "highway": "Highway", "provincial": "Provincial"}.get(road_class, "Freeway")
    return api_get(f"/v2/Road/Milepost/{seg}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_section(
    road_class: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路段區間資料。"""
    seg = {"city": "City", "freeway": "Freeway", "highway": "Highway"}.get(road_class, "City")
    if road_class == "city" and city:
        path = f"/v2/Road/Section/City/{city}"
    else:
        path = f"/v2/Road/Section/{seg}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_network_hierarchy(
    road_class: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得道路路網層級。"""
    seg = {"city": "City", "freeway": "Freeway", "highway": "Highway"}.get(road_class, "City")
    if road_class == "city" and city:
        path = f"/v2/Road/NetworkHierarchy/City/{city}"
    else:
        path = f"/v2/Road/NetworkHierarchy/{seg}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, openWorldHint=True))
def post_road_link_query(
    link_ids: List[str] = Field(description="路段ID清單"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """以路段ID清單批次查詢路段資料（POST）。"""
    return api_post("/v2/Road/Link/Query", {"LinkIDs": link_ids}, service=service)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_data_version(
    road_class: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路段編碼資料版本。"""
    seg = {"city": "City", "freeway": "Freeway", "highway": "Highway"}.get(road_class, "City")
    if road_class == "city" and city:
        path = f"/v2/Road/DataVersion/City/{city}"
    else:
        path = f"/v2/Road/DataVersion/{seg}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
