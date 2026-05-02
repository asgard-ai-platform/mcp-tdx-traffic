"""
TDX 空間參照工具模組

涵蓋：v2 SpatialReference Coordinate/Milepost/ReferencePoint/Section/Link

共 5 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_spatial_ref(
    ref_type: str = Field(description="Coordinate/Milepost/ReferencePoint/Section/Link"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得空間參照資料。ref_type: Coordinate/Milepost/ReferencePoint/Section/Link。"""
    return api_get(f"/v2/SpatialReference/{ref_type}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
