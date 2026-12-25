# free signals: https://194-242-56-10.sslip.io/m/gh
"""
API 客户端模块：封装 Wind 投顾云端与本地接口。
"""

from .wfc_client import WFCClient
from .schemas import FundOverview, FundYieldPoint, InvestmentAdviceResult

__all__ = ["WFCClient", "FundOverview", "FundYieldPoint", "InvestmentAdviceResult"]
