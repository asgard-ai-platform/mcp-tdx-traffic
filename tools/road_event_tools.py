"""
TDX 道路事件工具模組

涵蓋：v2 RoadEvent Construction/Detour/Closure/Incident/RoadActivity

共 3 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_event(
    event_type: str = Field(default="Construction", description="Construction/Detour/Closure/Incident/RoadActivity"),
    road_class: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼 (road_class=city)"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得道路事件(施工/繞道/封閉/事故/活動)。"""
    seg = {"city": "City", "freeway": "Freeway", "highway": "Highway"}.get(road_class, "City")
    path = f"/v2/Road/Event/{event_type}/{seg}"
    if road_class == "city" and city:
        path = f"/v2/Road/Event/{event_type}/City/{city}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_event_live(
    road_class: str = Field(default="city", description="道路類型: city/freeway/highway"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得即時道路事件。"""
    seg = {"city": "City", "freeway": "Freeway", "highway": "Highway"}.get(road_class, "City")
    path = f"/v2/Road/Event/Live/{seg}"
    if road_class == "city" and city:
        path = f"/v2/Road/Event/Live/City/{city}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_event_nearby(
    lat: float = Field(description="緯度"),
    lon: float = Field(description="經度"),
    dist: int = Field(default=1000, description="搜尋距離(公尺)"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得附近道路事件。"""
    # TDX 不提供 Road/Event/Live/NearBy 端點（verified 2026-04-27）
    # 請改用 get_road_event_live 並透過 filter_expr 篩選地理範圍。
    return {"error": "TDX 不提供道路事件附近查詢端點（Road/Event/Live/NearBy 不存在）。請使用 get_road_event_live 搭配 filter_expr 篩選。", "code": 501}
