"""原有 Python 查询名的参数适配，调用根包提供的原生查询。"""

from __future__ import annotations

from collections.abc import Mapping
from datetime import datetime, time
from functools import wraps

from . import models, quotes
from .api import _date_text, _ths_code, _ths_codes
from .models import Block, HotBlockCalendarBlock
from ._records import QuoteRecord


# Simple renames share the same forwarding path. The pairs map old keyword
# names to the published argument names of the corresponding Go query.
_RENAMED = {
    "analyze_security_limit_up": ("limit_up_analysis", ("security", "ths_code")),
    "calculate_security_realtime_statistics": ("realtime_statistics",),
    "get_account_watchlist": ("watchlist",),
    "get_account_watchlist_groups": ("watchlist_groups",),
    "get_market_metadata": ("market_metadata",),
    "get_market_security_names": ("market_security_names",),
    "get_security_concept_tags": ("concept_tags", ("security", "ths_code")),
    "get_security_industry": ("industry", ("security", "ths_code")),
    "get_security_popularity_rank": ("popularity_rank", ("security", "ths_code")),
    "get_security_price_limit_events": ("price_limit_events", ("security", "ths_code")),
    "get_security_short_term_highlights": ("short_term_highlights", ("security", "ths_code")),
    "get_security_trading_timeline": ("trading_timeline", ("security", "ths_code")),
    "list_commodity_stock_linkage_news": ("commodity_stock_linkage_news",),
    "list_futures_related_securities": ("futures_related_securities",),
    "list_hot_block_calendar_events": ("hot_block_calendar_events",),
    "list_index_call_auction_quotes": ("index_call_auction_quotes",),
    "list_industry_children": ("industry_children",),
    "list_market_call_auction_unusual_events": ("market_call_auction_unusual_events",),
    "list_market_change_events": ("market_change_events",),
    "list_market_securities": ("market_securities",),
    "list_market_short_term_events": ("market_short_term_events",),
    "list_news_flash_items": ("news_flashes",),
    "list_related_security_performances": ("related_security_performances", ("security", "ths_code")),
    "list_securities_by_realtime_signal": ("securities_by_realtime_signal",),
    "list_security_ah_relations": ("ah_relations", ("security", "ths_code")),
    "list_security_block_memberships": ("block_memberships", ("security", "ths_code")),
    "list_security_corporate_actions": ("corporate_actions", ("security", "ths_code")),
    "list_security_daily_capital_flows": ("daily_capital_flows",),
    "list_security_daily_k_lines_with_previous_close": ("daily_previous_closes", ("security", "ths_code")),
    "list_security_extended_hours_intraday_bars": ("extended_hours_intraday_bars", ("security", "ths_code")),
    "list_security_financial_snapshots": ("financial_snapshots",),
    "list_security_futures_relations": ("futures_relations",),
    "list_security_industry_mappings": ("industry_mappings",),
    "list_security_intraday_bars": ("intraday_bars", ("security", "ths_code")),
    "list_security_k_lines": ("k_lines", ("security", "ths_code")),
    "list_security_link_relations": ("link_relations",),
    "list_security_news_markers": ("news_markers", ("security", "ths_code")),
    "list_security_option_greeks": ("option_greeks",),
    "list_security_order_books": ("order_books",),
    "list_security_price_volume_levels": ("price_volume_levels", ("security", "ths_code")),
    "list_security_time_and_sales_ticks": ("time_and_sales_ticks", ("security", "ths_code")),
    "list_wencai_expression_fields": ("wencai_expression_fields",),
    "list_wencai_hot_blocks": ("wencai_hot_blocks",),
    "rank_constituents_by_performance_contribution": ("rank_constituent_contributions",),
    "rank_related_securities": ("related_securities", ("security", "ths_code")),
    "search_securities": ("search_meta_tickers",),
}


def _identity(value):
    if isinstance(value, QuoteRecord):
        return value
    if isinstance(value, str):
        return {"ths_code": _ths_code(value)}
    if "security" in value:
        return {**{key: item for key, item in value.items() if key != "security"}, "ths_code": _ths_code(value["security"])}
    return value


def _normalize(target, values):
    for key, fn in {
        "ths_code": _ths_code,
        "securities": _ths_codes,
        "index": _identity,
        "industry": _identity,
        "benchmark": _identity,
    }.items():
        if values.get(key) is not None:
            values[key] = fn(values[key])
    if "date" in values and target in {"intraday_bars", "extended_hours_intraday_bars"}:
        values["date"] = _date_text(values["date"])
    if target == "search_meta_tickers":
        values.setdefault("market", "")
    return values


def _alias(name, target, renames):
    @wraps(getattr(quotes, target))
    def call(*args, **kwargs):
        if args and isinstance(args[0], Mapping):
            kwargs = dict(args[0]) | kwargs
            args = args[1:]
        for old, new in renames:
            if old in kwargs:
                kwargs[new] = kwargs.pop(old)
        if target == "futures_relations" and args:
            args = (_ths_codes(args[0]), *args[1:])
        return getattr(quotes, target)(*args, **_normalize(target, kwargs))

    call.__name__ = name
    return call


def _block(value):
    return Block(id=value) if isinstance(value, int) and not isinstance(value, bool) else value


def list_block_constituents(block, **kwargs) -> models.SecuritiesResult | None:
    return quotes.block_constituents(_block(block), **kwargs)


def rank_block_securities(block, **kwargs) -> models.SecuritiesResult | None:
    return quotes.block_constituents(_block(block), **kwargs)


def rank_block_securities_by_industry(block, **kwargs) -> models.SecuritiesResult | None:
    return quotes.block_constituents(_block(block), sort_id="84", **kwargs)


def rank_block_securities_by_wencai_field(block, field, **kwargs) -> models.WencaiBlockRankingResult | None:
    return quotes.block_constituents_by_wencai_field(_block(block), field, **kwargs)


def list_block_descriptions(blocks, *, timeout=None) -> list[models.BlockDescription] | None:
    securities = []
    for block in blocks:
        # 板块简介使用 URFI 完整证券代码。
        if isinstance(block, str):
            securities.append(_ths_code(block))
        elif isinstance(block, Mapping) and block.get("ths_code"):
            securities.append(_ths_code(block["ths_code"]))
        else:
            raise ValueError("板块简介需要板块证券代码，例如 URFI885338")
    return quotes.block_descriptions(securities, timeout=timeout)


def list_hot_event_news(block, range="", *, timeout=None) -> models.HotEventNewsResult | None:
    if isinstance(block, (int, str)):
        block = HotBlockCalendarBlock(code=str(block))
    return quotes.hot_event_news(block, range, timeout=timeout)


def _ticks(security, window, session, timeout) -> list[models.Tick] | None:
    code = _ths_code(security)
    if window.get("count") is not None:
        if session is None:
            return quotes.ticks(code, window["count"], timeout=timeout)
        return quotes.extended_hours_ticks(code, session, window["count"], timeout=timeout)
    if session is None:
        return quotes.ticks_by_time_range(code, window["start"], window["end"], timeout=timeout)
    return quotes.extended_hours_ticks_by_time_range(
        code, session, window["start"], window["end"], timeout=timeout,
    )


def list_security_ticks(security, window, *, timeout=None) -> list[models.Tick] | None:
    return _ticks(security, window, None, timeout)


def list_security_extended_hours_ticks(security, session, window, *, timeout=None) -> list[models.Tick] | None:
    return _ticks(security, window, session, timeout)


def list_security_call_auction_quotes(security, phase, date, *, timeout=None) -> list[models.CallAuctionQuote] | None:
    code = _ths_code(security)
    from ._records import _SHANGHAI

    day = date
    if isinstance(day, str):
        day = datetime.fromisoformat(day).date() if "T" in day else datetime.strptime(day.replace("-", ""), "%Y%m%d").date()
    elif isinstance(day, datetime):
        day = day.date()
    if phase == "opening":
        start, end = time(9, 15), time(9, 25)
    elif phase == "closing":
        start, end = time(14, 57), time(15)
    else:
        raise ValueError("phase 必须是 opening 或 closing")
    return quotes.call_auction_quotes(
        code, datetime.combine(day, start, tzinfo=_SHANGHAI),
        datetime.combine(day, end, tzinfo=_SHANGHAI), timeout=timeout,
    )


def list_security_news_events(security, timeline, window, *, timeout=None) -> models.SecurityNewsItemsResult | None:
    return quotes.news_events(
        _ths_code(security), timeline, window["start"], window["end"], timeout=timeout,
    )


def list_news_items(category, security="", market="", traversal=None, **kwargs) -> models.NewsResult | None:
    values = dict(traversal or {})
    values.update(kwargs)
    return quotes.news(category, _ths_code(security) if security else "", market, **values)


def list_security_research_reports(security, traversal=None, *, timeout=None) -> models.ResearchReportsResult | None:
    values = traversal or {}
    return quotes.research_reports(
        _ths_code(security), values.get("direction", ""), values.get("cursor", ""), timeout=timeout,
    )


for _name, (_target, *_renames) in _RENAMED.items():
    globals()[_name] = _alias(_name, _target, _renames)


__all__ = [
    *_RENAMED,
    "list_block_constituents",
    "rank_block_securities",
    "rank_block_securities_by_industry",
    "rank_block_securities_by_wencai_field",
    "list_block_descriptions",
    "list_hot_event_news",
    "list_security_ticks",
    "list_security_extended_hours_ticks",
    "list_security_call_auction_quotes",
    "list_security_news_events",
    "list_news_items",
    "list_security_research_reports",
]
