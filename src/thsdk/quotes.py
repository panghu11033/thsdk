"""同步行情与账号业务接口，查询返回 dataclass。"""

from collections.abc import Mapping, Sequence
from datetime import date, datetime
from types import FunctionType as _FunctionType
from typing import Any, Callable, Literal, Protocol, TypeVar

from . import models
from ._quote_queries import call_quote
from ._records import QuoteRecord as _QuoteRecord


_Row = TypeVar("_Row", bound=_QuoteRecord)


class _PagedQuery(Protocol[_Row]):
    def __call__(
        self, offset: int = 0, limit: int = 0, *, timeout: float | None = None,
    ) -> list[_Row] | None: ...


class _ByCodesQuery(Protocol[_Row]):
    def __call__(
        self, securities: Sequence[str], *, timeout: float | None = None,
    ) -> list[_Row] | None: ...


def _call(method: str, params: dict[str, Any]) -> Any:
    # The native bindings pass only their declared arguments.
    timeout = params.pop("timeout")
    return call_quote(method, params or None, timeout=timeout)


def _describe(
    query: Callable[..., Any], method: str, row: type[_QuoteRecord], description: str,
) -> None:
    query.__name__ = query.__qualname__ = method
    query.__annotations__["return"] = list[row] | None
    query.__doc__ = description


def _paged(method: str, row: type[_Row], description: str) -> _PagedQuery[_Row]:
    def query(offset: int = 0, limit: int = 0, *, timeout: float | None = None) -> Any:
        return call_quote(method, {"offset": offset, "limit": limit}, timeout=timeout)

    _describe(query, method, row, description)
    return query


def _by_codes(method: str, row: type[_Row], description: str) -> _ByCodesQuery[_Row]:
    def query(securities: Sequence[str], *, timeout: float | None = None) -> Any:
        return call_quote(method, {"securities": securities}, timeout=timeout)

    _describe(query, method, row, description)
    return query


a_share_quotes_by_code = _by_codes("a_share_quotes_by_code", models.AShareQuote,
    'AShareQuotesByCode 按证券代码查询沪深京 A 股表头的最新行情，适合比较指定股票的价格、成交、资金和估值。')


def account_permissions(*, timeout: float | None = None) -> models.AccountPermissions:
    "AccountPermissions 返回当前同花顺登录会话在本地解析的增值行情权限。"
    return _call("account_permissions", locals())


def add_watchlist_group_securities(
    group_id: int, securities: Sequence[str], *, timeout: float | None = None,
) -> models.WatchlistGroups | None:
    "AddWatchlistGroupSecurities 向当前账号的指定云端自定义分组追加证券并返回全部分组快照。"
    return _call("add_watchlist_group_securities", locals())


def add_watchlist_securities(
    securities: Sequence[str], add_to_front: bool = False, *, timeout: float | None = None,
) -> models.WatchlistUpdate | None:
    "AddWatchlistSecurities 向当前账号的云端主自选股列表追加证券，返回写入后的版本与顺序。"
    return _call("add_watchlist_securities", locals())


def ah_relations(ths_code: str, *, timeout: float | None = None) -> list[models.AHRelation] | None:
    "AHRelations 查找一只 A 股或 H 股对应的另一地同公司上市证券，提供 AH 比价所需的双市场身份。"
    return _call("ah_relations", locals())


all_a_share_quotes = _paged("all_a_share_quotes", models.AShareQuote,
    'AllAShareQuotes 查询同花顺境内“全部 A 股”当前涨跌榜，适合浏览沪深京个股市场。')
all_block_quotes = _paged("all_block_quotes", models.BlockIndexQuote,
    'AllBlockQuotes 查询同花顺“全部板块”目录的当前涨跌榜，浏览同花顺行业、概念、地域等板块指数。')
all_index_quotes = _paged("all_index_quotes", models.IndexTableQuote,
    'AllIndexQuotes 查询同花顺沪深京市场“全部指数”目录中的境内指数当前行情，适合扫描 A 股宽基、规模和主题等指数的强弱。')
americas_index_quotes = _paged("americas_index_quotes", models.GlobalIndexQuote,
    'AmericasIndexQuotes 查询同花顺全球指数“美洲”分区的当前指数行情，适合查美国及美洲其他市场的大盘基准。')
asia_pacific_index_quotes = _paged("asia_pacific_index_quotes", models.GlobalIndexQuote,
    'AsiaPacificIndexQuotes 查询同花顺全球指数“亚太”分区的当前指数行情，适合查日本、韩国、澳大利亚等亚太市场基准。')
b_share_quotes = _paged("b_share_quotes", models.BShareQuote,
    'BShareQuotes 查询同花顺“全部 B 股”的当前涨跌榜，覆盖沪市 B 股与深市 B 股的目录成分。')
b_share_quotes_by_code = _by_codes("b_share_quotes_by_code", models.BShareQuote,
    'BShareQuotesByCode 按证券代码查询沪深 B 股的当前行情，适合比较指定 B 股的价格、成交量和估值。')
basic_exchange_rate_quotes = _paged("basic_exchange_rate_quotes", models.ExchangeRateQuote,
    'BasicExchangeRateQuotes 查询同花顺“基本汇率”市场 UFXB 的当前行情，适合查看英镑兑美元、欧元兑美元等基本外汇品种。')
beijing_a_share_quotes = _paged("beijing_a_share_quotes", models.AShareQuote,
    'BeijingAShareQuotes 查询同花顺“京市 A 股”目录的当前涨跌榜，适合观察北交所 A 股个股表现。')
beijing_bond_quotes = _paged("beijing_bond_quotes", models.BondQuote,
    'BeijingBondQuotes 查询同花顺“北证债券”目录的当前债券行情，适合筛选北交所债券涨跌及成交。')


def block_constituents(
    block: models.Block | Mapping[str, Any],
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_id: str = "",
    sort_order: str = "",
    exclude_securities: Sequence[str] = (),
    exclude_blocks: Sequence[models.Block | Mapping[str, Any]] = (),
    func_period: str = "",
    *, timeout: float | None = None,
) -> models.SecuritiesResult | None:
    "BlockConstituents 按同花顺板块 ID 查询证券或子板块清单，支持服务端排序、分页和排除条件。"
    return _call("block_constituents", locals())


def block_constituents_by_wencai_field(
    block: models.Block | Mapping[str, Any],
    field: models.WencaiField | Mapping[str, Any],
    offset: int = 0,
    limit: int = 0,
    sort_order: str = "",
    *, timeout: float | None = None,
) -> models.WencaiBlockRankingResult | None:
    "BlockConstituentsByWencaiField 用问财动态字段排列某个板块的证券，适合查看板块内个股热度、问财专有指标等排行。"
    return _call("block_constituents_by_wencai_field", locals())


block_descriptions = _by_codes("block_descriptions", models.BlockDescription,
    'BlockDescriptions 批量查询 URFI 行业、概念等指数证券的板块定义与简介。')
block_index_quotes_by_code = _by_codes("block_index_quotes_by_code", models.BlockIndexQuote,
    'BlockIndexQuotesByCode 按证券代码查询同花顺行业、概念、地域、大盘风向等板块指数的当前强弱。')


def block_memberships(ths_code: str, *, timeout: float | None = None) -> list[models.BlockMembership] | None:
    "BlockMemberships 查询个股所属行业、概念、地域或指数板块，适合从单股发现板块并展开同板块成分。"
    return _call("block_memberships", locals())


bmd_futures_quotes = _paged("bmd_futures_quotes", models.FuturesQuote,
    'BMDFuturesQuotes 查询同花顺“马来西亚 BMD”目录的当前期货行情，适合浏览该商品市场的期货合约。')
bond_quotes_by_code = _by_codes("bond_quotes_by_code", models.BondQuote,
    'BondQuotesByCode 按证券代码查询指定债券或回购品种的当前同花顺债券表头行情。')
bond_repo_quotes = _paged("bond_repo_quotes", models.BondQuote,
    'BondRepoQuotes 查询同花顺债券“回购”目录的当前行情，适合查看交易所国债逆回购等回购品种。')


def calendar(
    start_date: str | date | datetime, end_date: str | date | datetime, *, timeout: float | None = None,
) -> models.CalendarResult | None:
    "Calendar 查询 A 股历史交易日历，适合对齐多个个股或指数最近 N 个实际交易日。"
    return _call("calendar", locals())


def call_auction_quotes(
    ths_code: str,
    start: str | date | datetime,
    end: str | date | datetime,
    *, timeout: float | None = None,
) -> list[models.CallAuctionQuote] | None:
    "CallAuctionQuotes 查询单只证券在指定时段的集合竞价序列，适合观察开盘前或收盘前虚拟撮合。"
    return _call("call_auction_quotes", locals())


cbot_futures_quotes = _paged("cbot_futures_quotes", models.FuturesQuote,
    'CBOTFuturesQuotes 查询同花顺“芝加哥 CBOT”目录的当前期货行情，适合查看谷物和大豆等合约的盘面。')
cffex_futures_quotes = _paged("cffex_futures_quotes", models.CFFEXFuturesQuote,
    'CFFEXFuturesQuotes 查询同花顺“中金所”当前期货行情，覆盖 UIFF 行情市场服务端收录的股指、国债等合约。')
cffex_futures_quotes_by_code = _by_codes("cffex_futures_quotes_by_code", models.CFFEXFuturesQuote,
    'CFFEXFuturesQuotesByCode 按合约代码查询中金所期货的当前详细行情，适合比较 IF、IH、IC、IM 股指合约与对应现货基差。')


def check_market_timeline_readiness(
    market: str, time_index_day: str = "", *, timeout: float | None = None,
) -> models.MarketTimelineReadinessResult | None:
    "CheckMarketTimelineReadiness 校验同花顺行情服务是否已接受某市场的时间索引，适合处理实时行情初始化与切换。"
    return _call("check_market_timeline_readiness", locals())


chi_next_quotes = _paged("chi_next_quotes", models.AShareQuote,
    'ChiNextQuotes 查询同花顺“创业板”目录的当前个股涨跌榜，适合观察深圳创业板上市股票。')
china_us_linkage_quotes = _paged("china_us_linkage_quotes", models.ChinaUSLinkageQuote,
    'ChinaUSLinkageQuotes 查询同花顺“中美联动”目录中的当前美股报价及其对应的 A 股主题。')

china_us_linkage_quotes_by_code = _by_codes("china_us_linkage_quotes_by_code", models.ChinaUSLinkageQuote,
    'ChinaUSLinkageQuotesByCode 按已知美股代码查当前美股行情及服务端维护的 A 股关联主题。')


def clear_watchlist(*, timeout: float | None = None) -> models.WatchlistUpdate | None:
    "ClearWatchlist 清空当前登录账号的云端主自选股列表并返回写入结果。"
    return _call("clear_watchlist", locals())


comex_futures_quotes = _paged("comex_futures_quotes", models.FuturesQuote,
    'COMEXFuturesQuotes 查询同花顺“纽约 COMEX”目录的当前期货行情，适合跟踪黄金、白银、铜等外盘金属合约。')


def commodity_stock_linkage_news(
    commodity_index: models.CommodityIndex | Mapping[str, Any], *, timeout: float | None = None,
) -> models.CommodityStockLinkageNewsResult | None:
    "CommodityStockLinkageNews 查询特定商品指数与股票联动的资讯，适合了解商品行情与相关股题材的背景。"
    return _call("commodity_stock_linkage_news", locals())


concept_block_quotes = _paged("concept_block_quotes", models.BlockIndexQuote,
    'ConceptBlockQuotes 查询同花顺“概念板块”目录的当前涨跌榜，适合比较题材、主题概念热度。')


def concept_tags(ths_code: str, *, timeout: float | None = None) -> models.ConceptTagsResult | None:
    "ConceptTags 查询个股详情的概念词云标签，适合发现个股的常见题材及其关联权重。"
    return _call("concept_tags", locals())


convertible_bond_quotes = _paged("convertible_bond_quotes", models.BondQuote,
    'ConvertibleBondQuotes 查询沪深可转债目录的当前涨跌榜，适合挑选涨跌、成交活跃的上市可转债。')


def convertible_bond_realtime_snapshots(
    securities: Sequence[str], additional_fields: Sequence[int] = (), *, timeout: float | None = None,
) -> models.ConvertibleBondRealtimeSnapshotsResult | None:
    "ConvertibleBondRealtimeSnapshots 批量查询同一市场的可转债实时快照，适合查看当前债券价格、涨跌、成交、盘口、票面利率和利息。"
    return _call("convertible_bond_realtime_snapshots", locals())


def corporate_actions(
    ths_code: str,
    start: int,
    end: int,
    adjust: int,
    period: int,
    *, timeout: float | None = None,
) -> list[models.CorporateAction] | None:
    "CorporateActions 查询单只证券一段时间的分红、送转、配股等历史公司行动。"
    return _call("corporate_actions", locals())


def create_watchlist_group(
    name: str, securities: Sequence[str] = (), *, timeout: float | None = None,
) -> models.WatchlistGroups | None:
    "CreateWatchlistGroup 在当前登录账号新建云端自定义自选组，可同时保存初始成员。"
    return _call("create_watchlist_group", locals())


cross_exchange_rate_quotes = _paged("cross_exchange_rate_quotes", models.ExchangeRateQuote,
    'CrossExchangeRateQuotes 查询同花顺 UFXC“交叉汇率”市场的当前行情，适合找两个非美元货币之间的直接报价。')
csi_series_index_quotes = _paged("csi_series_index_quotes", models.IndexTableQuote,
    'CSISeriesIndexQuotes 查询同花顺“中证系列指数”目录的当前涨跌榜，适合比较中证系列宽基和规模指数。')
daily_capital_flows = _by_codes("daily_capital_flows", models.DailyCapitalFlow,
    'DailyCapitalFlows 批量查询证券当日累计的资金分档统计，适合比较 A 股个股的主买、主卖及被动成交。')


def daily_previous_closes(
    ths_code: str,
    start: int,
    end: int,
    adjust: int,
    *, timeout: float | None = None,
) -> list[models.DailyPreviousClose] | None:
    "DailyPreviousCloses 查询一只证券每个交易日的昨收基准价，适合用对应日期的参考价计算涨跌幅。"
    return _call("daily_previous_closes", locals())


dce_futures_quotes = _paged("dce_futures_quotes", models.DomesticFuturesQuote,
    'DCEFuturesQuotes 查询大连商品交易所 UCFD 市场的当前期货行情，适合浏览豆粕、铁矿石等大商所品种。')
dce_night_futures_quotes = _paged("dce_night_futures_quotes", models.DomesticFuturesQuote,
    'DCENightFuturesQuotes 查询同花顺“大商所夜盘”目录的合约当前行情，适合找服务端收录的夜盘交易品种。')


def delete_watchlist_group(group_id: int, *, timeout: float | None = None) -> models.WatchlistGroups | None:
    "DeleteWatchlistGroup 删除当前账号指定的云端自定义自选组及其组内成员关系。"
    return _call("delete_watchlist_group", locals())


delisting_period_stock_quotes = _paged("delisting_period_stock_quotes", models.AShareQuote,
    'DelistingPeriodStockQuotes 查询同花顺“退市整理”目录中股票的当前涨跌榜。')
discount_bond_quotes = _paged("discount_bond_quotes", models.BondQuote,
    'DiscountBondQuotes 查询同花顺“贴现债”目录的当前债券行情，适合观察折价发行债券的价格和成交。')
domestic_futures_quotes_by_code = _by_codes("domestic_futures_quotes_by_code", models.DomesticFuturesQuote,
    'DomesticFuturesQuotesByCode 按合约代码查询境内普通商品期货的当前详细行情。')

dow_jones_constituent_quotes = _paged("dow_jones_constituent_quotes", models.OverseasStockQuote,
    'DowJonesConstituentQuotes 查询同花顺“道指成分股”目录的当前美股个股涨跌榜。')


def dragon_tiger_active_trader_quotes(
    date: str | date | datetime,
    offset: int = 0,
    limit: int = 0,
    *, timeout: float | None = None,
) -> list[models.DragonTigerQuote] | None:
    "DragonTigerActiveTraderQuotes 查询精选策略龙虎榜“一线游资”名单及上榜明细，适合观察游资席位参与的个股。"
    return _call("dragon_tiger_active_trader_quotes", locals())


def dragon_tiger_institution_quotes(
    date: str | date | datetime,
    offset: int = 0,
    limit: int = 0,
    *, timeout: float | None = None,
) -> list[models.DragonTigerQuote] | None:
    "DragonTigerInstitutionQuotes 查询精选策略龙虎榜“机构参与”名单及上榜明细，适合比较机构参与股的资金方向。"
    return _call("dragon_tiger_institution_quotes", locals())


dragon_tiger_news = _paged("dragon_tiger_news", models.DragonTigerNewsItem,
    'DragonTigerNews 查询精选策略龙虎榜“龙虎解读”资讯列表，适合为资金异动和上榜标的补充报道。')


def dragon_tiger_profit_effect(
    start: int, end: int, *, timeout: float | None = None,
) -> models.DragonTigerProfitEffectResult | None:
    "DragonTigerProfitEffect 查询精选策略“龙虎榜赚钱效应”历史日线，对比昨日上榜组合和上证 50 各日涨幅。"
    return _call("dragon_tiger_profit_effect", locals())


def dragon_tiger_quotes(
    date: str | date | datetime,
    offset: int = 0,
    limit: int = 0,
    *, timeout: float | None = None,
) -> list[models.DragonTigerQuote] | None:
    "DragonTigerQuotes 查询精选策略龙虎榜“全部上榜”名单和明细，适合按交易日找沪深上榜股与上榜原因。"
    return _call("dragon_tiger_quotes", locals())


def dragon_tiger_trading_amounts(
    start: int, end: int, *, timeout: float | None = None,
) -> list[models.DragonTigerTradingAmount] | None:
    "DragonTigerTradingAmounts 查询精选策略龙虎榜“买卖金额”历史日序列，适合观察整个上榜组合的买卖力度。"
    return _call("dragon_tiger_trading_amounts", locals())


earnings_growth_forecast_quotes = _paged("earnings_growth_forecast_quotes", models.EarningsGrowthForecastQuote,
    'EarningsGrowthForecastQuotes 查询精选策略“业绩预增”选股名单及最新业绩预告，适合发现净利润增长预告股票。')

enterprise_bond_quotes = _paged("enterprise_bond_quotes", models.BondQuote,
    'EnterpriseBondQuotes 查询同花顺“企业债”目录的当前债券涨跌榜，适合浏览这个分类中的债券。')
etf_quotes = _paged("etf_quotes", models.FundQuote,
    'ETFQuotes 查询同花顺“ETF 基金”目录的当前挂牌行情，适合比较交易型基金当日强弱与流动性。')
europe_africa_middle_east_index_quotes = _paged("europe_africa_middle_east_index_quotes", models.GlobalIndexQuote,
    'EuropeAfricaMiddleEastIndexQuotes 查询同花顺全球指数“欧非中东”分区的当前指数行情，适合查欧洲、非洲和中东市场基准。')

exchange_rate_quotes_by_code = _by_codes("exchange_rate_quotes_by_code", models.ExchangeRateQuote,
    'ExchangeRateQuotesByCode 按货币对代码查询基本、交叉和反向汇率的当前详细报价，适合精确跟踪指定外汇品种。')


def exchange_rates(
    market: str,
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_id: str = "",
    sort_order: str = "",
    *, timeout: float | None = None,
) -> models.ExchangeRatesResult | None:
    "ExchangeRates 列出同花顺基本、交叉或反向汇率的可查询品种，适合定位某个报价方向的完整货币对代码。"
    return _call("exchange_rates", locals())


def extended_hours_intraday_bars(
    ths_code: str,
    session: str,
    date: str,
    *, timeout: float | None = None,
) -> list[models.IntradayBar] | None:
    "ExtendedHoursIntradayBars 查询一只美股盘前或盘后的分时线，适合观察指定交易日延长交易时段的价格变化。"
    return _call("extended_hours_intraday_bars", locals())


def extended_hours_ticks(
    ths_code: str,
    session: str,
    count: int,
    *, timeout: float | None = None,
) -> list[models.Tick] | None:
    "ExtendedHoursTicks 查询一只美股盘前或盘后的最新逐笔成交明细。"
    return _call("extended_hours_ticks", locals())


def extended_hours_ticks_by_time_range(
    ths_code: str,
    session: str,
    start: str | date | datetime,
    end: str | date | datetime,
    *, timeout: float | None = None,
) -> list[models.Tick] | None:
    "ExtendedHoursTicksByTimeRange 查询一只美股明确时间范围内的盘前或盘后逐笔成交，可跟踪财报发布前后的成交流水。"
    return _call("extended_hours_ticks_by_time_range", locals())


def financial_snapshots(
    securities: Sequence[str], fields: Sequence[str] = (), *, timeout: float | None = None,
) -> list[models.FinancialSnapshot] | None:
    "FinancialSnapshots 批量查询证券最新可用的总股本、流通股本和每股净资产，保留各指标独立的数据日期。"
    return _call("financial_snapshots", locals())


fund_heavy_holding_stock_quotes = _paged("fund_heavy_holding_stock_quotes", models.FundHeavyHoldingStockQuote,
    'FundHeavyHoldingStockQuotes 查询精选策略“基金重仓”按基金持有家数排列的股票和行情，适合查看公募集中持仓。')

fund_quotes_by_code = _by_codes("fund_quotes_by_code", models.FundQuote,
    'FundQuotesByCode 按证券代码查询交易所挂牌基金表的当前行情，适合比较已知 ETF、LOF 或 T+0 基金。')


def fund_realtime_snapshots(
    category: str,
    securities: Sequence[str],
    additional_fields: Sequence[int] = (),
    *, timeout: float | None = None,
) -> models.FundRealtimeSnapshotsResult | None:
    "FundRealtimeSnapshots 批量查询同一行情市场的 ETF、LOF 或 T+0 基金快照，支持附加字段。"
    return _call("fund_realtime_snapshots", locals())


def fund_stock_holdings(
    fund_code: str, *, timeout: float | None = None,
) -> list[models.FundStockHolding] | None:
    "FundStockHoldings 查询一只公募基金最近一期披露的十大股票重仓，适合查看基金的核心行业和个股暴露。"
    return _call("fund_stock_holdings", locals())


futures_quotes_by_code = _by_codes("futures_quotes_by_code", models.FuturesQuote,
    'FuturesQuotesByCode 按合约代码查询香港和境外期货当前详细行情，覆盖桌面普通期货表的结算和盘口数据。')


def futures_related_securities(*, timeout: float | None = None) -> list[models.FuturesRelatedSecurity] | None:
    "FuturesRelatedSecurities 查询同花顺固定维护的期货关联证券池，适合发现期股联动入口。"
    return _call("futures_related_securities", locals())


futures_relations = _by_codes("futures_relations", models.FuturesRelation,
    'FuturesRelations 批量查找指定期货品种关联的现货或股票证券，适合从期货价格变化追踪相关股票。')
futures_stock_linkage_quotes = _paged("futures_stock_linkage_quotes", models.FuturesStockLinkageQuote,
    'FuturesStockLinkageQuotes 查询同花顺“期股联动”目录当前期货行情及 A 股关联主题，适合从商品盘面发现境内概念。')

futures_stock_linkage_quotes_by_code = _by_codes("futures_stock_linkage_quotes_by_code", models.FuturesStockLinkageQuote,
    'FuturesStockLinkageQuotesByCode 按合约代码查询期股联动表的当前期货行情与 A 股关联主题。')

global_exchange_rate_quotes_by_code = _by_codes("global_exchange_rate_quotes_by_code", models.GlobalMarketQuote,
    'GlobalExchangeRateQuotesByCode 按货币对代码查询全球指数页“汇率”精简表的当前报价。')

global_index_exchange_rate_quotes = _paged("global_index_exchange_rate_quotes", models.GlobalMarketQuote,
    'GlobalIndexExchangeRateQuotes 查询同花顺“全球指数·汇率”分区的当前外汇行情，适合在全球市场概览中同时比较主要货币。')

global_index_quotes_by_code = _by_codes("global_index_quotes_by_code", models.GlobalIndexQuote,
    'GlobalIndexQuotesByCode 按指数身份查询全球指数同款表头的当前点位与日内涨跌，适合横向比较境外基准和股指期货。')


def global_indices(
    region: str,
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_id: str = "",
    sort_order: str = "",
    *, timeout: float | None = None,
) -> models.GlobalIndicesResult | None:
    "GlobalIndices 列出同花顺全球指数指定分区的代码和名称，适合从地区和指数名发现后续行情查询所需的标准身份。"
    return _call("global_indices", locals())


global_stock_index_futures_quotes = _paged("global_stock_index_futures_quotes", models.GlobalIndexQuote,
    'GlobalStockIndexFuturesQuotes 查询同花顺“全球指数·股指期货”分区的当前合约行情，适合从全球指数视图浏览服务端收录的期货合约。')

greater_china_index_quotes = _paged("greater_china_index_quotes", models.GlobalIndexQuote,
    'GreaterChinaIndexQuotes 查询同花顺全球指数“大中华”分区的当前指数行情，适合在全球比较中观察该地区基准。')
hong_kong_commodity_futures_quotes = _paged("hong_kong_commodity_futures_quotes", models.FuturesQuote,
    'HongKongCommodityFuturesQuotes 查询香港期货中的商品合约当前涨跌榜，适合扫描同花顺港交所商品期货目录。')

hong_kong_currency_futures_quotes = _paged("hong_kong_currency_futures_quotes", models.FuturesQuote,
    'HongKongCurrencyFuturesQuotes 查询香港期货中的货币合约当前涨跌榜，适合比较汇率期货及其持仓与成交。')

hong_kong_gem_quotes = _paged("hong_kong_gem_quotes", models.HongKongStockQuote,
    'HongKongGEMQuotes 查询香港联交所 GEM 创业板的当前股票涨跌榜，适合浏览港股成长企业市场。')
hong_kong_index_futures_quotes = _paged("hong_kong_index_futures_quotes", models.FuturesQuote,
    'HongKongIndexFuturesQuotes 查询香港股指期货的当前合约涨跌榜，适合看同花顺香港指数期货目录中的合约表现。')

hong_kong_interest_rate_futures_quotes = _paged("hong_kong_interest_rate_futures_quotes", models.FuturesQuote,
    'HongKongInterestRateFuturesQuotes 查询香港利率期货目录的当前合约涨跌榜。')

hong_kong_main_board_quotes = _paged("hong_kong_main_board_quotes", models.HongKongStockQuote,
    'HongKongMainBoardQuotes 查询香港联交所主板股票的当前涨跌榜。')
hong_kong_stock_futures_quotes = _paged("hong_kong_stock_futures_quotes", models.FuturesQuote,
    'HongKongStockFuturesQuotes 查询香港股票期货当前涨跌榜，适合从合约角度看香港个股的衍生品行情。')

hong_kong_stock_quotes = _paged("hong_kong_stock_quotes", models.HongKongStockQuote,
    'HongKongStockQuotes 查询同花顺“全部港股”目录的当前股票涨跌榜，适合浏览香港个股行情。')
hong_kong_stock_quotes_by_code = _by_codes("hong_kong_stock_quotes_by_code", models.HongKongStockQuote,
    'HongKongStockQuotesByCode 按标准代码查询指定港股的当前行情，适合查看腾讯等港股的价格、成交和市值。')


def hong_kong_stocks(
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_id: str = "",
    sort_order: str = "",
    *, timeout: float | None = None,
) -> models.HKStocksResult | None:
    "HongKongStocks 列出“全部港股”目录中的股票代码和名称，适合按自选字段取香港市场前 N 只股票。"
    return _call("hong_kong_stocks", locals())


def hot_block_calendar_events(*, timeout: float | None = None) -> models.HotBlockCalendarResult | None:
    "HotBlockCalendarEvents 查询全市场热点板块事件日历，适合发现近期或未来事件，以及对应的题材和关联股票。"
    return _call("hot_block_calendar_events", locals())


def hot_event_news(
    block: models.HotBlockCalendarBlock | Mapping[str, Any],
    time_range: str = "",
    *, timeout: float | None = None,
) -> models.HotEventNewsResult | None:
    "HotEventNews 查询热点事件板块的近期或归档资讯，适合追踪人工智能等事件主题的消息。"
    return _call("hot_event_news", locals())


ice_london_futures_quotes = _paged("ice_london_futures_quotes", models.FuturesQuote,
    'ICELondonFuturesQuotes 查询同花顺“伦敦 ICE”目录的当前期货行情，适合查找伦敦洲际交易所分区的合约。')
ice_new_york_futures_quotes = _paged("ice_new_york_futures_quotes", models.FuturesQuote,
    'ICENewYorkFuturesQuotes 查询同花顺“纽约 ICE”目录的当前期货行情，适合查找纽约洲际交易所分区的合约。')
important_index_quotes = _paged("important_index_quotes", models.GlobalIndexQuote,
    'ImportantIndexQuotes 查询同花顺桌面“重要指数”表的分页行情，覆盖境内和海外指数。')


def index_call_auction_quotes(
    index: models.Index | Mapping[str, Any], phase: str, *, timeout: float | None = None,
) -> list[models.IndexCallAuctionQuote] | None:
    "IndexCallAuctionQuotes 查询指定指数开盘或收盘集合竞价文件，适合画竞价阶段的指数走势。"
    return _call("index_call_auction_quotes", locals())


index_quotes_by_code = _by_codes("index_quotes_by_code", models.IndexTableQuote,
    'IndexQuotesByCode 按证券代码查询境内指数当前行情，适合比较上证指数、沪深 300、深证成指、创业板指和科创 50。')
indicator_stock_quotes = _paged("indicator_stock_quotes", models.IndicatorStockQuote,
    'IndicatorStockQuotes 查询同花顺“指标股”主表预设指数的当前行情和对应样本股板块身份。')


def industry(ths_code: str, *, timeout: float | None = None) -> models.IndustryMapping | None:
    "Industry 查询单只证券所属的同花顺行业身份，适合从持仓个股找到行业指数或同行。"
    return _call("industry", locals())


industry_block_quotes = _paged("industry_block_quotes", models.IndustryBlockQuote,
    'IndustryBlockQuotes 查询同花顺“行业板块”目录的当前涨跌榜，适合比较行业强弱、资金流向和上涨下跌家数。')
industry_block_quotes_by_code = _by_codes("industry_block_quotes_by_code", models.IndustryBlockQuote,
    'IndustryBlockQuotesByCode 按行业指数 THSCode 查询行业当前涨跌、资金、涨跌家数、估值与定期报告列。')


def industry_children(
    industry: models.Industry | Mapping[str, Any], *, timeout: float | None = None,
) -> list[models.IndustryChild] | None:
    "IndustryChildren 查询一个行业证券的下级行业代码，适合沿同花顺行业分层向下展开。"
    return _call("industry_children", locals())


industry_mappings = _by_codes("industry_mappings", models.IndustryMapping,
    'IndustryMappings 批量查询证券所属同花顺行业，适合按行业为自选、持仓或筛选结果分组。')
ine_futures_quotes = _paged("ine_futures_quotes", models.DomesticFuturesQuote,
    'INEFuturesQuotes 查询上海国际能源交易中心“上能源”目录的当前合约行情，适合浏览境内原油等能源期货。')


def intraday_bars(
    ths_code: str, date: str, *, timeout: float | None = None,
) -> list[models.IntradayBar] | None:
    "IntradayBars 查询单只证券某个交易日的分时线，适合看当日或指定交易日内走势。"
    return _call("intraday_bars", locals())


def k_lines(
    ths_code: str,
    start: int,
    end: int,
    adjust: int = 0,
    period: int = 16384,
    *, timeout: float | None = None,
) -> list[models.KLine] | None:
    "KLines 查询单只证券的历史 K 线，返回每根线的时间、开高低收、成交量和成交额。"
    return _call("k_lines", locals())


limit_down_break_stock_quotes = _paged("limit_down_break_stock_quotes", models.BrokenPriceLimitStockQuote,
    'LimitDownBreakStockQuotes 查询精选策略“翘板池”当日打开过跌停板的股票，适合观察跌停打开后的个股表现。')

limit_down_stock_quotes = _paged("limit_down_stock_quotes", models.LimitDownStockQuote,
    'LimitDownStockQuotes 查询精选策略“今日跌停股票”当前榜单，适合观察跌停数量、封单强度和连续跌停。')


def limit_up_analysis(
    ths_code: str, date: str | date | datetime, *, timeout: float | None = None,
) -> models.LimitUpAnalysisResult | None:
    "LimitUpAnalysis 查询一只股票某个交易日的涨停原因及披露说明，适合给涨停榜个股补充题材和公告背景。"
    return _call("limit_up_analysis", locals())


limit_up_break_stock_quotes = _paged("limit_up_break_stock_quotes", models.BrokenPriceLimitStockQuote,
    'LimitUpBreakStockQuotes 查询精选策略“炸板池”当日打开过涨停板的股票，适合研究盘中封板失败及板块分化。')

limit_up_stock_quotes = _paged("limit_up_stock_quotes", models.LimitUpStockQuote,
    'LimitUpStockQuotes 查询精选策略“今日涨停股票”当前榜单，适合观察封板、首板、连板和封单强度。')


def link_relations(link_key: str, *, timeout: float | None = None) -> list[models.LinkRelation] | None:
    "LinkRelations 读取同花顺静态证券关联系列，按指定 stocklink.ini 区段返回源证券到目标证券的代码映射。"
    return _call("link_relations", locals())


listed_ipo_quotes = _paged("listed_ipo_quotes", models.ListedIPOQuote,
    'ListedIPOQuotes 查询同花顺“已上市新股”主表中的近三个月新股及当前行情。')
listed_ipo_quotes_by_code = _by_codes("listed_ipo_quotes_by_code", models.ListedIPOQuote,
    'ListedIPOQuotesByCode 按已上市新股代码查询当前报价、上市阶段表现和问财专用列。')

local_government_bond_quotes = _paged("local_government_bond_quotes", models.BondQuote,
    'LocalGovernmentBondQuotes 查询同花顺“地方债”目录的当前行情，适合比较地方政府债券的涨跌和成交。')
lof_quotes = _paged("lof_quotes", models.FundQuote,
    'LOFQuotes 查询同花顺“LOF 基金”目录的当前挂牌行情，适合浏览上市型开放式基金的交易表现。')
london_gdr_quotes = _paged("london_gdr_quotes", models.OverseasStockQuote,
    'LondonGDRQuotes 查询同花顺“伦交所 GDR”目录的当前全球存托凭证行情，适合观察境内公司在伦敦的对应证券。')
main_futures_contract_quotes = _paged("main_futures_contract_quotes", models.DomesticFuturesQuote,
    'MainFuturesContractQuotes 查询同花顺“期货主力合约”目录的境内当前合约行情，适合快速看各品种的主要合约。')


def market_call_auction_overview(
    index: str, date: str | date | datetime, *, timeout: float | None = None,
) -> models.MarketCallAuctionOverviewResult | None:
    "MarketCallAuctionOverview 查询精选策略“集合竞价”图的 A 股指数开盘竞价走势和股票涨跌家数。"
    return _call("market_call_auction_overview", locals())


market_call_auction_rating_quotes = _paged("market_call_auction_rating_quotes", models.MarketCallAuctionRatingQuote,
    'MarketCallAuctionRatingQuotes 查询精选策略“竞价评级”的沪深股票表。')


def market_call_auction_unusual_events(
    market: str, trade_date: str, *, timeout: float | None = None,
) -> list[models.ShortTermEvent] | None:
    "MarketCallAuctionUnusualEvents 查询集合竞价阶段的异动事件。"
    return _call("market_call_auction_unusual_events", locals())


market_call_auction_unusual_quotes = _paged("market_call_auction_unusual_quotes", models.MarketCallAuctionUnusualQuote,
    'MarketCallAuctionUnusualQuotes 查询精选策略“竞价异动”的沪深股票表。')


def market_change_events(*, timeout: float | None = None) -> list[models.MarketChangeEvent] | None:
    "MarketChangeEvents 查询首页市场异动资讯。"
    return _call("market_change_events", locals())


market_direction_quotes = _paged("market_direction_quotes", models.BlockIndexQuote,
    'MarketDirectionQuotes 查询同花顺“大盘风向”里的 A 股风格和交易特征板块行情。')


def market_intraday_bars(
    ths_code: str, date: str, *, timeout: float | None = None,
) -> list[models.MarketIntradayBar] | None:
    "MarketIntradayBars 查询单只证券指定交易日的分时走势，每行携带完整证券代码。"
    return _call("market_intraday_bars", locals())


def market_metadata(
    market: str, version_flag: int = 0, *, timeout: float | None = None,
) -> models.MarketMetadata | None:
    "MarketMetadata 查询市场初始化配置并解析 market.ini 分区。"
    return _call("market_metadata", locals())


def market_price_limit_analysis(
    date: str | date | datetime, *, timeout: float | None = None,
) -> models.MarketPriceLimitAnalysisResult | None:
    "MarketPriceLimitAnalysis 查询精选策略“涨停跌停分析”的全市场分时家数及证券列表。"
    return _call("market_price_limit_analysis", locals())


def market_realtime_quotes(
    securities: Sequence[str], fields: Sequence[int] = (), *, timeout: float | None = None,
) -> list[models.MarketRealtimeQuote] | None:
    "MarketRealtimeQuotes 一次查询同一报价市场的证券表格行情。"
    return _call("market_realtime_quotes", locals())


def market_securities(
    market: str,
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_id: str = "",
    sort_order: str = "",
    func_period: str = "",
    *, timeout: float | None = None,
) -> models.SecuritiesResult | None:
    "MarketSecurities 查询指定市场的证券列表，支持分页和排序。"
    return _call("market_securities", locals())


def market_security_names(
    market: str,
    realtime_version_ini: str = "",
    history_version_ini: str = "",
    base_version_ini: str = "",
    *, timeout: float | None = None,
) -> models.MarketSecurityNamesResult | None:
    "MarketSecurityNames 查询市场证券名称文件的实时、历史和基础三段数据。"
    return _call("market_security_names", locals())


def market_short_term_events(
    market: str,
    mode: str,
    securities: Sequence[str] = (),
    max_count: int = 0,
    before_timestamp_micros: int = 0,
    *, timeout: float | None = None,
) -> list[models.ShortTermEvent] | None:
    "MarketShortTermEvents 查询市场短线异动事件。"
    return _call("market_short_term_events", locals())


nasdaq_constituent_quotes = _paged("nasdaq_constituent_quotes", models.OverseasStockQuote,
    'NasdaqConstituentQuotes 查询同花顺美股栏目“纳指成分股”的个股行情。')
neeq_bond_quotes = _paged("neeq_bond_quotes", models.BondQuote,
    'NEEQBondQuotes 查询同花顺“股转债券”的分页行情。')


def news(
    category: int,
    ths_code: str = "",
    market: str = "",
    mode: str = "",
    direction: str = "",
    cursor: str = "",
    since: str | date | datetime | None = None,
    summary_mode: int = 0,
    advertorial: bool = False,
    *, timeout: float | None = None,
) -> models.NewsResult | None:
    "News 查询按业务频道组织的资讯时间线。"
    return _call("news", locals())


def news_events(
    ths_code: str,
    timeline: str,
    start: str | date | datetime,
    end: str | date | datetime,
    *, timeout: float | None = None,
) -> models.SecurityNewsItemsResult | None:
    "NewsEvents 查询单只证券在指定时间范围内的标准化资讯事件。"
    return _call("news_events", locals())


def news_flashes(
    traversal: str = "",
    tag: str = "",
    tag_id: int = 0,
    page: int = 0,
    page_size: int = 0,
    page_time: str = "",
    sequence: str = "",
    created_at: str = "",
    environment: str = "",
    *, timeout: float | None = None,
) -> models.NewsFlashesResult | None:
    "NewsFlashes 分页查询 7×24 快讯。traversal 为空时使用 [NewsFlashTraversalPage]。"
    return _call("news_flashes", locals())


def news_markers(
    ths_code: str, timeline: str, *, timeout: float | None = None,
) -> models.SecurityNewsItemsResult | None:
    "NewsMarkers 查询单只证券的轻量资讯标记。"
    return _call("news_markers", locals())


nymex_futures_quotes = _paged("nymex_futures_quotes", models.FuturesQuote,
    'NYMEXFuturesQuotes 查询同花顺“纽约 NYMEX”的分页行情。')


def opening_call_auction_quotes(
    ths_code: str, date: str | date | datetime, *, timeout: float | None = None,
) -> list[models.CallAuctionQuote] | None:
    "OpeningCallAuctionQuotes 查询单只证券指定交易日 09:15 至 09:25 的开盘集合竞价序列。"
    return _call("opening_call_auction_quotes", locals())


def option_greeks(
    securities: Sequence[str], metrics: Sequence[int], *, timeout: float | None = None,
) -> list[models.OptionGreeksRow] | None:
    "OptionGreeks 批量查询期权希腊值和敏感性指标。"
    return _call("option_greeks", locals())


def option_quotes(
    underlying: str,
    offset: int = 0,
    limit: int = 0,
    *, timeout: float | None = None,
) -> list[models.OptionQuote] | None:
    "OptionQuotes 查询同花顺“期权”主表的分页行情。"
    return _call("option_quotes", locals())


option_quotes_by_code = _by_codes("option_quotes_by_code", models.OptionQuote,
    'OptionQuotesByCode 按同花顺期权合约表头查询指定证券的行情。')


def order_books(
    securities: Sequence[str], depth: Literal["5", "10", "all"] = "5", *, timeout: float | None = None,
) -> list[models.QuoteOrderBook] | None:
    "OrderBooks 批量查询证券盘口，返回买卖各档价量。"
    return _call("order_books", locals())


overseas_continuous_futures_quotes = _paged("overseas_continuous_futures_quotes", models.FuturesQuote,
    'OverseasContinuousFuturesQuotes 查询同花顺“外盘期货连续”的分页行情。')

overseas_stock_quotes_by_code = _by_codes("overseas_stock_quotes_by_code", models.OverseasStockQuote,
    'OverseasStockQuotesByCode 按同花顺美股和英股表头查询指定证券的行情。')


def popularity_rank(
    ths_code: str,
    benchmark: models.Index | Mapping[str, Any] | None = None,
    *, timeout: float | None = None,
) -> models.PopularityRankResult | None:
    "PopularityRank 查询单只股票当前人气排名、榜单证券数及名次变化。"
    return _call("popularity_rank", locals())


def price_limit_events(
    ths_code: str,
    start_year: int = 0,
    end_year: int = 0,
    *, timeout: float | None = None,
) -> models.PriceLimitEventsResult | None:
    "PriceLimitEvents 查询单只证券历年涨跌停、炸板和撬板事件。"
    return _call("price_limit_events", locals())


def price_volume_levels(
    ths_code: str, *, timeout: float | None = None,
) -> list[models.PriceVolumeLevel] | None:
    "PriceVolumeLevels 列出单只证券的分价成交统计档位。"
    return _call("price_volume_levels", locals())


def query_wencai(
    query: str,
    markets: Sequence[str] = (),
    limit: int = 0,
    *, timeout: float | None = None,
) -> models.WencaiQueryResult | None:
    "QueryWencai 执行问财自然语言查询，返回字段定义、匹配证券和实时明细。"
    return _call("query_wencai", locals())


def query_wencai_base(query: str, *, timeout: float | None = None) -> models.WencaiSecuritiesResult | None:
    "QueryWencaiBase 通过问财基础 HTTP 接口查询符合自然语言条件的证券。"
    return call_quote("query_wencai_base", {"query": query}, timeout=timeout, public=True)


def query_wencai_nlp(query: str, *, timeout: float | None = None) -> models.WencaiNLPResult | None:
    "QueryWencaiNLP 通过一次问财 HTTP 请求查询股票表格，返回列定义和数据行。"
    return call_quote("query_wencai_nlp", {"query": query}, timeout=timeout, public=True)


def query_wencai_realtime_fields(
    securities: Sequence[str],
    fields: Sequence[models.WencaiField | Mapping[str, Any]],
    *, timeout: float | None = None,
) -> models.WencaiRealtimeFieldsResult | None:
    "QueryWencaiRealtimeFields 批量查询证券的问财动态字段值。"
    return _call("query_wencai_realtime_fields", locals())


def query_wencai_securities(
    query: str,
    markets: Sequence[str] = (),
    limit: int = 0,
    *, timeout: float | None = None,
) -> models.WencaiSecuritiesResult | None:
    "QueryWencaiSecurities 查询满足问财自然语言条件的证券集合。"
    return _call("query_wencai_securities", locals())


quote_snapshots = _by_codes("quote_snapshots", models.QuoteSnapshot,
    'QuoteSnapshots 批量查询基础实时报价，包括最新价、开高低及昨收等字段。')


def rank_constituent_contributions(
    code: str,
    market: str,
    target: str,
    sort_id: int,
    sort_order: str,
    sort_begin: int,
    sort_count: int,
    valid_begin: int,
    valid_end: int,
    *, timeout: float | None = None,
) -> list[models.PerformanceContributionItem] | None:
    "RankConstituentContributions 查询指数或板块在指定区间内的成分贡献度。"
    return _call("rank_constituent_contributions", locals())


def rank_securities_by_popularity(
    type: int = 0,
    benchmark: models.Index | Mapping[str, Any] | None = None,
    *, timeout: float | None = None,
) -> models.PopularityRankTopResult | None:
    "RankSecuritiesByPopularity 查询市场人气榜单。"
    return _call("rank_securities_by_popularity", locals())


def rank_securities_by_realtime_statistic(
    markets: Sequence[str],
    securities: Sequence[str] = (),
    sort_by: int = 0,
    sort_dir: str = "",
    sort_begin: int = 0,
    sort_count: int = 0,
    exclude_securities: Sequence[str] = (),
    *, timeout: float | None = None,
) -> models.RealtimeStatsResult | None:
    "RankSecuritiesByRealtimeStatistic 对指定证券范围按实时统计指标做服务端排序。"
    return _call("rank_securities_by_realtime_statistic", locals())


def realtime_statistics(
    securities: Sequence[str], metrics: Sequence[int], *, timeout: float | None = None,
) -> models.RealtimeStatsResult | None:
    "RealtimeStatistics 批量查询证券的涨停状态、类型、首次及最终涨停时间等派生统计。"
    return _call("realtime_statistics", locals())


recent_ipo_stock_quotes = _paged("recent_ipo_stock_quotes", models.RecentIPOStockQuote,
    'RecentIPOStockQuotes 查询精选策略“次新股”的沪深名单和行情。')
recent_resumption_stock_quotes = _paged("recent_resumption_stock_quotes", models.RecentResumptionStockQuote,
    'RecentResumptionStockQuotes 查询精选策略“近日复牌”的沪深名单和行情。')

region_block_quotes = _paged("region_block_quotes", models.BlockIndexQuote,
    'RegionBlockQuotes 查询同花顺“地域板块”的分页行情。')


def related_securities(
    ths_code: str,
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_id: str = "",
    sort_order: str = "",
    func_period: str = "",
    *, timeout: float | None = None,
) -> models.SecuritiesResult | None:
    "RelatedSecurities 查询指定证券关联的证券集合，返回代码和名称。"
    return _call("related_securities", locals())


def related_security_performances(
    ths_code: str, *, timeout: float | None = None,
) -> list[models.RelatedSecurityPerformance] | None:
    "RelatedSecurityPerformances 查询与指定证券关联的证券及其实时涨跌幅。"
    return _call("related_security_performances", locals())


def remove_watchlist_group_securities(
    group_id: int, securities: Sequence[str], *, timeout: float | None = None,
) -> models.WatchlistGroups | None:
    "RemoveWatchlistGroupSecurities 从指定云端分组中移除证券。"
    return _call("remove_watchlist_group_securities", locals())


def remove_watchlist_securities(
    securities: Sequence[str], *, timeout: float | None = None,
) -> models.WatchlistUpdate | None:
    "RemoveWatchlistSecurities 从当前云端自选股中移除指定证券。"
    return _call("remove_watchlist_securities", locals())


def rename_watchlist_group(
    group_id: int, name: str, *, timeout: float | None = None,
) -> models.WatchlistGroups | None:
    "RenameWatchlistGroup 修改指定云端分组的名称。"
    return _call("rename_watchlist_group", locals())


def replace_watchlist_group_securities(
    group_id: int, securities: Sequence[str], *, timeout: float | None = None,
) -> models.WatchlistGroups | None:
    "ReplaceWatchlistGroupSecurities 使用给定证券列表整体替换指定云端分组成员。"
    return _call("replace_watchlist_group_securities", locals())


def replace_watchlist_securities(
    version: int, securities: Sequence[str], *, timeout: float | None = None,
) -> models.WatchlistUpdate | None:
    "ReplaceWatchlistSecurities 使用指定版本整体覆盖云端自选股列表。"
    return _call("replace_watchlist_securities", locals())


def research_reports(
    ths_code: str,
    direction: str = "",
    cursor: str = "",
    *, timeout: float | None = None,
) -> models.ResearchReportsResult | None:
    "ResearchReports 查询个股研报，返回机构、评级、目标价和摘要等信息。"
    return _call("research_reports", locals())


def resolve_block(name: str, *, timeout: float | None = None) -> models.Block | None:
    "ResolveBlock 按名称查找标准板块身份。"
    return _call("resolve_block", locals())


def resolve_securities(
    codes: Sequence[str], *, timeout: float | None = None,
) -> list[models.ResolvedSecurity] | None:
    "ResolveSecurities 按完整代码或短代码批量解析证券身份。"
    return _call("resolve_securities", locals())


def resolve_wencai_securities(
    query: str,
    limit: int = 0,
    stock_suffix: str = "",
    *, timeout: float | None = None,
) -> models.ResolvedWencaiSecuritiesResult | None:
    "ResolveWencaiSecurities 从问句或表达式中提取证券对象并解析市场身份。"
    return _call("resolve_wencai_securities", locals())


reverse_exchange_rate_quotes = _paged("reverse_exchange_rate_quotes", models.ExchangeRateQuote,
    'ReverseExchangeRateQuotes 查询同花顺“反向汇率”的分页行情。')
risk_warning_stock_quotes = _paged("risk_warning_stock_quotes", models.AShareQuote,
    'RiskWarningStockQuotes 查询同花顺“风险警示股”的分页行情。')


def search_meta_tickers(
    pattern: str,
    market: str = "",
    limit: int = 0,
    *, timeout: float | None = None,
) -> list[models.SecurityCandidate] | None:
    "SearchMetaTickers 按代码、拼音缩写或中文名称搜索证券候选，返回可用于行情查询的 THSCode。"
    return _call("search_meta_tickers", locals())


def securities_by_realtime_signal(
    markets: Sequence[str], signal: str, *, timeout: float | None = None,
) -> list[models.RealtimeSignalSecurity] | None:
    "SecuritiesByRealtimeSignal 列出多个市场中命中指定实时交易信号的证券。"
    return _call("securities_by_realtime_signal", locals())


sgx_futures_quotes = _paged("sgx_futures_quotes", models.FuturesQuote,
    'SGXFuturesQuotes 查询同花顺“新加坡 SGX”的分页行情。')
shanghai_a_share_quotes = _paged("shanghai_a_share_quotes", models.AShareQuote,
    'ShanghaiAShareQuotes 查询同花顺“沪市 A 股”的分页行情。')
shanghai_b_share_quotes = _paged("shanghai_b_share_quotes", models.BShareQuote,
    'ShanghaiBShareQuotes 查询同花顺“沪市 B 股”的分页行情。')
shanghai_bond_quotes = _paged("shanghai_bond_quotes", models.BondQuote,
    'ShanghaiBondQuotes 查询同花顺“上证债券”的分页行情。')
shanghai_series_index_quotes = _paged("shanghai_series_index_quotes", models.IndexTableQuote,
    'ShanghaiSeriesIndexQuotes 查询同花顺“上证系列指数”的分页行情。')
shanghai_shenzhen_a_share_quotes = _paged("shanghai_shenzhen_a_share_quotes", models.AShareQuote,
    'ShanghaiShenzhenAShareQuotes 查询同花顺“沪深 A 股”的分页行情。')

shenzhen_a_share_quotes = _paged("shenzhen_a_share_quotes", models.AShareQuote,
    'ShenzhenAShareQuotes 查询同花顺“深市 A 股”的分页行情。')
shenzhen_b_share_quotes = _paged("shenzhen_b_share_quotes", models.BShareQuote,
    'ShenzhenBShareQuotes 查询同花顺“深市 B 股”的分页行情。')
shenzhen_bond_quotes = _paged("shenzhen_bond_quotes", models.BondQuote,
    'ShenzhenBondQuotes 查询同花顺“深证债券”的分页行情。')
shenzhen_series_index_quotes = _paged("shenzhen_series_index_quotes", models.IndexTableQuote,
    'ShenzhenSeriesIndexQuotes 查询同花顺“深证系列指数”的分页行情。')
shfe_futures_quotes = _paged("shfe_futures_quotes", models.DomesticFuturesQuote,
    'SHFEFuturesQuotes 查询同花顺“上期所”的分页行情。')
shfe_night_futures_quotes = _paged("shfe_night_futures_quotes", models.DomesticFuturesQuote,
    'SHFENightFuturesQuotes 查询同花顺“上期夜盘”的分页行情。')


def short_term_highlights(
    ths_code: str, *, timeout: float | None = None,
) -> models.ShortTermHighlightsResult | None:
    "ShortTermHighlights 查询个股短期亮点、主营、概念和热度摘要。"
    return _call("short_term_highlights", locals())


small_public_offering_bond_quotes = _paged("small_public_offering_bond_quotes", models.BondQuote,
    'SmallPublicOfferingBondQuotes 查询同花顺“小公募”的分页行情。')


def sort_securities(
    securities: Sequence[str],
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_id: str = "",
    sort_order: str = "",
    func_period: str = "",
    *, timeout: float | None = None,
) -> models.SecuritiesResult | None:
    "SortSecurities 按服务端行情字段排序传入的证券集合。"
    return _call("sort_securities", locals())


def sort_securities_by_industry(
    securities: Sequence[str],
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_order: str = "",
    *, timeout: float | None = None,
) -> models.SecuritiesResult | None:
    "SortSecuritiesByIndustry 按行业字段排序传入的证券集合。"
    return _call("sort_securities_by_industry", locals())


sp_constituent_quotes = _paged("sp_constituent_quotes", models.OverseasStockQuote,
    'SPConstituentQuotes 查询同花顺“标普成分股”的分页行情。')
star_market_quotes = _paged("star_market_quotes", models.AShareQuote,
    'STARMarketQuotes 查询同花顺“科创板”的分页行情。')
stock_index_futures_quotes = _paged("stock_index_futures_quotes", models.CFFEXFuturesQuote,
    'StockIndexFuturesQuotes 查询同花顺“股指期货”的分页行情。')


def stock_pattern_quotes(
    pattern_id: int,
    offset: int = 0,
    limit: int = 0,
    *, timeout: float | None = None,
) -> list[models.StockPatternQuote] | None:
    "StockPatternQuotes 查询精选策略“形态选股”指定形态的匹配股票及桌面行情。"
    return _call("stock_pattern_quotes", locals())


def stock_patterns(*, timeout: float | None = None) -> list[models.StockPattern] | None:
    "StockPatterns 查询精选策略“形态选股”的形态目录，按使用人数降序排列。"
    return _call("stock_patterns", locals())


def stock_realtime_snapshots(
    securities: Sequence[str], additional_fields: Sequence[int] = (), *, timeout: float | None = None,
) -> models.StockRealtimeSnapshotsResult | None:
    "StockRealtimeSnapshots 查询同一行情市场的一组沪深 A 股实时字段。"
    return _call("stock_realtime_snapshots", locals())


def strategy_risk_warning_quotes(
    reason: str,
    offset: int = 0,
    limit: int = 0,
    *, timeout: float | None = None,
) -> models.StrategyRiskWarningResult | None:
    "StrategyRiskWarningQuotes 查询精选策略“风险警示”的分类计数与分页股票行情。"
    return _call("strategy_risk_warning_quotes", locals())


def super_order_book_snapshots(
    ths_code: str,
    start: str | date | datetime,
    end: str | date | datetime,
    *, timeout: float | None = None,
) -> list[models.SuperOrderBookSnapshot] | None:
    "SuperOrderBookSnapshots 查询一只 A 股指定时段的超级盘口明细，适合回看历史买卖档位。"
    return _call("super_order_book_snapshots", locals())


t0_fund_quotes = _paged("t0_fund_quotes", models.FundQuote,
    'T0FundQuotes 查询同花顺“T+0 基金”的分页行情。')


def ticks(ths_code: str, count: int, *, timeout: float | None = None) -> list[models.Tick] | None:
    "Ticks 查询单只证券最近的普通逐笔成交。"
    return _call("ticks", locals())


def ticks_by_time_range(
    ths_code: str,
    start: str | date | datetime,
    end: str | date | datetime,
    *, timeout: float | None = None,
) -> list[models.Tick] | None:
    "TicksByTimeRange 查询单只证券在指定时间段内的普通逐笔成交。"
    return _call("ticks_by_time_range", locals())


def time_and_sales_ticks(
    ths_code: str, count: int, *, timeout: float | None = None,
) -> list[models.Tick] | None:
    "TimeAndSalesTicks 查询最近 TAS 成交明细。"
    return _call("time_and_sales_ticks", locals())


def trading_timeline(ths_code: str, *, timeout: float | None = None) -> models.TradingTimeline | None:
    "TradingTimeline 查询单只证券当天的交易时间轴信息。"
    return _call("trading_timeline", locals())


treasury_bond_quotes = _paged("treasury_bond_quotes", models.BondQuote,
    'TreasuryBondQuotes 查询同花顺“国债”的分页行情。')
uk_stock_quotes = _paged("uk_stock_quotes", models.OverseasStockQuote,
    'UKStockQuotes 查询同花顺“全部英股”的分页行情。')


def uk_stocks(
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_id: str = "",
    sort_order: str = "",
    *, timeout: float | None = None,
) -> models.UKStocksResult | None:
    "UKStocks 按指定字段分页查询同花顺“全部英股”的证券身份。"
    return _call("uk_stocks", locals())


upcoming_ipo_quotes = _paged("upcoming_ipo_quotes", models.UpcomingIPOQuote,
    'UpcomingIPOQuotes 查询同花顺“未上市新股”主表的分页行情。')
upcoming_ipo_quotes_by_code = _by_codes("upcoming_ipo_quotes_by_code", models.UpcomingIPOQuote,
    'UpcomingIPOQuotesByCode 按同花顺未上市新股表头查询指定证券的行情。')

us_china_concept_stock_quotes = _paged("us_china_concept_stock_quotes", models.OverseasStockQuote,
    'USChinaConceptStockQuotes 查询同花顺“中概股”的分页行情。')


def us_industry_categories(*, timeout: float | None = None) -> list[models.USIndustryCategory] | None:
    "USIndustryCategories 返回同花顺客户端美股行业栏中的叶子分类身份。"
    return call_quote("us_industry_categories", None, timeout=timeout, public=True)


def us_industry_stock_quotes(
    industry: models.USIndustryCategory | Mapping[str, Any],
    offset: int = 0,
    limit: int = 0,
    *, timeout: float | None = None,
) -> list[models.OverseasStockQuote] | None:
    "USIndustryStockQuotes 查询同花顺“美股行业”所选行业的个股行情，按涨幅降序。"
    return _call("us_industry_stock_quotes", locals())


def us_industry_stocks(
    industry: models.USIndustryCategory | Mapping[str, Any],
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_id: str = "",
    sort_order: str = "",
    *, timeout: float | None = None,
) -> models.USIndustryStocksResult | None:
    "USIndustryStocks 查询一个美股行业板块的证券成分。"
    return _call("us_industry_stocks", locals())


us_stock_quotes = _paged("us_stock_quotes", models.OverseasStockQuote,
    'USStockQuotes 查询同花顺“全部美股”板块按当日涨幅排序的分页个股行情。')


def us_stocks(
    sort_begin: int = 0,
    sort_count: int = 0,
    sort_id: str = "",
    sort_order: str = "",
    *, timeout: float | None = None,
) -> models.USStocksResult | None:
    "USStocks 查询同花顺“全部美股”板块的证券身份，可按总市值或涨幅分页排序。"
    return _call("us_stocks", locals())


def watchlist(*, timeout: float | None = None) -> models.WatchlistSnapshot | None:
    "Watchlist 查询当前账号的云端自选股及版本号。"
    return _call("watchlist", locals())


def watchlist_groups(*, timeout: float | None = None) -> models.WatchlistGroups | None:
    "WatchlistGroups 查询当前账号云端保存的自定义分组快照。"
    return _call("watchlist_groups", locals())


well_known_uk_stock_quotes = _paged("well_known_uk_stock_quotes", models.OverseasStockQuote,
    'WellKnownUKStockQuotes 查询同花顺“知名英股”的分页行情。')
well_known_us_stock_quotes = _paged("well_known_us_stock_quotes", models.OverseasStockQuote,
    'WellKnownUSStockQuotes 查询同花顺“知名美股”的分页行情。')


def wencai_expression_fields(query: str, *, timeout: float | None = None) -> list[models.WencaiField] | None:
    "WencaiExpressionFields 查询问财表达式涉及的字段定义。"
    return _call("wencai_expression_fields", locals())


def wencai_hot_blocks(kind: str, *, timeout: float | None = None) -> models.WencaiHotBlocksResult | None:
    "WencaiHotBlocks 列出问财推荐的热门概念或行业板块。"
    return _call("wencai_hot_blocks", locals())


def yesterday_limit_up_performance(
    date: str | date | datetime, *, timeout: float | None = None,
) -> list[models.YesterdayLimitUpPerformancePoint] | None:
    "YesterdayLimitUpPerformance 查询精选策略“昨日涨停今表现”的分时曲线。"
    return _call("yesterday_limit_up_performance", locals())


zce_futures_quotes = _paged("zce_futures_quotes", models.DomesticFuturesQuote,
    'ZCEFuturesQuotes 查询同花顺“郑商所”的分页行情。')
zce_night_futures_quotes = _paged("zce_night_futures_quotes", models.DomesticFuturesQuote,
    'ZCENightFuturesQuotes 查询同花顺“郑商夜盘”的分页行情。')


# Python 的返回注解也是运行组件的解码类型，方法清单由公开函数得出。
_RESULT_TYPES = {
    name: query.__annotations__["return"]
    for name, query in globals().items()
    if not name.startswith("_") and isinstance(query, _FunctionType) and query.__module__ == __name__
}
__all__ = sorted(_RESULT_TYPES)
