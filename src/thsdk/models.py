"ABI 对应的 JSON 数据结构。可省略字段缺失时取 None，行情中的 JSON null 也解析为 None。"

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ._records import QuoteRecord


@dataclass(frozen=True, slots=True, kw_only=True)
class AHRelation(QuoteRecord):
    "表示 AH 关联证券查询返回的一只关联证券。"

    #: 关联证券的标准身份。
    ths_code: str
    #: 服务端返回的完整证券代码。
    full_code: str | None = None
    #: 服务端代码片段。
    source_text: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class AShareQuote(QuoteRecord):
    "全部 A 股、分市场 A 股及交易板块共用的行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 市场涨速百分比。
    rise_speed: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 主力净量，保留服务端口径。
    main_force_net_volume: float | None = None
    #: 主力净流入金额，使用市场计价货币。
    main_force_net_inflow: float | None = None
    #: 板块服务返回的所属行业名称。
    industry: str | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 问财融资融券分类标示。
    classification: str | None = None
    #: 委比百分比。
    order_ratio: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None
    #: 以滚动十二个月盈利计算的市盈率。
    price_earnings_ttm: float | None = None
    #: 流通市值，使用市场计价货币。
    float_market_capitalization: float | None = None
    #: 总市值，使用市场计价货币。
    market_capitalization: float | None = None
    #: 流通股本，保留协议的股数口径。
    float_shares: float | None = None
    #: 总股本，保留协议的股数口径。
    total_shares: float | None = None
    #: 买一价，单位与现价相同。
    bid_price: float | None = None
    #: 卖一价，单位与现价相同。
    ask_price: float | None = None
    #: 昨收价。
    previous_close: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 开盘涨幅百分比。
    opening_change_percent: float | None = None
    #: 5 日涨幅百分比。
    five_day_change_percent: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class AccountPermissions(QuoteRecord):
    "汇总当前登录会话的行情与增值功能权限。"

    #: 表示已取得可解析的本地权限快照。快照尚未加载时，各权限状态均为未知。
    loaded: bool
    #: 表示账号具备 A 股基础 Level-2 行情权限。
    a_stock_level2: bool
    #: 表示账号具备沪深扩展 Level-2 行情权限。
    a_stock_extended_level2: bool
    #: 表示账号具备港股 Level-2 行情权限。
    hong_kong_level2: bool
    #: 表示账号具备 AI 分时顶底权限。
    ai_intraday_top_bottom: bool
    #: 表示账号具备神奇电波权限。
    magic_wave: bool
    #: 表示账号具备主力资金（主力解码）权限。
    main_capital: bool
    #: 表示账号具备美股实时行情权限。
    us_stock_realtime: bool
    #: 表示账号具备 CME 实时行情权限。
    cme_realtime: bool
    #: 表示账号具备 CBOT 实时行情权限。
    cbot_realtime: bool
    #: 表示账号具备 COMEX 实时行情权限。
    comex_realtime: bool
    #: 表示账号具备 NYMEX 实时行情权限。
    nymex_realtime: bool


@dataclass(frozen=True, slots=True, kw_only=True)
class BShareQuote(QuoteRecord):
    "全部 B 股、沪市 B 股和深市 B 股共用的行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 市场涨速百分比。
    rise_speed: float | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 以滚动十二个月盈利计算的市盈率。
    price_earnings_ttm: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 总市值，使用市场计价货币。
    market_capitalization: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 表格买价，单位与现价相同。
    bid_price: float | None = None
    #: 表格卖价，单位与现价相同。
    ask_price: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class Block(QuoteRecord):
    "在线解析、成员关系与需要展示名称的排行方法之间传递的标准板块身份。"

    #: 板块查询、成分和排序接口使用的正十进制业务编号。
    id: int
    #: 可选的板块展示名称，板块以 ID 识别。
    name: str | None = None
    #: 板块名称的可选拼音检索值。
    pinyin: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class BlockDescription(QuoteRecord):
    "表示一只 URFI 板块证券对应的说明文案。"

    #: 该简介所属的完整证券代码，包含 URFI 市场前缀。
    ths_code: str
    #: 板块说明文案。
    description: str


@dataclass(frozen=True, slots=True, kw_only=True)
class BlockIndexQuote(QuoteRecord):
    "全部板块、概念板块、地域板块和大盘风向共用的行情。"

    #: 含市场前缀的证券或合约身份。
    ths_code: str
    #: 证券名称。
    name: str | None = None
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 5 分钟涨速百分比。
    five_minute_rise_speed: float | None = None
    #: 板块主力净量，采用大单净量字段口径。
    main_force_net_volume: float | None = None
    #: 主力净流入金额，使用市场计价货币。
    main_force_net_inflow: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 上涨成分家数。
    advancing_count: int | None = None
    #: 下跌成分家数。
    declining_count: int | None = None
    #: 5 日涨幅百分比。
    five_day_change_percent: float | None = None
    #: 10 日涨幅百分比。
    ten_day_change_percent: float | None = None
    #: 20 日涨幅百分比。
    twenty_day_change_percent: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None
    #: 板块总市值，使用市场计价货币。
    market_capitalization: float | None = None
    #: 板块流通市值，使用市场计价货币。
    float_market_capitalization: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class BlockMembership(QuoteRecord):
    "表示证券与一个行业、概念或主题板块的关系。"

    #: 可直接传给板块详情、成分和排行方法的标准板块身份。服务端返回的原始 ID 文本是十进制。
    block: Block
    #: 该板块对应的行情指数。服务端未返回指数代码时为空。
    index: Index | None = None
    #: 服务端 num 字段，通常表示板块成分数量。
    count: int | None = None
    #: 服务端返回的类别码。当前暂定 0=指数类、1=行业类、2=地域类、3=概念题材类。
    kind: str | None = None
    #: 该记录的服务端逗号分隔文本。
    source_text: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class BondQuote(QuoteRecord):
    "债券各子页共用的 18 列行情，包括利率、利息和买卖盘。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 债券利率百分比。
    interest_rate: float | None = None
    #: 债券利息，保留服务端金额口径。
    interest: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None
    #: 买一量，单位沿用市场协议。
    bid_volume: float | None = None
    #: 卖一量，单位沿用市场协议。
    ask_volume: float | None = None
    #: 买一价，单位与现价相同。
    bid_price: float | None = None
    #: 卖一价，单位与现价相同。
    ask_price: float | None = None
    #: 昨收价。
    previous_close: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class BookLevel(QuoteRecord):
    "表示盘口中的一档价格和挂单量。"

    #: 档位价格。
    price: float | None
    #: 档位挂单量。
    volume: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class BrokenPriceLimitStockQuote(QuoteRecord):
    "炸板池与翘板池的共用表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 现价，单位为人民币元。
    price: float | None = None
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 涨速百分比。
    rise_speed: float | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 所属行业。上游缺列时为 None。
    industry: str | None = None
    #: 市净率倍数。
    price_book_ratio: float | None = None
    #: 流通市值，单位为人民币元。
    float_market_capitalization: float | None = None
    #: 总市值，单位为人民币元。
    market_capitalization: float | None = None
    #: 主力净流入金额，单位为人民币元。
    main_force_net_inflow: float | None = None
    #: 主力净量，保留桌面百分比口径。
    main_force_net_volume: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 近一年涨停次数。
    one_year_limit_up_count: int | None = None
    #: 上一交易日涨幅，1 表示上涨 1%。
    previous_change_percent: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CFFEXFuturesQuote(QuoteRecord):
    "中金所及股指期货表的 26 列行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 相对昨结的涨幅百分比。
    settlement_change_percent: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 标的指数现价减合约现价的基差，单位为指数点，仅有对应现货指数的合约提供此值。
    basis: float | None = None
    #: 买一价，单位与现价相同。
    bid_price: float | None = None
    #: 卖一价，单位与现价相同。
    ask_price: float | None = None
    #: 买一量，单位沿用市场协议。
    bid_volume: float | None = None
    #: 卖一量，单位沿用市场协议。
    ask_volume: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 持仓量，单位沿用合约协议。
    open_interest: float | None = None
    #: 现增仓，单位与持仓量相同。
    open_interest_change: float | None = None
    #: 日增仓，单位与持仓量相同。
    daily_open_interest_change: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None
    #: 上一交易日结算价。
    previous_settlement: float | None = None
    #: 当前交易日结算价。
    settlement: float | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 昨收价。
    previous_close: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 外盘成交量，单位与总量相同。
    outer_volume: float | None = None
    #: 内盘成交量，单位与总量相同。
    inner_volume: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CalendarResult(QuoteRecord):
    "表示交易日历 HTTP 查询结果。"

    #: 实际请求 URL。
    source_url: str | None = None
    #: 上游状态码。0 表示成功。
    status_code: int
    #: 上游状态说明。
    status_message: str | None = None
    #: 按上游顺序返回的交易日，格式均为 YYYYMMDD。
    dates: list[str] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class CallAuctionBreadth(QuoteRecord):
    "表示集合竞价时点的股票涨跌家数。"

    #: 上涨家数。
    rising: int
    #: 下跌家数。
    falling: int
    #: 平盘家数。
    unchanged: int


@dataclass(frozen=True, slots=True, kw_only=True)
class CallAuctionQuote(QuoteRecord):
    "表示集合竞价阶段的一条报价快照。"

    #: 集合竞价时间的 Unix 秒级时间戳。
    time: int
    #: 当前竞价价格。
    price: float | None
    #: 当前匹配量。
    cur_volume: float | None
    #: 买二或买侧参考量，具体口径随服务端 datatype 返回。
    bid2_vol: float | None
    #: 卖二或卖侧参考量，具体口径随服务端 datatype 返回。
    ask2_vol: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class ChinaUSLinkageQuote(QuoteRecord):
    "中美联动表的一行行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 板块服务返回的 A 股关联主题文本。
    related_theme: str | None = None
    #: 开盘价。
    open: float | None = None
    #: 昨收价。
    previous_close: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CommodityIndex(QuoteRecord):
    "商品与股票联动资讯流程使用的标准商品指数身份。"

    #: 商品资讯服务使用的稳定指数标识，例如 S004161736。
    id: str
    #: 可选的商品指数展示名称，服务端以 ID 识别指数。
    name: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class CommodityStockLinkageNewsResult(QuoteRecord):
    "表示商品指数到股票的联动资讯结果。"

    #: 本次查询使用的标准商品指数身份。
    commodity_index: CommodityIndex
    #: 实际请求 URL。
    source_url: str | None = None
    #: 服务端状态码。
    status_code: str | None = None
    #: 服务端状态描述。
    status_message: str | None = None
    #: 解析后的资讯条目。
    items: list[WencaiInformationItem] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class Concept(QuoteRecord):
    "表示概念名称及可选的板块身份。"

    #: 已解析的板块身份。未解析时为 None。
    block: Block | None = None
    #: 概念名称，可在尚未解析 Block 时使用。
    name: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ConceptTag(QuoteRecord):
    "表示一个概念词云标签。"

    #: 概念身份。当前上游仅返回名称，Block 需要后续 ResolveBlock 补全。
    concept: Concept
    #: 概念标签分类。
    kind: str | None = None
    #: 本地派生的标签分值，越靠前越高。
    score: float | None = None
    #: 标签在服务端列表中的序号。
    order: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ConceptTagsResult(QuoteRecord):
    "表示个股概念词云标签查询结果。"

    #: 实际请求 URL。
    source_url: str | None = None
    #: 请求证券的标准身份。
    ths_code: str
    #: 上游状态说明。
    message: str | None = None
    #: 上游返回的证券代码。
    stock: str | None = None
    #: 表示上游认为该证券是否有效。
    isvalid: bool | None = None
    #: 强关联概念名称列表。
    bond: list[str] | None = None
    #: 普通概念名称列表。
    normal: list[str] | None = None
    #: 合并后的结构化标签列表。
    tags: list[ConceptTag] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ConvertibleBondRealtimeSnapshot(QuoteRecord):
    "表示同花顺可转债表格的一行实时快照。"

    #: 可转债的标准同花顺代码。
    ths_code: str
    #: 不含市场前缀的可转债代码。
    code: str
    #: 可转债名称。
    name: str
    #: 涨幅百分比，单位为百分比。
    change_percent: float | None
    #: 最新价。
    price: float | None
    #: 涨跌额。
    change: float | None
    #: 票面利率百分比。
    interest_rate: float | None
    #: 服务端利息字段，计价单位沿用服务端口径。
    interest: float | None
    #: 现量，单位沿用服务端口径。
    current_volume: float | None
    #: 累计成交量，单位沿用服务端口径。
    volume: float | None
    #: 累计成交额，币种和缩放沿用服务端。
    turnover: float | None
    #: 买一量，单位沿用服务端口径。
    bid_volume: float | None
    #: 卖一量，单位沿用服务端口径。
    ask_volume: float | None
    #: 买一价。
    bid_price: float | None
    #: 卖一价。
    ask_price: float | None
    #: 昨收价。
    previous_close: float | None
    #: 当日开盘价。
    open: float | None
    #: 当日最高价。
    high: float | None
    #: 当日最低价。
    low: float | None
    #: 保留服务端返回的全部实时字段，包括尚未投影为具名字段的字段。
    fields: list[MarketRealtimeField] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class ConvertibleBondRealtimeSnapshotsResult(QuoteRecord):
    "可转债实时快照结果。"

    #: 请求证券中收到实时行情的可转债快照。
    bonds: list[ConvertibleBondRealtimeSnapshot] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class CorporateAction(QuoteRecord):
    "表示一条权息资料及其派生汇总值。"

    #: 服务端返回的日期数字，通常为 YYYYMMDD。
    Time: int
    #: 格式化后的日期，通常为 YYYY-MM-DD。
    Date: str
    #: 服务端权息原文。
    SourceText: str
    #: 去掉日期前缀后的权息摘要。
    Summary: str
    #: 解析出的条款列表。
    Items: list[CorporateActionItem] | None
    #: 每 10 股现金分红。
    DividendPer10: float | None
    #: 每 10 股送股数。
    BonusSharePer10: float | None
    #: 每 10 股转增股数。
    TransferSharePer10: float | None
    #: 每 10 股对价现金。
    ConsiderationCashPer10: float | None
    #: 每 10 股对价股票数。
    ConsiderationStockPer10: float | None
    #: 每 10 股配股数。
    RightsIssuePer10: float | None
    #: 配股价格。
    RightsIssuePrice: float | None
    #: 未能归类的权息条款。
    UnknownClauses: list[str] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class CorporateActionItem(QuoteRecord):
    "表示权息摘要中的一个可解析条款。"

    #: 条款类型。
    Type: str
    #: 条款口径中的基准股数。
    BaseShares: float | None
    #: 条款数值。
    Amount: float | None
    #: 折算到每 10 股的数值。
    Per10: float | None
    #: 金额或股数单位。
    Unit: str
    #: 该条款原文。
    SourceText: str
    #: 解析时保留的备注。
    Remark: str


@dataclass(frozen=True, slots=True, kw_only=True)
class DailyCapitalFlow(QuoteRecord):
    "表示单日资金流向分档统计。"

    #: 该资金流快照所属证券的标准身份。
    ths_code: str
    #: 当日成交额。
    turnover: float | None
    #: 主动买入特大单金额。
    active_buy_x_large: float | None
    #: 主动卖出特大单金额。
    active_sell_x_large: float | None
    #: 主动买入大单金额。
    active_buy_large: float | None
    #: 主动卖出大单金额。
    active_sell_large: float | None
    #: 被动买入特大单金额。
    passive_buy_x_large: float | None
    #: 被动卖出特大单金额。
    passive_sell_x_large: float | None
    #: 被动买入大单金额。
    passive_buy_large: float | None
    #: 被动卖出大单金额。
    passive_sell_large: float | None
    #: 主动买入小单金额。
    active_buy_small: float | None
    #: 主动卖出小单金额。
    active_sell_small: float | None
    #: 主动买入中单金额。
    active_buy_medium: float | None
    #: 主动卖出中单金额。
    active_sell_medium: float | None
    #: 被动买入中单金额。
    passive_buy_medium: float | None
    #: 被动卖出中单金额。
    passive_sell_medium: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class DailyPreviousClose(QuoteRecord):
    "表示一个交易日对应的昨收价，不包含完整 K 线字段。"

    #: 交易日，格式通常为 YYYYMMDD。
    time: int
    #: 对应交易日的昨收价。
    prev_close: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class DomesticFuturesQuote(QuoteRecord):
    "境内普通期货的 24 列行情，主力合约、上能源、商品交易所及其夜盘共用此表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 相对昨结的涨幅百分比。
    settlement_change_percent: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 买一价，单位与现价相同。
    bid_price: float | None = None
    #: 卖一价，单位与现价相同。
    ask_price: float | None = None
    #: 买一量，单位沿用市场协议。
    bid_volume: float | None = None
    #: 卖一量，单位沿用市场协议。
    ask_volume: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 持仓量，单位沿用合约协议。
    open_interest: float | None = None
    #: 现增仓，单位与持仓量相同。
    open_interest_change: float | None = None
    #: 日增仓，单位与持仓量相同。
    daily_open_interest_change: float | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 昨收价。
    previous_close: float | None = None
    #: 上一交易日结算价。
    previous_settlement: float | None = None
    #: 当前交易日结算价。
    settlement: float | None = None
    #: 外盘成交量，单位与总量相同。
    outer_volume: float | None = None
    #: 内盘成交量，单位与总量相同。
    inner_volume: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class DragonTigerNewsItem(QuoteRecord):
    "表示一条龙虎解读资讯。"

    #: 上游资讯标识。
    id: str
    #: 资讯标题。
    title: str
    #: 北京时间的发布日期，采用 YYYYMMDD，缺失时为空。
    date: str | None = None
    #: 资讯详情的来源链接。
    url: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class DragonTigerProfitEffectPoint(QuoteRecord):
    "表示某交易日的昨日上榜组合涨幅和上证 50 涨幅。"

    #: 北京时间的交易日，采用 YYYYMMDD 整数。
    trade_date: int
    #: 昨日上榜组合相对昨收的涨幅，1.5 表示 1.5%。
    listed_change_percent: float | None
    #: 上证 50 相对昨收的涨幅，单位为百分比。该日缺数时为 None。
    shanghai_50_change_percent: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class DragonTigerProfitEffectResult(QuoteRecord):
    "表示龙虎榜赚钱效应的日曲线及最近数据点的营业部数。"

    #: 按交易日升序排列的曲线数据。
    points: list[DragonTigerProfitEffectPoint] | None
    #: 最后一个交易日的龙虎榜营业部数，上游缺数时为 None。
    brokerage_count: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class DragonTigerQuote(QuoteRecord):
    "表示龙虎榜股票表的一条上榜记录。"

    #: 行情服务补全的沪深证券身份。
    ths_code: str
    #: 榜单返回的证券短码。
    code: str
    #: 榜单公布的证券简称。
    name: str
    #: 报价站提供的当前涨幅，单位为百分比。
    change_percent: float | None = None
    #: 报价站提供的现价，单位为市场报价货币。
    price: float | None = None
    #: 上榜日涨幅，单位为百分比。
    listed_change_percent: float | None = None
    #: 榜单公布的上榜日价格，单位为市场报价货币。
    listed_price: float | None = None
    #: 上榜记录的净买入金额，单位为人民币元。
    net_buy_amount: float | None = None
    #: 上游自由流通股数，单位为股。
    free_float_shares: float | None = None
    #: 榜单原有的买入占比，1 表示 1%。
    buy_ratio: float | None = None
    #: 上榜记录的总买入金额，单位为人民币元。
    buy_amount: float | None = None
    #: 上榜记录的总卖出金额，单位为人民币元。
    sell_amount: float | None = None
    #: 上榜交易日，格式为 YYYY-MM-DD。
    trade_date: str
    #: 桌面“全部上榜”用于分组的上榜原因。
    reason: str | None = None
    #: 榜单返回的原因编号，可包含多个以 "_" 分隔的编号。
    reason_id: str | None = None
    #: 上游上榜类型的天数，3 对应桌面“3日”标记。
    listing_days: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class DragonTigerTradingAmount(QuoteRecord):
    "表示龙虎榜图表在一个交易日的买入、卖出和净买入金额。"

    #: 北京时间的交易日，采用 YYYYMMDD 整数。
    trade_date: int
    #: 主动买入金额合计，单位为人民币元。
    buy_amount: float | None
    #: 主动卖出金额合计，以人民币元的金额原值返回。绘图时可取负值。
    sell_amount: float | None
    #: 买入金额减卖出金额，单位为人民币元。
    net_buy_amount: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class EarningsGrowthForecastQuote(QuoteRecord):
    "对应“业绩预增”的行情与公告列。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，单位为人民币元。
    price: float | None = None
    #: 最新业绩预告分类。上游缺列时为 None。
    forecast_type: str | None = None
    #: 问财“最新净利润同比增长率”列，1 表示 1%。
    net_profit_yoy_percent: float | None = None
    #: 问财最新预告净利润，单位为人民币元。
    forecast_net_profit: float | None = None
    #: 上年同期净利润，单位为人民币元。
    prior_year_net_profit: float | None = None
    #: 公告中的业绩变化原因。上游缺列时为 None。
    forecast_reason: str | None = None
    #: 最新业绩预告摘要。上游缺列时为 None。
    forecast_summary: str | None = None
    #: 滚动十二个月市盈率倍数。
    price_earnings_ttm: float | None = None
    #: 流通市值，单位为人民币元。
    float_market_capitalization: float | None = None
    #: 所属行业。上游缺列时为 None。
    industry: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ExchangeRateQuote(QuoteRecord):
    "基本汇率、交叉汇率和反向汇率共用的行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 买入汇率。
    bid_price: float | None = None
    #: 卖出汇率。
    ask_price: float | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 累计成交笔数。
    transaction_count: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ExchangeRatesResult(QuoteRecord):
    "基本、交叉或反向汇率列表。"

    #: 列表分页和市场上下文。
    metadata: GlobalMarketTableMetadata
    #: 返回的汇率证券。
    rates: list[SecurityItem] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class FinancialSnapshot(QuoteRecord):
    "将选定财务指标对齐到一只 THSCode。"

    #: 标识返回这些指标的证券。
    ths_code: str
    #: 总股本及其数据日期。未请求或未获得有效值时为 None。
    total_shares: FinancialSnapshotValue | None = None
    #: 流通股本及其数据日期。未请求或未获得有效值时为 None。
    float_shares: FinancialSnapshotValue | None = None
    #: 每股净资产及其数据日期。未请求或未获得有效值时为 None。
    net_asset_per_share: FinancialSnapshotValue | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FinancialSnapshotValue(QuoteRecord):
    "同时保留财务指标值及其服务端数据日期。"

    #: 服务端财务数据日期，通常使用 YYYYMMDD 格式。
    as_of: int
    #: 请求的财务指标值，单位和缩放沿用该指标的服务端口径。
    value: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundHeavyHoldingStockQuote(QuoteRecord):
    "对应精选策略“基金重仓”的桌面表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，单位为人民币元。
    price: float | None = None
    #: 基金持股比例，1 表示 1%。上游缺列时为 None。
    fund_holding_percent: float | None = None
    #: 持有该股票的基金家数。上游缺列时为 None。
    fund_count: int | None = None
    #: 基金持股数量，单位为股。上游缺列时为 None。
    fund_shares: float | None = None
    #: 基金持股市值，单位为人民币元。上游缺列时为 None。
    fund_holding_value: float | None = None
    #: 所属行业。上游缺列时为 None。
    industry: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundQuote(QuoteRecord):
    "ETF、LOF 和 T+0 基金共用的场内基金行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 市场涨速百分比。
    rise_speed: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 基金单位净值。
    net_asset_value: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 昨收价。
    previous_close: float | None = None
    #: 买一价，单位与现价相同。
    bid_price: float | None = None
    #: 卖一价，单位与现价相同。
    ask_price: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 买一量，单位沿用市场协议。
    bid_volume: float | None = None
    #: 卖一量，单位沿用市场协议。
    ask_volume: float | None = None
    #: 委比百分比。
    order_ratio: float | None = None
    #: 均笔成交额，使用市场计价货币。
    average_transaction_amount: float | None = None
    #: 累计成交笔数。
    transaction_count: int | None = None
    #: 外盘成交量，单位与总量相同。
    outer_volume: float | None = None
    #: 内盘成交量，单位与总量相同。
    inner_volume: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundRealtimeSnapshot(QuoteRecord):
    "表示同花顺 ETF、LOF 或 T+0 基金表格的一行实时快照。"

    #: 基金的标准同花顺代码。
    ths_code: str
    #: 不含市场前缀的基金代码。
    code: str
    #: 基金名称。
    name: str
    #: 涨幅百分比，单位为百分比。
    change_percent: float | None
    #: 最新价。
    price: float | None
    #: 涨跌额。
    change: float | None
    #: 涨速百分比，采用服务端字段口径。
    rise_speed: float | None
    #: 量比。
    volume_ratio: float | None
    #: ETF 净值。
    net_asset_value: float | None
    #: 累计成交额，币种和缩放沿用服务端。
    turnover: float | None
    #: 换手率百分比。
    turnover_rate: float | None
    #: 振幅百分比，采用服务端口径。
    amplitude: float | None
    #: 当日最高价。
    high: float | None
    #: 当日最低价。
    low: float | None
    #: 当日开盘价。
    open: float | None
    #: 昨收价。
    previous_close: float | None
    #: 买一价。
    bid_price: float | None
    #: 卖一价。
    ask_price: float | None
    #: 累计成交量，单位沿用服务端口径。
    volume: float | None
    #: 现量，单位沿用服务端口径。
    current_volume: float | None
    #: 买一量，单位沿用服务端口径。
    bid_volume: float | None
    #: 卖一量，单位沿用服务端口径。
    ask_volume: float | None
    #: 委比百分比。
    order_ratio: float | None
    #: 均笔额，币种和缩放沿用服务端。
    average_transaction_amount: float | None
    #: 成交笔数。
    transaction_count: float | None
    #: 外盘成交量，单位沿用服务端口径。
    outer_volume: float | None
    #: 内盘成交量，单位沿用服务端口径。
    inner_volume: float | None
    #: 保留服务端返回的全部实时字段，包括尚未投影为具名字段的字段。
    fields: list[MarketRealtimeField] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundRealtimeSnapshotsResult(QuoteRecord):
    "基金实时快照结果。"

    #: 本次查询使用的基金目录。
    category: str
    #: 请求证券中收到实时行情的基金快照。
    funds: list[FundRealtimeSnapshot] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class FundStockHolding(QuoteRecord):
    "基金最近一期报告披露的股票重仓项。"

    #: 持仓股票的标准证券身份，可直接用于行情查询。
    ths_code: str
    #: 服务端报告中的持仓序号。
    rank: int
    #: 持仓市值占基金净资产的百分比。1 表示 1%。
    weight_percent: float | None
    #: 披露所对应的报告期日期，格式 YYYY-MM-DD。
    report_date: str


@dataclass(frozen=True, slots=True, kw_only=True)
class FuturesQuote(QuoteRecord):
    "普通期货表共用的 23 列行情，外盘和香港期货直接使用这套表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 相对昨结的涨幅百分比。
    settlement_change_percent: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 买一价，单位与现价相同。
    bid_price: float | None = None
    #: 卖一价，单位与现价相同。
    ask_price: float | None = None
    #: 买一量，单位沿用市场协议。
    bid_volume: float | None = None
    #: 卖一量，单位沿用市场协议。
    ask_volume: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 持仓量，单位沿用合约协议。
    open_interest: float | None = None
    #: 现增仓，单位与持仓量相同。
    open_interest_change: float | None = None
    #: 日增仓，单位与持仓量相同。
    daily_open_interest_change: float | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 昨收价。
    previous_close: float | None = None
    #: 上一交易日结算价。
    previous_settlement: float | None = None
    #: 当前交易日结算价。
    settlement: float | None = None
    #: 外盘成交量，单位与总量相同。
    outer_volume: float | None = None
    #: 内盘成交量，单位与总量相同。
    inner_volume: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FuturesRelatedSecurity(QuoteRecord):
    "表示 block 服务器返回的板块内容证券。"

    #: 板块内容中的标准证券身份。
    ths_code: str
    #: 市场前缀加短代码组成的完整代码。
    full_code: str | None = None
    #: 从 MARKET(code) 片段保留下来的服务端证券片段。
    source_text: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FuturesRelation(QuoteRecord):
    "表示期货关联证券返回的一行关系。"

    #: 服务端返回的关联证券身份。
    ths_code: str
    #: 服务端返回的完整代码。
    full_code: str | None = None
    #: 服务端 AGGLZT 字段中的关联描述。
    link_text: str | None = None
    #: 该行的服务端逗号分隔文本。
    source_text: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class FuturesStockLinkageQuote(QuoteRecord):
    "期股联动表的一行行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 相对昨结的涨幅百分比。
    settlement_change_percent: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 板块服务返回的 A 股关联主题文本。
    related_theme: str | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 昨收价。
    previous_close: float | None = None
    #: 买一价，单位与现价相同。
    bid_price: float | None = None
    #: 卖一价，单位与现价相同。
    ask_price: float | None = None
    #: 买一量，单位沿用市场协议。
    bid_volume: float | None = None
    #: 卖一量，单位沿用市场协议。
    ask_volume: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 持仓量，单位沿用合约协议。
    open_interest: float | None = None
    #: 上一交易日持仓量。
    previous_open_interest: float | None = None
    #: 现增仓，单位与持仓量相同。
    open_interest_change: float | None = None
    #: 上一交易日结算价。
    previous_settlement: float | None = None
    #: 当前交易日结算价。
    settlement: float | None = None
    #: 外盘成交量，单位与总量相同。
    outer_volume: float | None = None
    #: 内盘成交量，单位与总量相同。
    inner_volume: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class GlobalIndexQuote(QuoteRecord):
    "全球指数各地区及其股指期货分区的 9 列行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 当日最高价，单位与现价相同。
    high: float | None = None
    #: 当日最低价，单位与现价相同。
    low: float | None = None
    #: 开盘价，单位与现价相同。
    open: float | None = None
    #: 上一交易日的收盘价，单位与现价相同。
    previous_close: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class GlobalIndicesResult(QuoteRecord):
    "一个全球指数分区的分页证券列表。"

    #: 本次查询的指数分区。
    region: str
    #: 列表分页和板块上下文。
    metadata: GlobalMarketTableMetadata
    #: 该分区返回的指数证券。
    indexes: list[SecurityItem] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class GlobalMarketQuote(QuoteRecord):
    "全球指数各分区共用的 8 列行情，汇率分区直接使用此表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 当日最高价，单位与现价相同。
    high: float | None = None
    #: 当日最低价，单位与现价相同。
    low: float | None = None
    #: 开盘价，单位与现价相同。
    open: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class GlobalMarketTableMetadata(QuoteRecord):
    "表示全球市场列表的板块、分页及排序上下文。"

    #: 板块列表使用的标准板块身份。按市场查询时，板块 ID 为 0。
    block: Block | None = None
    #: 市场列表使用的市场代码。板块列表时为空。
    market: str | None = None
    #: 服务端总数。未返回时为 -1。
    total_count: int
    #: 本次请求的排序起始位置。
    sort_begin: int | None = None
    #: 本次请求的返回数量。
    sort_count: int | None = None
    #: 本次请求的排序字段 ID。
    sort_id: str | None = None
    #: 本次请求的排序方向。
    sort_order: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class HKStocksResult(QuoteRecord):
    "港股列表。"

    #: 列表分页和板块上下文。
    metadata: GlobalMarketTableMetadata
    #: 返回的港股证券。
    stocks: list[SecurityItem] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class HongKongStockQuote(QuoteRecord):
    "全部港股、港股主板和港股创业板共用的行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None
    #: 昨收价。
    previous_close: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 以滚动十二个月盈利计算的市盈率。
    price_earnings_ttm: float | None = None
    #: 市净率。
    price_book: float | None = None
    #: 港股净利润，币种及报告口径沿用服务端。
    net_profit: float | None = None
    #: 每股净资产，使用市场计价货币。
    net_asset_per_share: float | None = None
    #: 总市值，使用市场计价货币。
    market_capitalization: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class HotBlockCalendarBlock(QuoteRecord):
    "表示热点事件服务返回的板块代码身份。"

    #: 热点事件接口使用的专用板块代码。
    code: str | None = None
    #: 上游展示名称。
    name: str | None = None
    #: 板块名称的拼音文本，来自上游 py 字段。
    py: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class HotBlockCalendarEvent(QuoteRecord):
    "表示某日热点事件。"

    #: 源数据的自然日。
    date: str
    #: 标准化后的自然日。
    date_at: str | None = None
    #: 事件标题。
    title: str | None = None
    #: 包含 HotEventNews 可接受的热点事件板块代码身份。
    blocks: list[HotBlockCalendarBlock] | None = None
    #: 包含可由 ResolveSecurities 解析的未补全证券代码。
    security_codes: list[str] | None = None
    #: 将每个未补全代码映射到上游展示名称。
    security_names: dict[str, str] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class HotBlockCalendarResult(QuoteRecord):
    "表示热点板块事件日历结果。"

    #: 实际请求 URL。
    source_url: str | None = None
    #: 服务端错误码。
    errorcode: str | None = None
    #: 服务端错误信息。
    errormsg: str | None = None
    #: 按时间顺序排列的平铺事件列表，适合 Agent 遍历。
    items: list[HotBlockCalendarEvent] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class HotEventNewsItem(QuoteRecord):
    "表示一条标准化的热点事件资讯。"

    #: 新闻 ID。
    id: str | None = None
    #: 新闻标题。
    title: str | None = None
    #: 新闻详情地址。
    url: str | None = None
    #: 保留上游时间游标或日期文本。
    published_text: str | None = None
    #: 标准化后的发布时间。
    published_at: str | None = None
    #: 可先传给 ResolveSecurities，再做证券维度分析。
    security_codes: list[str] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class HotEventNewsResult(QuoteRecord):
    "表示热点事件新闻查询结果。"

    #: 实际查询的热点事件板块代码身份。
    block: HotBlockCalendarBlock
    #: 标准化后的已选时间线。
    range: str
    #: 实际请求 URL。
    source_url: str | None = None
    #: 新闻条目列表。
    items: list[HotEventNewsItem] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class Index(QuoteRecord):
    "表示指数证券身份及展示名称。"

    #: 指数在行情体系中的市场与代码。
    ths_code: str
    #: 可选的指数展示名称，指数以 THSCode 识别。
    name: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class IndexCallAuctionQuote(QuoteRecord):
    "表示指数集合竞价阶段的一个报价点。"

    #: 该报价所属的标准指数身份。
    index: Index
    #: 该报价所属的开盘或收盘集合竞价阶段。
    phase: str
    #: 竞价时间戳或服务端 markettime 原值。
    time: int
    #: 指数竞价价格，来自服务端 newprice 字段。
    price: float | None
    #: 竞价成交量，来自服务端 volume 字段。
    volume: float | None
    #: 领先价，来自服务端 leadprice 字段。
    lead_price: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class IndexTableQuote(QuoteRecord):
    "全部指数、系列指数和指标股共用的行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class IndicatorStockQuote(QuoteRecord):
    "指标股表的一行行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 累计成交额，使用市场计价货币。
    turnover: float | None = None
    #: 该指数对应的成分板块，可传给 BlockConstituents。
    constituent_block: Block


@dataclass(frozen=True, slots=True, kw_only=True)
class Industry(QuoteRecord):
    "表示行业证券身份及展示名称。"

    #: 行业在行情体系中的市场与代码。
    ths_code: str
    #: 可选的行业展示名称，行业以 THSCode 识别。
    name: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class IndustryBlockQuote(QuoteRecord):
    "行业板块的报价、估值及机构持仓。"

    #: 行业指数的完整市场身份。
    ths_code: str
    #: 行业名称。
    name: str
    #: 相对昨收的涨幅百分比。
    change_percent: float | None = None
    #: 主力净流入金额，使用市场计价货币。
    main_force_net_inflow: float | None = None
    #: 行业主力净量，沿用大单净量字段口径。
    main_force_net_volume: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 五分钟涨速百分比。
    five_minute_rise_speed: float | None = None
    #: 上涨成分家数。
    advancing_count: int | None = None
    #: 下跌成分家数。
    declining_count: int | None = None
    #: 当日成交额，单位为元。
    turnover: float | None = None
    #: 已披露公司数与总公司数的原文，例如“36/36”。
    reporting_companies: str | None = None
    #: 机构持仓总环比百分比。
    holdings_change: float | None = None
    #: QFII 持仓环比百分比。
    qfii_holdings_change: float | None = None
    #: 险资持仓环比百分比。
    insurance_holdings_change: float | None = None
    #: 陆股通持仓环比百分比。
    stock_connect_holdings_change: float | None = None
    #: 国家队持仓环比百分比。
    national_team_holdings_change: float | None = None
    #: 公募基金持仓环比百分比。
    fund_holdings_change: float | None = None
    #: 社保基金持仓环比百分比。
    social_fund_holdings_change: float | None = None
    #: 机构调研数，单位为次。
    research_count: int | None = None
    #: 行业净利润同比百分比。
    net_profit_yoy: float | None = None
    #: 行业滚动市盈率，单位为倍。
    price_earnings_ttm: float | None = None
    #: 行业市净率，单位为倍。
    price_book: float | None = None
    #: 行业市销率，单位为倍。
    price_sales: float | None = None
    #: 行业每股收益，单位沿用行情源。
    earnings_per_share: float | None = None
    #: 行业净资产收益率，保留行情源口径。
    return_on_equity: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class IndustryChild(QuoteRecord):
    "表示行业明细返回的一只子证券或子行业。"

    #: 可继续展开或查询行情、资讯的标准子行业身份。
    industry: Industry
    #: 服务端返回的完整代码，例如 URFI881121。
    full_code: str | None = None
    #: 服务端代码片段。
    source_text: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class IndustryMapping(QuoteRecord):
    "表示一只证券及其所属行业。"

    #: 输入证券的标准身份。
    ths_code: str
    #: 可继续用于行业行情、资讯和成分展开的标准行业身份。
    industry: Industry
    #: 文本协议返回的服务端文本行。
    source_text: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class IntradayBar(QuoteRecord):
    "表示分时走势中的一个时间点。"

    #: 服务端以 1900 年为基准的紧凑分钟时间编码，保留原始整数。
    time: int
    #: 当前价格。
    price: float | None
    #: 累计成交量，单位沿用市场协议。服务端未提供时为 0。
    volume: float | None
    #: 累计成交额，使用市场计价货币。服务端未提供时为 0。
    turnover: float | None
    #: 领先指标。普通个股通常为 0。
    lead_indicator: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class KLine(QuoteRecord):
    "表示普通 K 线记录。"

    #: 交易日期或时间，日 K 通常为 YYYYMMDD。
    time: int
    #: 当前周期的开盘价，单位沿用市场报价。
    open: float | None
    #: 当前周期的最高价，单位沿用市场报价。
    high: float | None
    #: 当前周期的最低价，单位沿用市场报价。
    low: float | None
    #: 当前周期的收盘价，单位沿用市场报价。尚未结束的周期使用查询时点的行情。
    close: float | None
    #: 当前周期的累计成交量，单位沿用市场协议。
    volume: float | None
    #: 当前周期的累计成交额，计价货币沿用所属市场。
    turnover: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class LimitDownStockQuote(QuoteRecord):
    "对应“今日跌停股票”的桌面表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 现价，单位为人民币元。
    price: float | None = None
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 涨速百分比。
    rise_speed: float | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 所属行业。上游缺列时为 None。
    industry: str | None = None
    #: 市净率倍数。
    price_book_ratio: float | None = None
    #: 流通市值，单位为人民币元。
    float_market_capitalization: float | None = None
    #: 总市值，单位为人民币元。
    market_capitalization: float | None = None
    #: 主力净流入金额，单位为人民币元。
    main_force_net_inflow: float | None = None
    #: 主力净量，保留桌面百分比口径。
    main_force_net_volume: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 北京时间 HH:mm:ss。上游缺列时为 None。
    first_limit_down_time: str | None = None
    #: 北京时间 HH:mm:ss。上游缺列时为 None。
    final_limit_down_time: str | None = None
    #: 连续跌停的交易日数。
    consecutive_limit_down_days: int | None = None
    #: 最新封单金额，单位为人民币元。
    limit_down_order_amount: float | None = None
    #: 封单量与成交量的比值，0.11 表示 11%。
    limit_down_order_volume_ratio: float | None = None
    #: 当日跌停板打开次数。
    limit_down_open_count: int | None = None
    #: 以滚动十二个月盈利计算的市盈率倍数。
    price_earnings_ttm: float | None = None
    #: 近 3 个交易日的涨幅，1 表示上涨 1%。
    three_day_change_percent: float | None = None
    #: 近 5 个交易日的涨幅，1 表示上涨 1%。
    five_day_change_percent: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class LimitUpAnalysisResult(QuoteRecord):
    "表示指定个股和日期的涨停原因及披露文本。"

    #: 实际请求 URL。
    source_url: str | None = None
    #: 请求证券的标准身份。
    ths_code: str
    #: 分析日期，格式为 YYYYMMDD。
    date: str | None = None
    #: 上游状态码。
    status_code: str | None = None
    #: 上游状态说明。
    status_message: str | None = None
    #: 涨停原因分类。
    reason_kind: str | None = None
    #: 涨停原因披露文本。
    reason_revealed: str | None = None
    #: ReasonKind 和 ReasonRevealed 拼接后的可读文本。
    text: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class LimitUpStockQuote(QuoteRecord):
    "对应“今日涨停股票”的桌面表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 现价，单位为人民币元。
    price: float | None = None
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 涨速百分比。
    rise_speed: float | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 所属行业。上游缺列时为 None。
    industry: str | None = None
    #: 市净率倍数。
    price_book_ratio: float | None = None
    #: 流通市值，单位为人民币元。
    float_market_capitalization: float | None = None
    #: 总市值，单位为人民币元。
    market_capitalization: float | None = None
    #: 主力净流入金额，单位为人民币元。
    main_force_net_inflow: float | None = None
    #: 主力净量，保留桌面百分比口径。
    main_force_net_volume: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 首板、连板或 N 天 M 板等桌面文本。上游缺列时为 None。
    limit_up_state: str | None = None
    #: 北京时间 HH:mm:ss。上游缺列时为 None。
    first_limit_up_time: str | None = None
    #: 北京时间 HH:mm:ss。上游缺列时为 None。
    final_limit_up_time: str | None = None
    #: 连续涨停的交易日数。
    consecutive_limit_up_days: int | None = None
    #: 最新封单金额，单位为人民币元。
    limit_up_order_amount: float | None = None
    #: 封单量与成交量的比值，0.11 表示 11%。
    limit_up_order_volume_ratio: float | None = None
    #: 换手板、一字板或 T 字板等桌面文本。上游缺列时为 None。
    limit_up_type: str | None = None
    #: 近一年涨停次数。
    one_year_limit_up_count: int | None = None
    #: 以滚动十二个月盈利计算的市盈率倍数。
    price_earnings_ttm: float | None = None
    #: 近 3 个交易日的涨幅，1 表示上涨 1%。
    three_day_change_percent: float | None = None
    #: 近 5 个交易日的涨幅，1 表示上涨 1%。
    five_day_change_percent: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class LinkRelation(QuoteRecord):
    "表示 stocklink.ini 中一个关联代码映射。"

    #: stocklink.ini 的 section 名称，例如 stock_16_Z_A。
    link_key: str
    #: section 内的 key。
    source_key: str
    #: section 内的 value。
    target_key: str
    #: 从 SourceKey 解析出的市场前缀或数字市场。
    source_market: str | None = None
    #: 从 SourceKey 解析出的证券代码。
    source_code: str | None = None
    #: 从 TargetKey 解析出的市场前缀或数字市场。
    target_market: str | None = None
    #: 从 TargetKey 解析出的证券代码。
    target_code: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ListedIPOQuote(QuoteRecord):
    "已上市新股表的一行行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 封板天数。
    limit_up_days: int | None = None
    #: 开板天数。
    opened_limit_days: int | None = None
    #: 发行市盈率。
    issue_price_earnings: float | None = None
    #: 流通市值，使用市场计价货币。
    float_market_capitalization: float | None = None
    #: 总市值，使用市场计价货币。
    market_capitalization: float | None = None
    #: 板块服务返回的所属行业名称。
    industry: str | None = None
    #: 上市至今涨幅百分比。
    change_since_listing: float | None = None
    #: 主力净流入金额，使用市场计价货币。
    main_force_net_inflow: float | None = None
    #: 主力净量，保留服务端口径。
    main_force_net_volume: float | None = None
    #: 问财返回的成交额，单位为元。
    turnover: float | None = None
    #: 问财返回的主力资金流向金额。
    main_fund_flow: float | None = None
    #: 主力资金流向与流通市值的比值，保留问财口径。
    main_fund_flow_to_float_value: float | None = None
    #: 上市首日每股开盘价。
    first_day_open: float | None = None
    #: 每股发行价格。
    issue_price: float | None = None
    #: 发行资料中的实际涨幅百分比。
    actual_change_percent: float | None = None
    #: 上市首日振幅百分比。
    first_day_amplitude: float | None = None
    #: 5 日涨幅百分比。
    five_day_change_percent: float | None = None
    #: 10 日涨幅百分比。
    ten_day_change_percent: float | None = None
    #: 发行中签率百分比。
    allotment_rate: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketCallAuctionOverviewResult(QuoteRecord):
    "表示一个指数的开盘集合竞价曲线。"

    #: 请求的标准指数代码。
    ths_code: str
    #: 交易日，格式为 YYYYMMDD。
    trade_date: str
    #: 上一交易日的指数收盘点位。
    previous_close: float | None
    #: 按时间升序排列的竞价数据点。
    points: list[MarketCallAuctionPoint] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketCallAuctionPoint(QuoteRecord):
    "表示一个竞价时点的指数走势及股票涨跌家数。"

    #: 竞价时点的 Unix 秒级时间戳，北京时间通常在 09:15 至 09:25。
    timestamp: int
    #: 竞价方向的指数点位，上游未提供有效值时为 None。
    index_price: float | None = None
    #: 相对昨收的竞价涨幅，1.5 表示 1.5%。点位缺失时为 None。
    change_percent: float | None = None
    #: 服务端统计范围内的股票涨跌家数，未提供时为 None。
    breadth: CallAuctionBreadth | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketCallAuctionRatingQuote(QuoteRecord):
    "对应“竞价评级”的桌面表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 上一交易日尾盘主力资金净流入，单位为人民币元。
    prior_late_session_net_inflow: float | None = None
    #: 所属行业。上游缺列时为 None。
    industry: str | None = None
    #: 以滚动十二个月盈利计算的市盈率倍数。
    price_earnings_ttm: float | None = None
    #: 流通市值，单位为人民币元。
    float_market_capitalization: float | None = None
    #: 相对昨收的当前涨幅，单位为百分比。
    change_percent: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 涨速百分比。
    rise_speed: float | None = None
    #: 5 日涨幅，单位为百分比。
    five_day_change_percent: float | None = None
    #: 看多、偏多、看空、偏空或混战。
    rating: str
    #: 服务端的评级编号，0 至 4 对应看多、偏多、看空、偏空和混战。
    rating_code: int
    #: 开盘涨幅，单位为百分比。
    opening_change_percent: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketCallAuctionUnusualQuote(QuoteRecord):
    "对应“竞价异动”的桌面表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 上一交易日尾盘主力资金净流入，单位为人民币元。
    prior_late_session_net_inflow: float | None = None
    #: 所属行业。上游缺列时为 None。
    industry: str | None = None
    #: 以滚动十二个月盈利计算的市盈率倍数。
    price_earnings_ttm: float | None = None
    #: 流通市值，单位为人民币元。
    float_market_capitalization: float | None = None
    #: 相对昨收的当前涨幅，单位为百分比。
    change_percent: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 涨速百分比。
    rise_speed: float | None = None
    #: 5 日涨幅，单位为百分比。
    five_day_change_percent: float | None = None
    #: 异动发生时间，以北京时间返回。
    time: str
    #: 异动类型名称。
    event_type: str
    #: 异动类型的原始编号。
    event_type_code: int
    #: 按桌面规则渲染的异动说明。无法生成时为空。
    description: str | None = None
    #: 桌面竞价涨幅，单位为百分比。
    auction_change_percent: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketChangeEvent(QuoteRecord):
    "表示一条标准化的全市场异动事件。"

    #: 异动事件标题。
    title: str | None = None
    #: 服务端提供的主标题。
    main_title: str | None = None
    #: 服务端异动分类。
    type: str | None = None
    #: 已解析为标准身份的关联证券。
    securities: list[str] | None = None
    #: 无法解析为标准身份的原始证券代码。
    unresolved_codes: list[str] | None = None
    #: 服务端返回的原始关联证券列表。
    source_security_list: str | None = None
    #: 关联资讯标题。
    news_title: str | None = None
    #: 关联资讯链接。
    news_url: str | None = None
    #: 服务端提供的第三方事件类型。
    third_party_type: str | None = None
    #: 服务端提供的第三方事件标识。
    third_party_id: str | None = None
    #: 按来源时间字段归一化后的事件发布时间。
    published_at: str | None = None
    #: 保留服务端原始刷新时间数值。
    source_refresh_time: float | None = None
    #: 保留服务端原始事件时间数值。
    source_event_time: float | None = None
    #: 保留服务端原始读取状态。
    source_read_state: str | None = None
    #: 保留服务端原始删除标记。
    source_deletion_marker: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketIntradayBar(QuoteRecord):
    "表示一个市场分时点。"

    #: 请求对应的标准证券身份。
    ths_code: str
    #: 以 1900 年为基准的紧凑分钟时间编码，保留原始整数。
    time: int
    #: 分时点价格。
    price: float | None
    #: 累计成交量。服务端未返回该字段时为 0，单位沿用市场协议。
    volume: float | None
    #: 累计成交额。服务端未返回该字段时为 0，使用市场计价货币。
    turnover: float | None
    #: 领先指标。服务端未返回该字段时为 0。
    lead_indicator: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketMetadata(QuoteRecord):
    "表示 TCP id=240 返回的市场初始化 INI。"

    #: 本次请求使用的市场代码。
    market: str | None = None
    #: 本次请求使用的 timemaa 版本标识。
    version_flag: int | None = None
    #: [Market] section 中声明的主市场 ID 列表。
    root_market_ids: list[str] | None = None
    #: 按 INI 文件顺序保存全部 section。
    sections: list[MarketMetadataSection] | None = None
    #: 解码后的完整 INI 文本。
    source_text: str


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketMetadataSection(QuoteRecord):
    "表示 market.ini 中的一个 section。"

    #: INI section 名，例如 Market、Market_16、Market_16_17。
    name: str
    #: section 名中 Market_ 后的第一段服务端市场 ID，例如 16。
    market_id: str | None = None
    #: section 名中 Market_<主市场>_<子市场> 的第三段服务端市场 ID。
    sub_market_id: str | None = None
    #: 市场完整名称。
    full_name: str | None = None
    #: 市场简称。
    short_name: str | None = None
    #: 子市场或证券类型名称。
    type_name: str | None = None
    #: TimeMaa 版本标识。
    time_version: str | None = None
    #: StockType 中声明的子类型 ID 列表。
    stock_type_ids: list[str] | None = None
    #: 成交量单位。
    volume_unit: int | None = None
    #: 价格小数位数。
    price_decimal: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketPriceLimitAnalysisResult(QuoteRecord):
    "表示一个交易日的全市场涨跌停分析。"

    #: 请求的交易日，格式为 YYYYMMDD。
    trade_date: str
    #: 按北京时间解析的上游更新时间。零值表示上游未提供。
    updated_at: str | None = None
    #: 按北京时间升序排列的分时家数。
    points: list[MarketPriceLimitPoint] | None
    #: 上游在部分时点提供的股票列表，按北京时间升序排列。
    stock_lists: list[MarketPriceLimitStockList] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketPriceLimitPoint(QuoteRecord):
    "表示“涨停跌停分析”的一个分时数据点。"

    #: 北京时间，格式为 HH:mm。
    time: str
    #: 涨停家数，包含一字涨停。
    limit_up: int
    #: 跌停家数。
    limit_down: int
    #: 一字涨停家数。
    one_price_limit_up: int
    #: 非一字涨停家数。
    non_one_price_limit_up: int


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketPriceLimitStockList(QuoteRecord):
    "表示某一时点按涨跌停类型分组的证券代码列表。"

    #: 北京时间，格式为 HH:mm。
    time: str
    #: 上涨至涨停的原始证券短码，包含一字涨停。
    limit_up: list[str] | None
    #: 跌停证券的原始短码。
    limit_down: list[str] | None
    #: 一字涨停证券的原始短码。
    one_price_limit_up: list[str] | None
    #: 非一字涨停证券的原始短码。
    non_one_price_limit_up: list[str] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketRealtimeField(QuoteRecord):
    "保留服务端返回的一个实时字段及其原始值。"

    #: 行情协议字段 ID。
    id: int
    #: 协议字段码表中的字段名。未识别字段会保留编号。
    name: str
    #: 本次响应解码后的协议值。无法解码的字段值可能为 None。
    value: Any = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketRealtimeQuote(QuoteRecord):
    "表示一只全球市场证券的实时字段。"

    #: 调用方传入的标准证券身份。
    ths_code: str
    #: 行情服务返回的证券身份，可能使用其当前市场代码。
    server_ths_code: str | None = None
    #: 调用方证券身份中的市场代码。
    market: str
    #: 不含四位市场前缀的证券代码。
    code: str
    #: 服务端返回的证券名称。
    name: str | None = None
    #: 最新价。
    price: float | None
    #: 涨跌额。
    change: float | None
    #: 涨跌幅，1 表示上涨 1%。
    change_percent: float | None
    #: 昨收价。
    previous_close: float | None
    #: 开盘价。
    open: float | None
    #: 最高价。
    high: float | None
    #: 最低价。
    low: float | None
    #: 累计成交量。单位沿用所属市场的协议口径。
    volume: float | None
    #: 累计成交额，计价货币沿用所属市场。
    turnover: float | None
    #: 服务端返回的成交笔数。
    transaction_count: float | None
    #: 现量。
    current_volume: float | None
    #: 振幅，单位和计算口径沿用服务端。
    amplitude: float | None
    #: 买价或买一价，具体字段取决于市场。
    bid_price: float | None
    #: 买一量。
    bid_volume: float | None
    #: 卖价或卖一价，具体字段取决于市场。
    ask_price: float | None
    #: 卖一量。
    ask_volume: float | None
    #: 每股收益。
    earnings_per_share: float | None
    #: 每股净资产。
    net_asset_per_share: float | None
    #: 净利润，规模和币种沿用服务端。
    net_profit: float | None
    #: 市盈率 TTM 或服务端最接近的动态市盈字段。
    price_earnings_ttm: float | None
    #: 市净率。
    price_book: float | None
    #: 总市值，币种和缩放沿用服务端。
    market_capitalization: float | None
    #: 按字段 ID 升序保留服务端实际返回的全部列，不同市场可提供不同列。
    fields: list[MarketRealtimeField] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketSecurityNameEntry(QuoteRecord):
    "表示从证券名称 INI 展开的单条代码名称。"

    #: 名称新增、更新或删除所对应的标准证券身份。
    ths_code: str
    #: 解析后的证券名称。name_64_67 section 会取 | 前的主名称。
    name: str | None = None
    #: 来源 INI section。
    section: str
    #: 标识来源分段。
    tag: str
    #: 标识来源分段大小类型。
    size: str
    #: INI value 文本。
    source_value: str | None = None
    #: 表示增量分段中 value 为空的删除语义。
    deleted: bool | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketSecurityNameSection(QuoteRecord):
    "表示证券名称 INI 中的一个 section。"

    #: INI section 名，例如 name_16_USZA。
    name: str
    #: 从 section 名第三段推导出的市场代码。
    market: str | None = None
    #: 该 section 的 ConfigVer。
    config_version: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketSecurityNameSegment(QuoteRecord):
    "表示证券名称文件的一个 real/history/base 分段。"

    #: 标识当前分段类型。
    tag: str
    #: 标识当前分段是 full、diff 还是 none。
    size: str
    #: 该分段解码后的 INI 文本。
    source_ini: str
    #: 按 INI section 保留的结构化键值。
    sections: list[MarketSecurityNameSection] | None = None
    #: 从 Sections 中展开的证券名称条目。
    entries: list[MarketSecurityNameEntry] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketSecurityNamesResult(QuoteRecord):
    "表示市场证券名称文件结果。"

    #: 服务端返回的 header 文本。
    source_header_text: str
    #: 实时证券名称分段。服务端未返回时为 None。
    realtime: MarketSecurityNameSegment | None = None
    #: 历史证券名称分段。服务端未返回时为 None。
    history: MarketSecurityNameSegment | None = None
    #: 基础证券名称分段。服务端未返回时为 None。
    base: MarketSecurityNameSegment | None = None
    #: 按服务端 header 声明顺序保存全部分段。
    items: list[MarketSecurityNameSegment] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class MarketTimelineReadinessResult(QuoteRecord):
    "表示 id=260 市场时间索引校验结果。"

    #: 本次请求使用的市场代码。
    market: str
    #: 本次请求携带的 timeindexday 原文。
    time_index_day: str
    #: 表示服务端返回了非空响应且未返回 timeindexinit=fail。
    ready: bool
    #: 服务端返回的 timeindexinit 状态。
    status: str | None = None
    #: 服务端响应中的 timeindexday 原文。
    response_time_index_day: str | None = None
    #: 服务端文本响应。
    source_text: str


@dataclass(frozen=True, slots=True, kw_only=True)
class NewsFlashFilter(QuoteRecord):
    "表示快讯筛选项。"

    #: 筛选项 ID。
    id: str | None = None
    #: 筛选项名称。
    name: str | None = None
    #: 服务端埋点标记。
    bury: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class NewsFlashItem(QuoteRecord):
    "表示一条 7x24 快讯。"

    #: 快讯 ID。
    id: str | None = None
    #: 服务端序列号。
    seq: str | None = None
    #: 快讯标题。
    title: str | None = None
    #: 快讯摘要。
    digest: str | None = None
    #: 详情地址。
    url: str | None = None
    #: App 详情地址。
    appUrl: str | None = None
    #: 分享地址。
    shareUrl: str | None = None
    #: 包含从全部上游关联字段归一化得到的关联证券。
    securities: list[NewsFlashSecurity] | None = None
    #: 快讯类型。
    type: str | None = None
    #: 展示颜色标记。
    color: str | None = None
    #: 主标签。
    tag: str | None = None
    #: 标签详情列表。
    tags: list[NewsFlashTag] | None = None
    #: 创建时间文本。
    ctime: str | None = None
    #: 更新时间文本。
    rtime: str | None = None
    #: 来源。
    source: str | None = None
    #: 图片地址。
    picUrl: str | None = None
    #: 短标题或短摘要。
    short: str | None = None
    #: 服务端性质标记。
    nature: str | None = None
    #: 重要性标记。
    import_: str | None = field(default=None, metadata={"json": "import"})
    #: 地域信息。
    lbs: list[NewsFlashLocation] | None = None
    #: 阅读数文本。
    readAmount: str | None = None
    #: 分享数文本。
    shareAmount: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class NewsFlashLocation(QuoteRecord):
    "表示快讯地域信息。"

    #: 省份。
    province: str | None = None
    #: 城市。
    city: str | None = None
    #: 区县。
    area: str | None = None
    #: 详细地域文本。
    detail: str | None = None
    #: 五级地域文本。
    level5: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class NewsFlashSecurity(QuoteRecord):
    "一条快讯关联的标准证券。"

    #: 可直接传给下游证券范围方法。
    ths_code: str
    #: 可用时的上游展示名称。
    name: str | None = None
    #: 保留供核对使用的原始市场 ID 或文本。
    source_market: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class NewsFlashTag(QuoteRecord):
    "表示快讯标签详情。"

    #: 标签 ID。
    id: str | None = None
    #: 标签名称。
    name: str | None = None
    #: 标签分数文本。
    score: str | None = None
    #: 标签类型。
    type: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class NewsFlashesResult(QuoteRecord):
    "表示 7x24 快讯接口结果。"

    #: 本次响应使用的标准化遍历策略。
    traversal: str | None = None
    #: 实际请求 URL。
    source_url: str | None = None
    #: 服务端状态码。
    code: str | None = None
    #: 服务端状态描述。
    msg: str | None = None
    #: 服务端时间文本。
    time: str | None = None
    #: 快讯条目列表。
    items: list[NewsFlashItem] | None
    #: 服务端返回的筛选项列表。
    filters: list[NewsFlashFilter] | None
    #: 服务端总数文本。
    total: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class NewsItem(QuoteRecord):
    "表示新闻列表中的一条资讯。"

    #: 资讯 ID。
    item_id: str | None = None
    #: 服务端时间文本。
    time: str | None = None
    #: 标题。
    title: str | None = None
    #: 资讯详情地址。
    url: str | None = None
    #: 摘要。
    abstract: str | None = None
    #: 服务端分类类型。
    type: str | None = None
    #: 上游提供时的标准化发布时间。
    published_at: str | None = None
    #: 可用时的发布来源。
    source: str | None = None
    #: 包含关联的标准证券身份，包括请求范围内的证券。
    securities: list[str] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class NewsResult(QuoteRecord):
    "表示新闻列表查询结果。"

    #: 请求资讯类型。
    info_type: int | None = None
    #: 实际请求 URL。
    source_url: str | None = None
    #: 服务端状态码。
    status_code: int
    #: 服务端状态描述。
    status_message: str | None = None
    #: 下一页或当前页游标。
    offset: str | None = None
    #: 新闻条目列表。
    items: list[NewsItem] | None
    #: 请求证券代码。空字符串表示未限定证券。
    ths_code: str | None = None
    #: 未提供单只 THSCode 时的请求市场范围。
    market: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class OptionGreeksRow(QuoteRecord):
    "表示一只期权的希腊值、波动率和杠杆指标结果。"

    #: 标准期权身份，可传给下游行情方法。
    ths_code: str
    #: 隐含波动率字段。
    implied_volatility: float | None = None
    #: 历史波动率字段。
    history_volatility: float | None = None
    #: 实际杠杆比率字段。
    real_lever_ratio: float | None = None
    #: 理论价格字段。
    theory_price: float | None = None
    #: 期权 Delta。
    delta: float | None = None
    #: 期权 Gamma。
    gamma: float | None = None
    #: 期权 Rho。
    rho: float | None = None
    #: 期权 Theta。
    theta: float | None = None
    #: 期权 Vega。
    vega: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class OptionQuote(QuoteRecord):
    "期权表的一行行情。"

    #: 含市场前缀的证券或合约身份。
    ths_code: str
    #: 行权价，单位沿用合约报价。
    strike: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 相对昨结的涨幅百分比。
    settlement_change_percent: float | None = None
    #: 表格买价，单位与现价相同。
    bid_price: float | None = None
    #: 表格卖价，单位与现价相同。
    ask_price: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 持仓量，单位沿用合约协议。
    open_interest: float | None = None
    #: 日增仓，单位与持仓量相同。
    daily_open_interest_change: float | None = None
    #: 合约名称，缺失时为空。
    name: str | None = None
    #: 认购认沽标志，C 表示认购，P 表示认沽，None 表示未返回。
    call_put: str | None = None
    #: 行情字段 284 返回的合约到期日原始数值。上游未返回时缺列。
    expiration_date: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class OverseasStockQuote(QuoteRecord):
    "美股和英股表的证券行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，按市场报价单位返回。
    price: float | None = None
    #: 涨跌额，单位与现价相同。
    change: float | None = None
    #: 开盘价。
    open: float | None = None
    #: 昨收价。
    previous_close: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 累计成交量，单位沿用市场协议。
    volume: float | None = None
    #: 总市值，使用市场计价货币。
    market_capitalization: float | None = None
    #: 每股收益，使用市场计价货币。
    earnings_per_share: float | None = None
    #: 以滚动十二个月盈利计算的市盈率。
    price_earnings_ttm: float | None = None
    #: 市净率。
    price_book: float | None = None
    #: 该市场表格的净利润，币种及报告口径沿用服务端。
    net_profit: float | None = None
    #: 每股净资产，使用市场计价货币。
    net_asset_per_share: float | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 买一量，单位沿用市场协议。
    bid_volume: float | None = None
    #: 买一价，单位与现价相同。
    bid_price: float | None = None
    #: 现量，单位沿用市场协议。
    current_volume: float | None = None
    #: 卖一价，单位与现价相同。
    ask_price: float | None = None
    #: 卖一量，单位沿用市场协议。
    ask_volume: float | None = None
    #: 52 周最高价。
    fifty_two_week_high: float | None = None
    #: 52 周最低价。
    fifty_two_week_low: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PerformanceContributionItem(QuoteRecord):
    "表示区间表现贡献度查询的常用结构化行。"

    #: 证券代码字段，服务端未返回时为空。
    code: str | None = None
    #: 证券名称字段，服务端未返回时为空。
    name: str | None = None
    #: 所属行业字段，服务端未返回时为空。
    industry: str | None = None
    #: 区间贡献度字段 2708。
    contribution: float | None = None
    #: 中小板指数贡献度字段 2649。
    zxb_contribution: float | None = None
    #: 创业板指数贡献度字段 2650。
    cyb_contribution: float | None = None
    #: 全天贡献度字段 592544。
    all_day_contribution: float | None = None
    #: 涨跌幅字段 199112。
    rise_percentage: float | None = None
    #: 板块涨跌幅字段 2709。
    section_rise_percentage: float | None = None
    #: 成交量字段 13。
    volume: float | None = None
    #: 板块成交量字段 2710。
    section_volume: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PopularityRankInfo(QuoteRecord):
    "表示个股人气排名信息。"

    #: 当前人气排名。
    rank: int | None = None
    #: 参与排名的总数量。
    rank_amount: int | None = None
    #: 排名变化值。
    rank_change: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PopularityRankResult(QuoteRecord):
    "表示个股人气排名查询结果。"

    #: 实际请求 URL。
    source_url: str | None = None
    #: 上游状态码。
    status_code: int
    #: 上游状态说明。
    status_message: str | None = None
    #: 请求证券的标准身份。
    ths_code: str
    #: 本次排名使用的对比指数。
    benchmark: Index
    #: 人气排名信息。
    rank_info: PopularityRankInfo


@dataclass(frozen=True, slots=True, kw_only=True)
class PopularityRankTopItem(QuoteRecord):
    "表示人气排名 Top 列表的一项。"

    #: 当前排名。
    rank: int | None = None
    #: 排名变化值，None 表示上游未返回。
    rank_change: int | None = None
    #: 排名证券的标准身份。
    ths_code: str


@dataclass(frozen=True, slots=True, kw_only=True)
class PopularityRankTopResult(QuoteRecord):
    "表示人气排名 Top 列表查询结果。"

    #: 实际请求 URL。
    source_url: str | None = None
    #: 上游状态码。
    status_code: int
    #: 上游状态说明。
    status_message: str | None = None
    #: Top 排名类型。
    type: int | None = None
    #: 本次榜单使用的对比指数。
    benchmark: Index
    #: 排名列表。
    items: list[PopularityRankTopItem] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PriceLimitEvent(QuoteRecord):
    "表示一条带分类的涨跌停历史事件日期。"

    #: 事件类型。
    type: str
    #: 服务端响应体中的日期数组字段名。
    source_field: str | None = None
    #: 事件时间戳。
    timestamp: int | None = None
    #: 事件日期，格式为 YYYY-MM-DD。
    date: str | None = None
    #: 解析后的事件日期。
    date_at: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class PriceLimitEventsResult(QuoteRecord):
    "表示涨跌停历史事件查询结果。"

    #: 实际请求 URL。
    source_url: str | None = None
    #: 上游状态码。
    status_code: int
    #: 上游状态说明。
    status_message: str | None = None
    #: 请求证券的标准身份。
    ths_code: str
    #: 实际查询起始年份。
    start_year: int | None = None
    #: 实际查询结束年份。
    end_year: int | None = None
    #: 涨停事件列表。
    limit_up: list[PriceLimitEvent] | None
    #: 跌停事件列表。
    limit_down: list[PriceLimitEvent] | None
    #: 炸板事件列表。
    bomb_board: list[PriceLimitEvent] | None
    #: 撬板事件列表。
    up_warp_board: list[PriceLimitEvent] | None
    #: 按日期和类型排序后的全量事件列表。
    events: list[PriceLimitEvent] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class PriceVolumeLevel(QuoteRecord):
    "表示 TCP id=10 分价成交统计中的一档价格。"

    #: 该价格档所属证券的标准身份。
    ths_code: str
    #: 服务端返回的时间字段。某些市场或 datatype 组合不返回该字段。
    time: int | None = None
    #: 价格档位。某些 datatype 组合不返回该字段。
    price: float | None = None
    #: 该价格档累计成交量。
    volume: float | None
    #: 外盘成交量。
    out_volume: float | None = None
    #: 内盘成交量，缺列时仅以有效的成交量减外盘量补齐。
    in_volume: float | None = None
    #: 该价格档交易笔数。
    transaction_count: float | None = None
    #: 外盘量占总成交量的百分比，缺少有效输入、成交量为零或计算溢出时缺列。
    out_volume_rate: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class QuoteOrderBook(QuoteRecord):
    "OrderBooks 返回的标准化结果。"

    #: 标识返回盘口所属的证券。
    ths_code: str
    #: 本次请求使用的盘口深度标记，例如 5 表示最优五档买卖盘。
    depth: str
    #: 按价格从高到低排序。
    bids: list[BookLevel] | None
    #: 按价格从低到高排序。
    asks: list[BookLevel] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class QuoteSnapshot(QuoteRecord):
    "一只证券最近的基础行情快照。"

    #: 可继续用于行情、盘口和订阅的标准证券身份。
    ths_code: str
    #: 服务端返回的证券名称。
    name: str | None = None
    #: 最近价格。停牌或非交易时段可能为上次成交价格。
    price: float | None
    #: 上一交易日收盘价。
    previous_close: float | None = None
    #: 当日开盘价。
    open: float | None = None
    #: 当日最高价。
    high: float | None = None
    #: 当日最低价。
    low: float | None = None
    #: 累计成交量，保留所属市场的协议单位。
    volume: float | None = None
    #: 累计成交额，使用所属市场的计价货币。
    turnover: float | None = None
    #: 由现价和有效昨收计算。1 表示上涨 1%。
    change_percent: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class RealtimeSignalSecurity(QuoteRecord):
    "实时信号查询返回的一只标准证券。"

    #: 可直接传给下游行情和财务方法。
    ths_code: str
    #: 以稳定的名称和值形式保留服务端额外计算结果。
    fields: list[RealtimeStatsCell] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class RealtimeStatsCell(QuoteRecord):
    "表示实时统计动态结果中的一个字段值。"

    #: 协议字段名。
    name: str
    #: 字段值。
    value: Any = None


@dataclass(frozen=True, slots=True, kw_only=True)
class RealtimeStatsResult(QuoteRecord):
    "表示实时统计计算或实时统计排序的结构化结果。"

    #: 本次计算或排序覆盖的标准化市场。
    markets: list[str] | None = None
    #: 统计计算请求指标。
    metrics: list[int] | None = None
    #: 排序返回指标。
    return_metrics: list[int] | None = None
    #: 排序指标。
    sort_by: int | None = None
    #: 排序方向。
    sort_dir: str | None = None
    #: 排序起始位置。
    sort_begin: int | None = None
    #: 排序返回数量。
    sort_count: int | None = None
    #: 动态字段行。
    rows: list[RealtimeStatsRow] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class RealtimeStatsRow(QuoteRecord):
    "表示实时统计动态结果中的一行。"

    #: 该统计行表示的标准证券身份。
    ths_code: str
    #: 按字段名排序后的字段值。
    cells: list[RealtimeStatsCell] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class RecentIPOStockQuote(QuoteRecord):
    "对应精选策略“次新股”的桌面表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，单位为人民币元。
    price: float | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 北京时间的上市日期，格式 YYYYMMDD。上游缺列时为 None。
    listing_date: str | None = None
    #: 上游上市板块名称。上游缺列时为 None。
    listing_board: str | None = None
    #: 问财“开板天数”列，以交易日计。
    opened_limit_days: int | None = None
    #: 问财“封板天数”列，以交易日计。
    limit_up_days: int | None = None
    #: 行情主力净流入金额，单位为人民币元。
    main_force_net_inflow: float | None = None
    #: 主力净量，保留桌面百分比口径。
    main_force_net_volume: float | None = None
    #: 问财成交额，单位为人民币元。
    turnover: float | None = None
    #: 问财最新主力资金流向，单位为人民币元。
    main_fund_flow: float | None = None
    #: 最新 A 股流通市值，单位为人民币元。问财缺列时使用行情快照。
    float_market_capitalization: float | None = None
    #: 主力资金流向除以流通市值的比值，0.01 表示 1%。
    main_fund_flow_to_float_value: float | None = None
    #: 流通股本，单位为股。
    float_shares: float | None = None
    #: 所属行业。上游缺列时为 None。
    industry: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class RecentResumptionStockQuote(QuoteRecord):
    "对应“近日复牌”的桌面表头。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，单位为人民币元。
    price: float | None = None
    #: 最近一次复牌日期，采用北京时间的 YYYYMMDD。上游缺列时为 None。
    resumption_date: str | None = None
    #: 问财近半年停牌原因。上游缺列时为 None。
    suspension_reason: str | None = None
    #: 上次停牌日期，采用北京时间的 YYYYMMDD。上游缺列时为 None。
    suspension_date: str | None = None
    #: 所属行业。上游缺列时为 None。
    industry: str | None = None
    #: 流通股本，单位为股。
    float_shares: float | None = None
    #: 流通市值，单位为人民币元。
    float_market_capitalization: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class RelatedSecurityPerformance(QuoteRecord):
    "表示关系查询返回的一只证券及其实时涨跌幅。"

    #: 可直接传给行情、财务、资讯和分析方法的标准证券身份。
    ths_code: str
    #: 涨跌幅百分比。
    change_rate: float | None


@dataclass(frozen=True, slots=True, kw_only=True)
class ResearchReport(QuoteRecord):
    "表示一条标准化证券研报。"

    #: 研报 ID。
    item_id: str | None = None
    #: 发布时间文本。
    time: str | None = None
    #: 可解析时的标准化发布时间。
    published_at: str | None = None
    #: 研报标题。
    title: str | None = None
    #: 研报详情地址。
    url: str | None = None
    #: 研报摘要。
    abstract: str | None = None
    #: 发布机构。
    org: str | None = None
    #: 研究员。
    researcher: str | None = None
    #: 服务端返回的研究员/机构标签。
    honor: str | None = None
    #: 评级。
    rating: str | None = None
    #: 评级变化。
    rating_change: str | None = None
    #: EPS 预测文本。
    eps: str | None = None
    #: 目标价或价格相关文本。
    price: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ResearchReportsResult(QuoteRecord):
    "保留请求证券和分页游标。"

    #: 请求中的标准证券身份。
    ths_code: str
    #: 实际请求 URL。
    source_url: str | None = None
    #: 服务端状态码。
    status_code: int
    #: 服务端状态描述。
    status_message: str | None = None
    #: 下一页或当前页游标。
    offset: str | None = None
    #: 研报条目列表。
    items: list[ResearchReport] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class ResolvedSecurity(QuoteRecord):
    "表示证券代码补全的一条匹配结果。"

    #: 可直接传给下游 Client 方法的标准证券身份。
    ths_code: str
    #: 市场前缀与短代码拼接后的完整代码。
    full_code: str
    #: 证券简称。
    name: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ResolvedWencaiSecuritiesResult(QuoteRecord):
    "表示从文本中解析出的标准证券。"

    #: 本次解析语句。
    query: str | None = None
    #: 实际请求 URL。
    source_url: str | None = None
    #: 问财返回错误码。
    errorcode: str | None = None
    #: 问财返回错误说明。
    errormsg: str | None = None
    #: 解析得到的证券列表。
    items: list[WencaiSecurityMatch] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class SecuritiesResult(QuoteRecord):
    "市场、板块、关联和自定义证券列表共用的分页结果。"

    #: 按市场枚举时的请求市场。板块、关联及自定义列表为空。
    market: str | None = None
    #: 本次请求使用的排序起始位置。
    sort_begin: int | None = None
    #: 本次请求使用的返回数量。
    sort_count: int | None = None
    #: 本次请求使用的排序字段 ID。
    sort_id: str | None = None
    #: 本次请求使用的排序方向。
    sort_order: str | None = None
    #: 服务端总数，服务端未提供时为 -1。
    total_count: int | None = None
    #: 按服务端排序返回的证券列表。
    securities: list[SecurityItem] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SecurityCandidate(QuoteRecord):
    "表示证券候选搜索返回的一条结构化结果。"

    #: 可直接传给行情、行业、资讯和分析方法的完整代码。功能入口等非证券项为空。
    ths_code: str
    #: 市场前缀与证券代码拼接后的完整代码。
    full_code: str
    #: 证券名称。
    name: str
    #: 服务端返回的展示代码。
    code_display: str | None = None
    #: 市场代码。功能入口显示为“功能”。
    market_display: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SecurityItem(QuoteRecord):
    "表示市场、板块或关联列表中的一只证券。"

    #: 可直接传给行情、行业、资讯和分析方法的标准证券身份。
    ths_code: str
    #: 市场前缀与短代码拼接后的完整代码。
    full_code: str
    #: 成分名称。
    name: str


@dataclass(frozen=True, slots=True, kw_only=True)
class SecurityNewsItem(QuoteRecord):
    "证券时间线中的一条标准化标记或事件。"

    #: 关联的标准证券身份。
    ths_code: str
    #: 资讯时间戳。
    time: int
    #: Time 转换后的时间。
    time_at: str
    #: 资讯标题。
    title: str | None = None
    #: 资讯链接。
    url: str | None = None
    #: 资讯 ID。
    id: str | None = None
    #: 为诊断保留的上游原始证券键。
    source_code: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class SecurityNewsItemsResult(QuoteRecord):
    "即使上游未返回条目也会保留查询上下文。"

    #: 请求中的标准证券身份。
    ths_code: str
    #: 标识所选历史或实时资源。
    timeline: str | None = None
    #: 包含标准化标记或事件。
    items: list[SecurityNewsItem] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class ShortTermEvent(QuoteRecord):
    "表示短线精灵或股市异动的一条事件记录。"

    #: 异动发生时间，JSON 使用包含时区的 RFC 3339 格式。
    time: str | None = None
    #: V3 协议返回的微秒级 Unix 时间戳。
    timestamp_micros: int | None = None
    #: 可直接传给行情、资讯和分析方法的标准证券身份。
    ths_code: str
    #: 证券名称。
    name: str | None = None
    #: 事件价格或服务端返回的辅助数值，具体含义取决于异动类型。
    price: float | None = None
    #: 事件主数值。V3 数据来自 transaction_amount。
    #: 不同事件类型下可能表示手数、金额、涨跌幅、倍数或净流入。
    number: float | None = None
    #: 事件第三个数值。V3 数据来自 transaction_count，具体含义取决于异动类型。
    gains: float | None = None
    #: V3 字段 64 返回的事件状态值。
    status: int | None = None
    #: 异动相关成交量。
    volume: float | None = None
    #: 异动相关成交额。
    turnover: float | None = None
    #: 协议返回的异动类型编号。
    event_type: int | None = None
    #: 异动类型名称。
    event_name: str | None = None
    #: 协议返回的异动描述。
    description: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class ShortTermHighlightsResult(QuoteRecord):
    "表示个股短期亮点、主营、概念和热度摘要。"

    #: 实际请求 URL。
    source_url: str | None = None
    #: 请求证券的标准身份。
    ths_code: str
    #: 上游状态码。
    status_code: str | None = None
    #: 上游状态说明。
    status_message: str | None = None
    #: 公司短期亮点。
    company_highlights: str | None = None
    #: 主营业务说明。
    main_business: str | None = None
    #: 最赚钱业务说明。
    most_profitable_business: str | None = None
    #: 关联概念列表。当前上游只返回名称，可继续用 ResolveBlock 补全板块 ID。
    concepts: list[Concept] | None = None
    #: 实际控制人信息。
    controller: str | None = None
    #: 地域信息。
    region: str | None = None
    #: 热度排名信息。
    hot_rank: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class StockPattern(QuoteRecord):
    "形态选股目录中的一项。"

    #: StockPatternQuotes 使用的形态编号。
    id: int
    #: 问财侧的策略编号，服务未提供时为 0。
    wencai_strategy_id: int | None = None
    #: 形态名称，例如“黄金坑”。
    name: str
    #: 上游形态分类，例如“短线形态”。
    category: str | None = None
    #: 桌面显示的形态分析说明。
    summary: str | None = None
    #: 上游形态示意图地址。
    image_url: str | None = None
    #: 形态目录返回的使用人数。
    user_count: int


@dataclass(frozen=True, slots=True, kw_only=True)
class StockPatternQuote(QuoteRecord):
    "对应“形态选股”的一行。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，单位为人民币元。
    price: float | None = None
    #: 桌面的相似周期，格式 YYYYMMDD~YYYYMMDD，日期按北京时间取值。缺少一端时为空。
    similar_period: str | None = None
    #: 相似周期起始交易日，格式 YYYYMMDD。上游缺列时为空。
    similar_start_date: str | None = None
    #: 相似周期结束交易日，格式 YYYYMMDD。上游缺列时为空。
    similar_end_date: str | None = None
    #: 形态匹配的交易日，格式 YYYYMMDD。上游缺列时为空。
    trade_date: str | None = None
    #: 涨速百分比。
    rise_speed: float | None = None
    #: 相对昨收的涨跌额，单位为人民币元。
    change: float | None = None
    #: 主力净量，保留桌面百分比口径。
    main_force_net_volume: float | None = None
    #: 主力净流入，单位为人民币元。
    main_force_net_inflow: float | None = None
    #: 换手率百分比。
    turnover_rate: float | None = None
    #: 委比百分比。
    order_ratio: float | None = None
    #: 当前成交量相对同期基准的量比。
    volume_ratio: float | None = None
    #: 现量，单位为股。
    current_volume: float | None = None
    #: 当日累计成交量，单位为股。
    volume: float | None = None
    #: 当日累计成交额，单位为人民币元。
    turnover: float | None = None
    #: 动态市盈率倍数。
    dynamic_price_earnings: float | None = None
    #: 流通市值，单位为人民币元。
    float_market_capitalization: float | None = None
    #: 总市值，单位为人民币元。
    market_capitalization: float | None = None
    #: 流通股本，单位为股。
    float_shares: float | None = None
    #: 总股本，单位为股。
    total_shares: float | None = None
    #: 买一价，单位为人民币元。
    bid_price: float | None = None
    #: 卖一价，单位为人民币元。
    ask_price: float | None = None
    #: 上一交易日收盘价，单位为人民币元。
    previous_close: float | None = None
    #: 当日最高价，单位为人民币元。
    high: float | None = None
    #: 当日最低价，单位为人民币元。
    low: float | None = None
    #: 当日振幅百分比。
    amplitude: float | None = None
    #: 开盘涨幅百分比。
    opening_change_percent: float | None = None
    #: 5 日涨幅百分比。
    five_day_change_percent: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class StockRealtimeSnapshot(QuoteRecord):
    "表示同花顺沪深 A 股表格的一行实时快照。"

    #: 证券的标准同花顺代码。
    ths_code: str
    #: 不含市场前缀的证券代码。
    code: str
    #: 证券名称。
    name: str
    #: 涨幅百分比，单位为百分比。
    change_percent: float | None
    #: 最新价。
    price: float | None
    #: 涨速百分比，采用服务端字段口径。
    rise_speed: float | None
    #: 涨跌额。
    change: float | None
    #: 主力净量，单位和缩放沿用服务端。
    main_force_net_volume: float | None
    #: 主力净流入金额，币种和缩放沿用服务端。
    main_force_net_inflow: float | None
    #: 服务端返回的所属行业名称。
    industry: str
    #: 换手率百分比。
    turnover_rate: float | None
    #: 服务端股票分类标记的原始类型和值。
    classification_flag: Any = None
    #: 委比百分比。
    order_ratio: float | None
    #: 量比。
    volume_ratio: float | None
    #: 现量，单位沿用服务端口径。
    current_volume: float | None
    #: 累计成交量，单位沿用服务端口径。
    volume: float | None
    #: 累计成交额，币种和缩放沿用服务端。
    turnover: float | None
    #: 市盈率 TTM。
    price_earnings_ttm: float | None
    #: 流通市值，币种和缩放沿用服务端。
    float_market_capitalization: float | None
    #: 总市值，币种和缩放沿用服务端。
    market_capitalization: float | None
    #: 流通股本，单位沿用服务端口径。
    float_shares: float | None
    #: 总股本，单位沿用服务端口径。
    total_shares: float | None
    #: 保留服务端返回的全部实时字段，包括尚未投影为具名字段的字段。
    fields: list[MarketRealtimeField] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class StockRealtimeSnapshotsResult(QuoteRecord):
    "沪深 A 股实时快照结果。"

    #: 请求证券中收到实时行情的 A 股快照。
    stocks: list[StockRealtimeSnapshot] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class StrategyRiskWarningCategory(QuoteRecord):
    "表示风险警示筛选标签及其股票数。"

    #: 可传给 StrategyRiskWarningQuotes 的筛选名称。
    reason: str
    #: 分类下的记录数。
    count: int


@dataclass(frozen=True, slots=True, kw_only=True)
class StrategyRiskWarningQuote(QuoteRecord):
    "对应精选策略“风险警示”的股票行。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 相对昨收的涨幅，1 表示上涨 1%。
    change_percent: float | None = None
    #: 现价，单位为人民币元。
    price: float | None = None
    #: 本次入池的警示原因。
    reason: str
    #: 上游给出的剩余回避天数，可为 0。
    remaining_avoidance_days: int
    #: 上游给出的回避周期天数。
    total_avoidance_days: int
    #: 加入风险池的北京时间，JSON 使用带时区偏移的 RFC3339。
    added_at: str


@dataclass(frozen=True, slots=True, kw_only=True)
class StrategyRiskWarningResult(QuoteRecord):
    "保存风险警示页的分类和本页行情。"

    #: 当前筛选条件下的股票行。
    rows: list[StrategyRiskWarningQuote] | None
    #: 当前分类的完整记录数。
    total: int
    #: 全部及各警示原因的记录数，保留桌面分类次序。
    categories: list[StrategyRiskWarningCategory] | None
    #: 表头“反馈”入口打开的链接。
    feedback_url: str


@dataclass(frozen=True, slots=True, kw_only=True)
class SuperOrderBookSnapshot(QuoteRecord):
    "表示超级盘口主明细和随附买卖档位。"

    #: 该快照关联的标准证券身份。
    ths_code: str
    #: 盘口快照时间，目前观测为 Unix 秒。
    time: int
    #: 当前成交价。
    price: float | None
    #: 累计成交量。
    volume: float | None
    #: 外盘量。
    outer_volume: float | None
    #: 当前成交量。
    cur_volume: float | None
    #: 成交额。
    turnover: float | None
    #: 成交方向/类型字段。
    deal_type: int
    #: 买侧档位。
    bids: list[BookLevel] | None
    #: 卖侧档位。
    asks: list[BookLevel] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class Tick(QuoteRecord):
    "表示逐笔成交记录。"

    #: 证券代码。
    code: str
    #: 服务端返回的成交时间。按绝对时间范围查询的普通 Tick 目前观测为 Unix 秒。
    time: int
    #: 成交价格。
    price: float | None
    #: 成交量。
    volume: float | None
    #: 买卖方向或成交类型标记。
    deal_type: int
    #: 该价位或该批次的成交笔数。
    transaction_count: float | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class TradingTimeline(QuoteRecord):
    "表示 TCP id=209 返回的交易时间轴信息。"

    #: 请求证券的标准身份。
    ths_code: str
    #: 交易日，通常为 YYYYMMDD。
    trade_date: int | None = None
    #: 市场时区偏移字段。
    market_timezone: int | None = None
    #: 夏令时标记。
    daylight: int | None = None
    #: 表示是否使用新分钟线时间轴。
    new_minute: bool | None = None
    #: 集合竞价或交易时间点列表。
    auction_times: list[int] | None = None
    #: 时间索引列表。
    time_indexes: list[int] | None = None
    #: AuctionTimes 与 TimeIndexes 合并后的同序号条目。
    items: list[TradingTimelinePoint] | None = None
    #: 服务端时间轴文本。
    source_text: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class TradingTimelinePoint(QuoteRecord):
    "表示 TradingTimeline 中 timeindex 与 auctiontime 的同序号条目。"

    #: 条目序号。
    index: int
    #: 交易日，通常为 YYYYMMDD。
    trade_date: int | None = None
    #: 优先展示的时间点。
    time: int | None = None
    #: auctiontime 协议值。
    auction_time: int | None = None
    #: timeindex 协议值。
    time_index: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class UKStocksResult(QuoteRecord):
    "英股列表。"

    #: 列表分页和市场上下文。
    metadata: GlobalMarketTableMetadata
    #: 返回的英股证券。
    stocks: list[SecurityItem] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class USIndustryCategory(QuoteRecord):
    "表示美股行业栏中的一个可查询行业。"

    #: 左侧栏的一级分类名称。
    group: str
    #: 行业名称。
    name: str
    #: 该行业对应的服务端板块身份。
    block: Block


@dataclass(frozen=True, slots=True, kw_only=True)
class USIndustryStocksResult(QuoteRecord):
    "指定美股行业的证券成分。"

    #: 本次查询的行业身份。
    industry: USIndustryCategory
    #: 列表分页和板块上下文。
    metadata: GlobalMarketTableMetadata
    #: 返回的行业成分证券。
    stocks: list[SecurityItem] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class USStocksResult(QuoteRecord):
    "美股列表。"

    #: 列表分页和板块上下文。
    metadata: GlobalMarketTableMetadata
    #: 返回的美股证券。
    stocks: list[SecurityItem] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class UpcomingIPOQuote(QuoteRecord):
    "未上市新股表的一行行情。"

    #: 含四位市场前缀的证券身份。
    ths_code: str
    #: 行情协议返回的证券短代码，保留前导零和交易所编码。
    code: str
    #: 证券名称，服务端未返回时为空。
    name: str
    #: 申购代码，保留前导零。
    subscription_code: str | None = None
    #: 问财返回的申购日历日期原文，无时区换算。
    subscription_date: str | None = None
    #: 问财返回的中签公布日历日期原文，无时区换算。
    allotment_date: str | None = None
    #: 发行总股数，单位为股。
    issue_shares: float | None = None
    #: 网上发行数量，单位为股。
    online_issue_shares: float | None = None
    #: 顶格申购需配市值，单位为元。
    required_market_value: float | None = None
    #: 申购限额，保留桌面“万股”列所用的字段 672 原值。
    subscription_limit: float | None = None
    #: 发行市盈率。
    issue_price_earnings: float | None = None
    #: 中签率百分比。
    allotment_rate: float | None = None
    #: 板块服务返回的所属行业名称。
    industry: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WatchlistGroup(QuoteRecord):
    "当前账号自选列表中的一个自定义分组。"

    #: 账号自选分组 ID。
    id: int
    #: 云端分组名称。
    name: str
    #: 服务端保留的分组扩展名称字段。
    source_name: str | None = None
    #: 该分组包含的证券列表。
    securities: list[str] | None
    #: 该分组的服务端版本号。
    version: int


@dataclass(frozen=True, slots=True, kw_only=True)
class WatchlistGroups(QuoteRecord):
    "当前账号自选分组及其排序的完整快照。"

    #: 分组快照的整体版本号。
    version: int
    #: 分组排序的服务端版本号。
    group_order_version: int
    #: 服务端保存的分组展示顺序。
    group_order: list[int] | None
    #: 按分组 ID 索引的自选分组实体。
    groups: dict[int, WatchlistGroup | None] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class WatchlistSnapshot(QuoteRecord):
    "当前账号自选证券的读取快照。"

    #: 服务端返回的业务状态码。
    status_code: int
    #: 服务端返回的业务状态说明。
    status_message: str
    #: 当前账号保存的自选证券列表。
    securities: list[str] | None
    #: 服务端记录的最近修改时间文本。
    modified_at: str | None = None
    #: 后续覆盖写入时需要携带的自选列表版本号。
    version: int | None = None
    #: 服务端返回的自选证券数量。
    count: int | None = None
    #: 服务端自选列表合并状态。
    merge_status: int | None = None
    #: 服务端返回的自选列表提醒文本。
    alert: str | None = None
    #: 服务端 selfstock 编码文本，供存储形态对照使用。
    source_securities: str | None = None
    #: 服务端置顶自选证券编码文本。
    source_pinned_securities: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WatchlistUpdate(QuoteRecord):
    "写入账号自选证券后的当前状态。"

    #: 服务端返回的业务状态码。
    status_code: int
    #: 服务端返回的业务状态说明。
    status_message: str
    #: 写入后服务端返回的当前自选证券列表。
    securities: list[str] | None
    #: 服务端记录的最近修改时间文本。
    modified_at: str | None = None
    #: 写入后的自选列表版本号。
    version: int | None = None
    #: 写入后的自选证券数量。
    count: int | None = None
    #: 写入后服务端返回的 selfstock 编码文本。
    source_securities: str | None = None
    #: 写入后服务端返回的置顶自选证券编码文本。
    source_pinned_securities: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiBlockRankingResult(QuoteRecord):
    "表示一个板块按问财字段排序后的分页结果。"

    #: 本次排序使用的标准板块身份。
    block: Block
    #: 本次排序使用的问财动态字段定义。
    field: WencaiField
    #: 本页在排序结果中的零基偏移。
    offset: int
    #: 本页请求的最大返回数量。
    limit: int
    #: 归一化后的升序或降序方向。
    sort_order: str
    #: 服务端返回的结果列元数据。
    columns: list[WencaiRealtimeColumn] | None = None
    #: 当前页的动态字段结果行。
    items: list[WencaiRow] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiCell(QuoteRecord):
    "表示问财动态表格中的一个字段值。"

    #: 字段名。
    name: str
    #: 问财返回的字段类型。
    type: str | None = None
    #: 字段 keyindex。
    key_index: int | None = None
    #: 字段时间戳。
    timestamp: str | None = None
    #: 表示该字段未命中缓存。
    not_cached: bool | None = None
    #: 字段值，已按问财类型做基础转换。
    value: Any = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiField(QuoteRecord):
    "表示问财字段提示或表达式字段元数据。"

    #: 字段所属查询分组。
    query_group: str | None = None
    #: 服务端查询使用的完整字段文本。
    query_key: str
    #: 协议字段名。
    index_name: str
    #: 展示字段名。
    show_name: str
    #: 可选展示别名。
    display_name: str | None = None
    #: 字段快照时间戳。
    timestamp: str
    #: 字段 keyindex。
    index: int
    #: 字段单位。
    unit: str | None = None
    #: 字段类型。
    type: str | None = None
    #: 表示字段是否带溯源标记。
    tracesource_flag: bool | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiHotBlock(QuoteRecord):
    "表示一个带问财热度元数据的问财板块源条目。"

    #: 问财服务使用的专用板块代码。
    code: str | None = None
    #: 问财返回的板块名称。
    name: str | None = None
    #: 排序序号。
    order: int | None = None
    #: 涨跌幅或热度比例文本。
    rate: str | None = None
    #: 服务端标签。
    tag: str | None = None
    #: 问财返回的板块市场编号。
    market_id: int | None = None
    #: 热榜排名变化。
    hot_rank_chg: int | None = None
    #: 热度标签。
    hot_tag: str | None = None
    #: 上游能够归一化时得到的关联 ETF 完整代码。空值表示未提供。
    etf: str | None = None
    #: 关联 ETF 展示名称。
    etf_name: str | None = None
    #: 问财返回的关联 ETF 产品代码。
    etf_product_id: str | None = None
    #: 问财返回的关联 ETF 市场编号。
    etf_market_id: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiHotBlocksResult(QuoteRecord):
    "表示问财热门板块结果。"

    #: 实际请求 URL。
    source_url: str | None = None
    #: 热门板块类别。
    kind: str
    #: 服务端状态码。
    status_code: int
    #: 服务端状态描述。
    status_message: str | None = None
    #: 服务端 success 标记。
    success: str | None = None
    #: 问财返回的热门板块条目列表。
    items: list[WencaiHotBlock] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiInformationItem(QuoteRecord):
    "表示一条问财资讯。"

    #: 资讯 ID。
    id: str | None = None
    #: 资讯标题。
    title: str | None = None
    #: 资讯摘要。
    summary: str | None = None
    #: 资讯链接。
    url: str | None = None
    #: 资讯来源。
    source: str | None = None
    #: 作者。
    author: str | None = None
    #: 服务端时间文本。
    time: str | None = None
    #: 解析后的时间。
    time_at: str | None = None
    #: 资讯类型。
    kind: str | None = None
    #: 关联证券代码。
    code: str | None = None
    #: 关联证券市场。
    market: str | None = None
    #: 关联证券列表。
    securities: list[WencaiInformationSecurity] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiInformationSecurity(QuoteRecord):
    "表示问财资讯关联证券。"

    #: 证券代码。
    code: str | None = None
    #: 证券市场。
    market: str | None = None
    #: 证券名称。
    name: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiNLPColumn(QuoteRecord):
    "表示问财自然语言结果的一列。"

    #: 结果行键值表中的原始键，可能包含日期或统计区间。
    key: str
    #: 问财返回的指标名称，同名列可能对应不同日期。
    index_name: str
    #: 服务端声明的值类型，未提供时为空。
    type: str | None = None
    #: 服务端标注的单位，未提供时为空。
    unit: str | None = None
    #: 服务端原样返回的时间标识，日期列可为 YYYYMMDD，未提供时为空。
    timestamp: str | None = None
    #: 固定列的服务端标识，例如证券代码列的 code，未提供时为空。
    label: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiNLPResult(QuoteRecord):
    "表示问财股票领域的列定义和结果行。"

    #: 本次查询的问句。
    query: str
    #: 上游返回的条件描述，未提供时为空。
    condition: str | None = None
    #: 问财业务状态码，未提供时为空。
    status_code: str | None = None
    #: 问财业务状态说明，未提供时为空。
    status_message: str | None = None
    #: 上游报告的记录数，单位为行。
    row_count: int
    #: 上游报告的证券数，单位为只。
    code_count: int
    #: 按服务端顺序排列的列定义。
    columns: list[WencaiNLPColumn] | None
    #: 服务端本次返回的行，无匹配时为空切片。
    rows: list[WencaiNLPRow] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiNLPRow(QuoteRecord):
    "表示问财自然语言结果的一行。"

    #: 由原始股票代码解析出的身份，无可识别代码时为空。
    #: 沪深京交易所后缀采用常用 A 股市场前缀。问财的证券识别结果可提供原始市场编号。
    ths_code: str | None = None
    #: 按原始列键保存上游 JSON 值，保留数字和字符串的类型。
    #: 指标名唯一且与原始键无冲突时，也可按指标名取值。
    values: dict[str, Any] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiQueryResult(QuoteRecord):
    "汇总问财提示、证券池和明细行。"

    #: 本次查询条件。
    query: str
    #: 问财字段定义，可继续传给 QueryWencaiRealtimeFields。
    fields: list[WencaiField] | None
    #: 查询生成的标准证券集合。
    securities: list[WencaiSecurityMatch] | None
    #: 问财明细表格行。
    rows: list[WencaiRow] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiRealtimeColumn(QuoteRecord):
    "表示问财实时查询结果列。"

    #: 列名。
    name: str
    #: 列类型。
    type: str | None = None
    #: 列对应 keyindex。
    key_index: int | None = None
    #: 列对应时间戳。
    timestamp: str | None = None
    #: 表示该列未命中缓存。
    not_cached: bool | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiRealtimeFieldsResult(QuoteRecord):
    "表示跨市场动态字段查询结果。"

    #: 请求中完成归一化的证券集合。
    securities: list[str] | None
    #: 请求使用的字段定义。
    fields: list[WencaiField] | None
    #: 结果列元数据。
    columns: list[WencaiRealtimeColumn] | None = None
    #: 结果行。
    rows: list[WencaiRow] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiRow(QuoteRecord):
    "表示问财动态表格中的一行。"

    #: 可直接传给后续行情、行业、板块和资讯方法的标准证券身份。
    ths_code: str
    #: 不带市场前缀的证券代码。当结果没有 code 列时为空。
    code: str | None = None
    #: code 列解析出的标准市场。
    market: str | None = None
    #: 标准市场前缀和证券代码拼接值。
    full_code: str | None = None
    #: 按列顺序排列的字段值。
    cells: list[WencaiCell] | None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiSecuritiesResult(QuoteRecord):
    "表示问财条件生成的标准证券集合。"

    #: 本次查询条件。
    query: str
    #: 实际限制的市场。空列表表示采用开放市场结果。
    markets: list[str] | None = None
    #: 问财返回状态码。
    status_code: str | None = None
    #: 问财返回状态说明。
    status_message: str | None = None
    #: 服务端报告的总数或上游原始列表的证券数，可能大于 Items 长度。
    total: int
    #: 可继续组合调用的证券列表。
    items: list[WencaiSecurityMatch] | None
    #: 保留行情通道返回的分块诊断信息。
    chunks_info: list[str] | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class WencaiSecurityMatch(QuoteRecord):
    "表示问财结果中的标准证券及上游诊断标识。"

    #: 可直接传给行情、行业、板块、资讯和订阅方法。
    ths_code: str
    #: 上游市场编号或四位市场标识。
    source_market_id: str | None = None
    #: 问财返回的原始证券键。
    source_key: str | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class YesterdayLimitUpPerformancePoint(QuoteRecord):
    "表示昨日涨停组合和上证指数的一个分时点。"

    #: 分时点的北京时间，JSON 使用带时区的 RFC3339 格式。
    time: str
    #: 昨涨停指数较昨收的涨幅，1.5 表示 1.5%。
    limit_up_change_percent: float | None
    #: 上证指数较昨收的涨幅，单位为百分比。该分钟缺数时为 None。
    shanghai_composite_change_percent: float | None = None


_WRITE_METHODS = frozenset({
    "add_watchlist_group_securities",
    "add_watchlist_securities",
    "clear_watchlist",
    "create_watchlist_group",
    "delete_watchlist_group",
    "remove_watchlist_group_securities",
    "remove_watchlist_securities",
    "rename_watchlist_group",
    "replace_watchlist_group_securities",
    "replace_watchlist_securities",
})

__all__ = [
    name for name, model in globals().items()
    if not name.startswith("_") and isinstance(model, type)
    and issubclass(model, QuoteRecord) and model.__module__ == __name__
]
