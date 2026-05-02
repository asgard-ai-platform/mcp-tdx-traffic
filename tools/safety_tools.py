"""
TDX 道安工具模組

涵蓋：v2 RoadSafety 交通事故/道安統計

共 3 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_accident(
    year: Optional[int] = Field(default=None, description="年度"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得交通事故資料。可依年度/縣市篩選。"""
    path = "/v2/RoadSafety/Accident"
    if year and city:
        path += f"/Year/{year}/City/{city}"
    elif year:
        path += f"/Year/{year}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_safety_stats(
    stat_type: str = Field(default="A1", description="統計類型: A1(死亡)/A2(受傷)/A3(財損)"),
    year: Optional[int] = Field(default=None, description="年度"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得道安統計。A1=死亡事故, A2=受傷事故, A3=財損事故。"""
    path = f"/v2/RoadSafety/Statistics/{stat_type}"
    if year and city:
        path += f"/Year/{year}/City/{city}"
    elif year:
        path += f"/Year/{year}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_road_safety_hotspot(
    year: Optional[int] = Field(default=None, description="年度"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得事故熱點。"""
    path = "/v2/RoadSafety/Hotspot"
    if year and city:
        path += f"/Year/{year}/City/{city}"
    elif year:
        path += f"/Year/{year}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
