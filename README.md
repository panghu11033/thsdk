# THSDK

![USZA300033 近100个交易日日K线](./data/usza300033_daily_kline.svg)

THSDK 是面向 Python 的同步证券数据 SDK，覆盖股票、指数、基金、债券、外汇、期货与期权，以及板块、资讯、问财选股和账号自选管理。

当前版本只提供 同步查询与账号自选管理，不包含订阅、Level-2 或任意原始方法分发入口。

## 安装

```bash
python -m pip install --upgrade thsdk
```

`thsdk.print()` 在输出查询结果时使用 pandas。使用表格打印或运行示例时安装 pandas 扩展。

```bash
python -m pip install --upgrade 'thsdk[pandas]'
```


## 认证


| 登录方式 | 调用 | 说明 |
| --- | --- | --- |
| 自动登录 | `thsdk.auth()` | 调用本地或者内嵌临时账户 |
| 账号密码 | `thsdk.auth("username", "password")` | 使用传入的账号和密码登录 |
| 扫码登录 | `thsdk.auth_qrcode()` | 扫描登录授权无需账户密码 |

```python
import thsdk

thsdk.auth()
```

可复用会话保存在首次初始化时工作目录下的 `account.session`。请像对待密码一样保管会话文件。临时账号适用于体验和只读查询，数据权限与调用频率可能受限。

## 使用案例

### 行情查询

```python
import thsdk

thsdk.auth()

daily = thsdk.get_price("USHA600519", frequency="daily", count=20, fq="pre")
thsdk.print(daily, fields=["close", "volume"])

points = thsdk.intraday_data("USHA600519")
thsdk.print(points)

snapshots = thsdk.quote_snapshots(["USHA600519", "USZA300033"])
thsdk.print(snapshots)
```

证券标识使用四位市场前缀加短代码，例如沪市 A 股 `USHA600519`、深市 A 股 `USZA300033` 和美股 `UNQQAAPL`。拿到名称或短代码时，可以先调用 `search_symbols()` 或 `complete_ths_code()`。

查询返回 dataclass、模型列表或 `None`。可以通过属性读取模型字段，或用 `to_dict()` 转为字典。模型类型位于 `thsdk.models`，`IntradayPoint` 从 `thsdk` 导入。

### 问财、板块与资讯

登录后可调用顶层便捷函数。

```python
stock_pool = thsdk.wencai_nlp("市盈率小于 20，净利润增长率大于 20%", limit=50)
members = thsdk.block_constituents("沪深300", count=20)
flash_news = thsdk.news(page=1, page_size=20)

thsdk.print(stock_pool)
thsdk.print(members)
thsdk.print(flash_news)
```

### pandas 表格

`thsdk.print(result)` 在调用时将已取得的结果转换成 pandas 表格，并返回 `None`。K 线以 `time` 为索引，盘口按买卖方向和档位展开，问财指标显示为列。分页结果的总数等信息与明细分段显示。可以用 `fields` 选择显示列，用 `max_rows=None` 显示全部行。文本和数值沿用 Python `print` 的输出方式，也接受 `sep`、`end`、`file` 和 `flush`。

```python
import thsdk

thsdk.auth()
daily = thsdk.get_price("USHA600519", count=20)
thsdk.print(daily, fields=["close", "volume"], title="贵州茅台日 K 线")
```

## API 总览

`import thsdk` 即可使用 **228 项业务能力**，包含 218 项只读查询和 10 项自选写入。业务函数定义位于 `thsdk/quotes.py`，模型定义位于 `thsdk/models.py`。

| 接口入口 | 数量 | 说明 |
| --- | ---: | --- |
| `thsdk` | 4 | 认证、退出和方法清单 |
| `thsdk` | 12 | 常用行情与资讯查询 |
| `thsdk` | 2 | `print` 输出表格，`ths_time_to_datetime` 解码 THS 分时时间 |
| `thsdk` | 228 | 按功能分组的业务查询与自选写入 |
| `thsdk` | 58 | 兼容原有接口名称的顶层函数 |

`news`、`market_securities` 和 `block_constituents` 的完整业务参数分别通过 `thsdk.list_news_items`、`thsdk.list_market_securities` 和 `thsdk.list_block_constituents` 使用。这三个名称也计入下文的兼容查询。

仓库捆绑的 macOS 运行组件支持全部 228 个业务函数。当前 Linux 和 Windows 运行组件提供 217 个，其余 10 个自选写入函数和历史超级盘口需要新版运行组件。实际能力还取决于账号权限。

### 便捷查询

以下 12 个函数从 `thsdk` 调用，返回可通过属性读取的模型或模型列表。

| 函数 | 用途 | `thsdk` 返回类型 |
| --- | --- | --- |
| `get_price` | 按数量或日期范围查询 K 线 | `list[KLine] \| None` |
| `klines` | 使用传统参数名查询 K 线 | `list[KLine] \| None` |
| `intraday_data` | 查询指定交易日分时，`time` 为带 `Asia/Shanghai` 时区的时间 | `list[IntradayPoint] \| None` |
| `tick_level1` | 按最近条数或时间范围查询普通逐笔成交 | `list[Tick] \| None` |
| `depth` | 查询一只或多只证券的五档盘口 | `list[QuoteOrderBook] \| None` |
| `corporate_action` | 查询最近的分红、送转、配股等公司行动 | `list[CorporateAction] \| None` |
| `search_symbols` | 按代码、拼音或证券名称搜索 | `list[SecurityCandidate] \| None` |
| `complete_ths_code` | 将短代码解析为完整 THSCode | `list[ResolvedSecurity] \| None` |
| `market_securities` | 分页查询指定市场的证券 | `SecuritiesResult \| None` |
| `block_constituents` | 按板块数字 ID 或名称查询成分 | `SecuritiesResult \| None` |
| `wencai_nlp` | 执行自然语言选股，返回证券及明细 | `WencaiQueryResult \| None` |
| `news` | 分页查询 7×24 快讯 | `NewsFlashesResult \| None` |

`get_price()` 按 `count` 查询，或同时提供 `start_date` 与 `end_date`，分钟周期使用 `count`。按时间范围调用 `tick_level1()` 时，传 `count=None` 并同时提供 `start_time` 和 `end_time`。

| 便捷查询 | 常用参数 | 完整业务参数 |
| --- | --- | --- |
| `news` | `page`、`page_size` 分页查询 7×24 快讯 | `list_news_items` 通过 `category` 指定业务频道 |
| `market_securities` | `start`、`count` 分页 | `list_market_securities` 支持服务端排序 |
| `block_constituents` | 接受板块名称或数字 ID | `list_block_constituents` 支持排序和排除条件 |

### 调用约定

| 场景 | 参数与返回 |
| --- | --- |
| 证券代码 | 使用四位市场前缀加短代码的完整 THSCode，例如 `USHA600519`、`UNQQAAPL`。短代码和名称可通过 `search_symbols()` 或 `complete_ths_code()` 解析。 |
| 板块和行业 | 接受对应的 dataclass 或字段映射。板块数字 ID 可通过 `resolve_block()` 查询。 |
| 分页 | 行情表常用 `offset` 和 `limit`，市场和板块成分使用 `sort_begin`、`sort_count`。分页结果通过 `total_count` 提供服务端总数。 |
| K 线 | `start` 和 `end` 接受日期或相对偏移。可用 `Period` 和 `Adjust` 指定周期及复权方式。 |
| 时间范围 | 接受带时区的 `datetime` 或 RFC 3339 字符串。无时区的 `datetime` 按 `Asia/Shanghai` 处理。 |
| 分时日期 | `intraday_bars()` 接受市场交易日字符串（如 `"20261210"`）或代表当日的 `"0"`。 |
| 盘口 | `order_books()` 默认五档。十档或全部档位需要新版运行组件及对应 Level-2 权限。历史超级盘口按闭区间时间查询。 |
| 超时 | 业务函数可传以秒为单位的 `timeout`，须大于 0 且不超过 600。未指定时采用运行组件默认值。 |
| 空值 | 数值缺失以 `None` 表示，真实零值保留。列表结果可能为 `None` 或空列表 `[]`。 |
| 部分失败 | `APIError.data` 可包含已取得的数据，`APIError.missing` 可包含服务端确认缺失的证券代码。 |

模型的 `from_dict()` 可解析原生字段。`thsdk/models.py` 为每个数据类和字段提供中文说明，记录适用的单位、时间格式和空值含义。

### 分时时间转换

`intraday_data()` 返回 `IntradayPoint`，其中 `time` 是带 `Asia/Shanghai` 时区的 `datetime`，`to_dict()["time"]` 使用同一类型。美股、港股、英股和已识别的美英指数按当地时区换算，包含夏令时。其他市场默认按北京时间解读，可用 `source_timezone` 指定原始 IANA 时区。`date` 使用原市场交易日。

`thsdk.intraday_bars()` 返回的 `IntradayBar.time` 保留 THS 时间整数，可用 `ths_time_to_datetime()` 转为北京时间。该转换函数的 `source_timezone` 接受 IANA 时区名或 `tzinfo`，默认按北京时间解读。无效编码或日期会引发 `ValueError`。

```python
import thsdk

thsdk.print(thsdk.ths_time_to_datetime(132928094).isoformat())
# 2026-12-10T09:30:00+08:00
thsdk.print(thsdk.ths_time_to_datetime(132926046, source_timezone="America/New_York").isoformat())
# 2026-12-09T22:30:00+08:00
```

### 业务函数

以下函数通过 `thsdk` 调用，接受关键字参数及可选的 `timeout`（秒）。

| 功能分组 | 数量 | 覆盖内容 |
| --- | ---: | --- |
| 快照、盘口与历史行情 | 18 | 实时快照、K 线、分时、盘口、历史超级盘口、逐笔成交 |
| 股票行情 | 38 | 沪深京 A 股、B 股、新股、港股、美股、英股 |
| 指数与汇率 | 20 | 境内与全球指数、基本与交叉汇率 |
| 基金与债券 | 17 | ETF、LOF、基金持仓、可转债、回购和债券 |
| 期货与期权 | 30 | 境内外期货、夜盘、连续合约和期权 |
| 市场与证券资料 | 11 | 证券搜索、市场目录、交易日历、公司行动和财务 |
| 板块与行业 | 16 | 板块行情、成分股、板块归属和行业层级 |
| 证券关联与联动 | 10 | A/H 股关系、关联证券、期股联动和中美联动 |
| 集合竞价与市场异动 | 10 | 集合竞价、市场异动和短线亮点 |
| 排行与策略 | 29 | 人气、实时统计、涨跌停、龙虎榜和策略 |
| 问财选股与指标 | 8 | 自然语言选股、字段解析和热门板块 |
| 资讯与研报 | 8 | 快讯、新闻、研报、热点事件和板块日历 |
| 账号自选 | 13 | 行情权限、自选列表、分组和写入操作 |

#### 快照、盘口与历史行情

##### 实时快照

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `quote_snapshots` | 基础实时报价，含最新价、开高低及昨收 | `list[QuoteSnapshot] \| None` |
| `market_realtime_quotes` | 批量查询同一报价市场的证券表格行情 | `list[MarketRealtimeQuote] \| None` |
| `stock_realtime_snapshots` | 批量查询同一市场的沪深 A 股实时字段 | `StockRealtimeSnapshotsResult \| None` |
| `fund_realtime_snapshots` | 批量查询同一市场的 ETF、LOF 或 T+0 基金快照 | `FundRealtimeSnapshotsResult \| None` |
| `convertible_bond_realtime_snapshots` | 批量查询同一市场的可转债快照，含盘口、票面利率和利息 | `ConvertibleBondRealtimeSnapshotsResult \| None` |

##### K 线与分时

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `k_lines` | 单只证券的历史 K 线，支持周期与复权设置 | `list[KLine] \| None` |
| `daily_previous_closes` | 单只证券各交易日的昨收基准价 | `list[DailyPreviousClose] \| None` |
| `intraday_bars` | 单只证券的指定交易日分时 | `list[IntradayBar] \| None` |
| `market_intraday_bars` | 单只证券的指定交易日分时，每行携带完整代码 | `list[MarketIntradayBar] \| None` |
| `extended_hours_intraday_bars` | 单只美股的盘前或盘后分时 | `list[IntradayBar] \| None` |

##### 盘口与成交

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `order_books` | 批量查询证券的买卖盘口和各档价量 | `list[QuoteOrderBook] \| None` |
| `super_order_book_snapshots` | 查询单只 A 股指定时段的历史超级盘口 | `list[SuperOrderBookSnapshot] \| None` |
| `ticks` | 单只证券最近的普通逐笔成交 | `list[Tick] \| None` |
| `ticks_by_time_range` | 单只证券指定时段的普通逐笔成交 | `list[Tick] \| None` |
| `extended_hours_ticks` | 单只美股最近的盘前或盘后逐笔成交 | `list[Tick] \| None` |
| `extended_hours_ticks_by_time_range` | 单只美股指定时段的盘前或盘后逐笔成交 | `list[Tick] \| None` |
| `time_and_sales_ticks` | 查询最近的 TAS 成交明细 | `list[Tick] \| None` |
| `price_volume_levels` | 单只证券的分价成交统计 | `list[PriceVolumeLevel] \| None` |

#### 股票行情

##### 沪深京股票

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `all_a_share_quotes` | 沪深京全部 A 股涨跌榜 | `list[AShareQuote] \| None` |
| `shanghai_shenzhen_a_share_quotes` | 沪深 A 股涨跌榜 | `list[AShareQuote] \| None` |
| `shanghai_a_share_quotes` | 沪市 A 股涨跌榜 | `list[AShareQuote] \| None` |
| `shenzhen_a_share_quotes` | 深市 A 股涨跌榜 | `list[AShareQuote] \| None` |
| `beijing_a_share_quotes` | 京市 A 股涨跌榜 | `list[AShareQuote] \| None` |
| `chi_next_quotes` | 创业板涨跌榜 | `list[AShareQuote] \| None` |
| `star_market_quotes` | 科创板涨跌榜 | `list[AShareQuote] \| None` |
| `risk_warning_stock_quotes` | 风险警示股行情 | `list[AShareQuote] \| None` |
| `delisting_period_stock_quotes` | 退市整理期股票行情 | `list[AShareQuote] \| None` |
| `a_share_quotes_by_code` | 按代码查询 A 股报价、成交、资金和估值等行情 | `list[AShareQuote] \| None` |
| `b_share_quotes` | 沪深全部 B 股涨跌榜 | `list[BShareQuote] \| None` |
| `shanghai_b_share_quotes` | 沪市 B 股行情 | `list[BShareQuote] \| None` |
| `shenzhen_b_share_quotes` | 深市 B 股行情 | `list[BShareQuote] \| None` |
| `b_share_quotes_by_code` | 按代码查询沪深 B 股行情 | `list[BShareQuote] \| None` |
| `upcoming_ipo_quotes` | 未上市新股目录行情 | `list[UpcomingIPOQuote] \| None` |
| `upcoming_ipo_quotes_by_code` | 按代码查询未上市新股行情 | `list[UpcomingIPOQuote] \| None` |
| `listed_ipo_quotes` | 近三个月已上市的新股及当前行情 | `list[ListedIPOQuote] \| None` |
| `listed_ipo_quotes_by_code` | 按代码查询已上市新股报价、上市阶段表现和问财专用列 | `list[ListedIPOQuote] \| None` |

##### 港股

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `hong_kong_stocks` | 港股证券代码与名称 | `HKStocksResult \| None` |
| `hong_kong_stock_quotes` | 全部港股涨跌榜 | `list[HongKongStockQuote] \| None` |
| `hong_kong_main_board_quotes` | 港股主板涨跌榜 | `list[HongKongStockQuote] \| None` |
| `hong_kong_gem_quotes` | 港股创业板涨跌榜 | `list[HongKongStockQuote] \| None` |
| `hong_kong_stock_quotes_by_code` | 按代码查询指定港股行情 | `list[HongKongStockQuote] \| None` |

##### 美股与英股

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `us_stocks` | 美股证券代码与名称，支持按市值或涨幅分页排序 | `USStocksResult \| None` |
| `us_stock_quotes` | 全部美股涨跌榜 | `list[OverseasStockQuote] \| None` |
| `well_known_us_stock_quotes` | 知名美股行情 | `list[OverseasStockQuote] \| None` |
| `us_china_concept_stock_quotes` | 中概股行情 | `list[OverseasStockQuote] \| None` |
| `dow_jones_constituent_quotes` | 道琼斯指数成分股行情 | `list[OverseasStockQuote] \| None` |
| `nasdaq_constituent_quotes` | 纳斯达克指数成分股行情 | `list[OverseasStockQuote] \| None` |
| `sp_constituent_quotes` | 标普指数成分股行情 | `list[OverseasStockQuote] \| None` |
| `us_industry_categories` | 美股行业叶子分类 | `list[USIndustryCategory] \| None` |
| `us_industry_stocks` | 指定美股行业的成分 | `USIndustryStocksResult \| None` |
| `us_industry_stock_quotes` | 指定美股行业成分的涨幅榜 | `list[OverseasStockQuote] \| None` |
| `uk_stocks` | 英股证券代码与名称 | `UKStocksResult \| None` |
| `uk_stock_quotes` | 全部英股行情 | `list[OverseasStockQuote] \| None` |
| `well_known_uk_stock_quotes` | 知名英股行情 | `list[OverseasStockQuote] \| None` |
| `london_gdr_quotes` | 伦交所全球存托凭证行情 | `list[OverseasStockQuote] \| None` |
| `overseas_stock_quotes_by_code` | 按代码查询指定美股或英股行情 | `list[OverseasStockQuote] \| None` |

#### 指数与汇率

##### 境内与全球指数

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `all_index_quotes` | 境内全部指数行情 | `list[IndexTableQuote] \| None` |
| `shanghai_series_index_quotes` | 上证系列指数行情 | `list[IndexTableQuote] \| None` |
| `shenzhen_series_index_quotes` | 深证系列指数行情 | `list[IndexTableQuote] \| None` |
| `csi_series_index_quotes` | 中证系列指数行情 | `list[IndexTableQuote] \| None` |
| `index_quotes_by_code` | 按代码查询境内指数 | `list[IndexTableQuote] \| None` |
| `indicator_stock_quotes` | 指标股预设指数的行情和样本股板块身份 | `list[IndicatorStockQuote] \| None` |
| `important_index_quotes` | 重要指数表，覆盖境内及海外指数 | `list[GlobalIndexQuote] \| None` |
| `global_indices` | 按全球指数分区列出代码和名称 | `GlobalIndicesResult \| None` |
| `global_index_quotes_by_code` | 按代码查询全球指数表的点位和涨跌 | `list[GlobalIndexQuote] \| None` |
| `greater_china_index_quotes` | 大中华分区的指数行情 | `list[GlobalIndexQuote] \| None` |
| `asia_pacific_index_quotes` | 亚太分区的指数行情 | `list[GlobalIndexQuote] \| None` |
| `americas_index_quotes` | 美洲分区的指数行情 | `list[GlobalIndexQuote] \| None` |
| `europe_africa_middle_east_index_quotes` | 欧洲、非洲及中东分区的指数行情 | `list[GlobalIndexQuote] \| None` |

##### 外汇

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `exchange_rates` | 按基本、交叉或反向汇率分类列出货币对 | `ExchangeRatesResult \| None` |
| `basic_exchange_rate_quotes` | 基本汇率报价 | `list[ExchangeRateQuote] \| None` |
| `cross_exchange_rate_quotes` | 交叉汇率报价 | `list[ExchangeRateQuote] \| None` |
| `reverse_exchange_rate_quotes` | 反向汇率报价 | `list[ExchangeRateQuote] \| None` |
| `exchange_rate_quotes_by_code` | 按代码查询指定货币对的详细报价 | `list[ExchangeRateQuote] \| None` |
| `global_index_exchange_rate_quotes` | 全球指数页的汇率行情表 | `list[GlobalMarketQuote] \| None` |
| `global_exchange_rate_quotes_by_code` | 按货币对代码查询全球指数页的精简报价 | `list[GlobalMarketQuote] \| None` |

#### 基金与债券

##### 基金行情与持仓

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `etf_quotes` | ETF 交易行情 | `list[FundQuote] \| None` |
| `lof_quotes` | LOF 交易行情 | `list[FundQuote] \| None` |
| `t0_fund_quotes` | T+0 基金交易行情 | `list[FundQuote] \| None` |
| `fund_quotes_by_code` | 按代码查询指定挂牌基金 | `list[FundQuote] \| None` |
| `fund_stock_holdings` | 单只公募基金最近一期披露的十大重仓股 | `list[FundStockHolding] \| None` |

##### 债券与回购

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `shanghai_bond_quotes` | 上证债券行情 | `list[BondQuote] \| None` |
| `shenzhen_bond_quotes` | 深证债券行情 | `list[BondQuote] \| None` |
| `beijing_bond_quotes` | 北证债券行情 | `list[BondQuote] \| None` |
| `neeq_bond_quotes` | 股转债券行情 | `list[BondQuote] \| None` |
| `treasury_bond_quotes` | 国债行情 | `list[BondQuote] \| None` |
| `local_government_bond_quotes` | 地方政府债券行情 | `list[BondQuote] \| None` |
| `enterprise_bond_quotes` | 企业债行情 | `list[BondQuote] \| None` |
| `discount_bond_quotes` | 贴现债行情 | `list[BondQuote] \| None` |
| `small_public_offering_bond_quotes` | 小公募债券行情 | `list[BondQuote] \| None` |
| `convertible_bond_quotes` | 沪深可转债涨跌榜 | `list[BondQuote] \| None` |
| `bond_repo_quotes` | 债券回购行情，含交易所国债逆回购 | `list[BondQuote] \| None` |
| `bond_quotes_by_code` | 按代码查询指定债券或回购品种 | `list[BondQuote] \| None` |

#### 期货与期权

##### 境内期货

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `cffex_futures_quotes` | 中金所股指、国债等合约行情 | `list[CFFEXFuturesQuote] \| None` |
| `cffex_futures_quotes_by_code` | 按代码查询中金所合约详情 | `list[CFFEXFuturesQuote] \| None` |
| `stock_index_futures_quotes` | 股指期货目录行情 | `list[CFFEXFuturesQuote] \| None` |
| `shfe_futures_quotes` | 上期所合约行情 | `list[DomesticFuturesQuote] \| None` |
| `dce_futures_quotes` | 大商所合约行情 | `list[DomesticFuturesQuote] \| None` |
| `zce_futures_quotes` | 郑商所合约行情 | `list[DomesticFuturesQuote] \| None` |
| `ine_futures_quotes` | 上海国际能源交易中心合约行情 | `list[DomesticFuturesQuote] \| None` |
| `shfe_night_futures_quotes` | 上期所夜盘合约行情 | `list[DomesticFuturesQuote] \| None` |
| `dce_night_futures_quotes` | 大商所夜盘合约行情 | `list[DomesticFuturesQuote] \| None` |
| `zce_night_futures_quotes` | 郑商所夜盘合约行情 | `list[DomesticFuturesQuote] \| None` |
| `main_futures_contract_quotes` | 境内主力合约行情 | `list[DomesticFuturesQuote] \| None` |
| `domestic_futures_quotes_by_code` | 按代码查询境内普通商品期货 | `list[DomesticFuturesQuote] \| None` |

##### 香港与境外期货

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `hong_kong_index_futures_quotes` | 香港股指期货行情 | `list[FuturesQuote] \| None` |
| `hong_kong_stock_futures_quotes` | 香港股票期货行情 | `list[FuturesQuote] \| None` |
| `hong_kong_commodity_futures_quotes` | 香港商品期货行情 | `list[FuturesQuote] \| None` |
| `hong_kong_currency_futures_quotes` | 香港货币期货行情 | `list[FuturesQuote] \| None` |
| `hong_kong_interest_rate_futures_quotes` | 香港利率期货行情 | `list[FuturesQuote] \| None` |
| `global_stock_index_futures_quotes` | 全球指数页的股指期货行情 | `list[GlobalIndexQuote] \| None` |
| `overseas_continuous_futures_quotes` | 外盘连续合约行情 | `list[FuturesQuote] \| None` |
| `futures_quotes_by_code` | 按代码查询香港及境外期货合约 | `list[FuturesQuote] \| None` |
| `nymex_futures_quotes` | 纽约 NYMEX 合约行情 | `list[FuturesQuote] \| None` |
| `comex_futures_quotes` | 纽约 COMEX 合约行情 | `list[FuturesQuote] \| None` |
| `cbot_futures_quotes` | 芝加哥 CBOT 合约行情 | `list[FuturesQuote] \| None` |
| `ice_london_futures_quotes` | 伦敦 ICE 合约行情 | `list[FuturesQuote] \| None` |
| `ice_new_york_futures_quotes` | 纽约 ICE 合约行情 | `list[FuturesQuote] \| None` |
| `sgx_futures_quotes` | 新加坡 SGX 合约行情 | `list[FuturesQuote] \| None` |
| `bmd_futures_quotes` | 马来西亚 BMD 合约行情 | `list[FuturesQuote] \| None` |

##### 期权

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `option_quotes` | 期权主表的分页行情 | `list[OptionQuote] \| None` |
| `option_quotes_by_code` | 按代码查询指定期权合约 | `list[OptionQuote] \| None` |
| `option_greeks` | 批量查询期权希腊值、波动率等指标 | `list[OptionGreeksRow] \| None` |

#### 市场与证券资料

##### 市场目录与交易时间

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `search_meta_tickers` | 按证券代码、拼音缩写或中文名称搜索候选 | `list[SecurityCandidate] \| None` |
| `resolve_securities` | 将短代码或完整代码批量解析为证券身份 | `list[ResolvedSecurity] \| None` |
| `list_market_securities` | 分页列出指定市场的证券，支持服务端排序 | `SecuritiesResult \| None` |
| `market_metadata` | 查询市场初始化配置与 `market.ini` 分区 | `MarketMetadata \| None` |
| `market_security_names` | 读取市场证券名称的实时、历史和基础数据 | `MarketSecurityNamesResult \| None` |
| `calendar` | 查询 A 股历史交易日历 | `CalendarResult \| None` |
| `trading_timeline` | 查询单只证券当日的交易时间轴 | `TradingTimeline \| None` |
| `check_market_timeline_readiness` | 检查行情服务是否已接收市场的时间索引 | `MarketTimelineReadinessResult \| None` |

##### 公司行动与财务资金

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `corporate_actions` | 查询单只证券的历史分红、送转和配股等记录 | `list[CorporateAction] \| None` |
| `financial_snapshots` | 批量查询总股本、流通股本、每股净资产及各指标日期 | `list[FinancialSnapshot] \| None` |
| `daily_capital_flows` | 批量查询当日累计的分档资金统计 | `list[DailyCapitalFlow] \| None` |

#### 板块与行业

##### 板块行情

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `all_block_quotes` | 全部板块指数涨跌榜 | `list[BlockIndexQuote] \| None` |
| `industry_block_quotes` | 行业板块的涨跌、资金和涨跌家数 | `list[IndustryBlockQuote] \| None` |
| `concept_block_quotes` | 概念板块涨跌榜 | `list[BlockIndexQuote] \| None` |
| `region_block_quotes` | 地域板块分页行情 | `list[BlockIndexQuote] \| None` |
| `market_direction_quotes` | 大盘风向中的 A 股风格和交易特征板块行情 | `list[BlockIndexQuote] \| None` |
| `industry_block_quotes_by_code` | 按代码查询行业指数的行情、估值和定期报告列 | `list[IndustryBlockQuote] \| None` |
| `block_index_quotes_by_code` | 按代码查询行业、概念、地域等板块指数的行情 | `list[BlockIndexQuote] \| None` |

##### 板块身份与成分

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `resolve_block` | 按名称查找板块数字 ID 和标准身份 | `Block \| None` |
| `list_block_constituents` | 按板块 ID 查询证券或子板块，支持排序、分页和排除条件 | `SecuritiesResult \| None` |
| `block_constituents_by_wencai_field` | 按问财动态字段对板块成分排序 | `WencaiBlockRankingResult \| None` |
| `block_descriptions` | 按 URFI 完整代码批量查询板块简介 | `list[BlockDescription] \| None` |
| `block_memberships` | 查询单只证券所属的行业、概念、地域或指数板块 | `list[BlockMembership] \| None` |
| `concept_tags` | 查询个股概念词云及标签权重 | `ConceptTagsResult \| None` |
| `industry` | 查询单只证券所属的同花顺行业 | `IndustryMapping \| None` |
| `industry_mappings` | 批量查询证券的同花顺行业归属 | `list[IndustryMapping] \| None` |
| `industry_children` | 查询指定行业的下级行业 | `list[IndustryChild] \| None` |

#### 证券关联与联动

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `ah_relations` | 查询同一公司在 A 股或 H 股另一地的对应证券 | `list[AHRelation] \| None` |
| `link_relations` | 按 `stocklink.ini` 区段读取静态证券代码映射 | `list[LinkRelation] \| None` |
| `related_securities` | 查询关联证券的代码和名称 | `SecuritiesResult \| None` |
| `related_security_performances` | 查询关联证券及其实时涨跌幅 | `list[RelatedSecurityPerformance] \| None` |
| `futures_relations` | 查询指定期货品种关联的现货或股票证券 | `list[FuturesRelation] \| None` |
| `futures_related_securities` | 查询同花顺维护的期货关联证券池 | `list[FuturesRelatedSecurity] \| None` |
| `futures_stock_linkage_quotes` | 期股联动目录的期货行情与 A 股关联主题 | `list[FuturesStockLinkageQuote] \| None` |
| `futures_stock_linkage_quotes_by_code` | 按合约代码查询期股联动行情 | `list[FuturesStockLinkageQuote] \| None` |
| `china_us_linkage_quotes` | 中美联动目录的美股行情与 A 股关联主题 | `list[ChinaUSLinkageQuote] \| None` |
| `china_us_linkage_quotes_by_code` | 按美股代码查询中美联动行情 | `list[ChinaUSLinkageQuote] \| None` |

#### 集合竞价与市场异动

##### 集合竞价

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `call_auction_quotes` | 查询单只证券指定时段的竞价序列 | `list[CallAuctionQuote] \| None` |
| `opening_call_auction_quotes` | 查询单只证券指定交易日的开盘集合竞价序列 | `list[CallAuctionQuote] \| None` |
| `index_call_auction_quotes` | 查询指定指数开盘或收盘集合竞价序列 | `list[IndexCallAuctionQuote] \| None` |
| `market_call_auction_overview` | 查询 A 股指数开盘竞价走势和股票涨跌家数 | `MarketCallAuctionOverviewResult \| None` |
| `market_call_auction_rating_quotes` | 沪深股票竞价评级表 | `list[MarketCallAuctionRatingQuote] \| None` |
| `market_call_auction_unusual_quotes` | 沪深股票竞价异动表 | `list[MarketCallAuctionUnusualQuote] \| None` |
| `market_call_auction_unusual_events` | 查询竞价阶段的异动事件 | `list[ShortTermEvent] \| None` |

##### 市场异动与个股亮点

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `market_change_events` | 查询首页市场异动资讯 | `list[MarketChangeEvent] \| None` |
| `market_short_term_events` | 查询市场范围或指定证券范围的短线异动 | `list[ShortTermEvent] \| None` |
| `short_term_highlights` | 查询个股短期亮点、主营、概念和热度摘要 | `ShortTermHighlightsResult \| None` |

#### 排行与策略

##### 排序、人气与实时统计

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `sort_securities` | 按行情字段对传入证券集合进行服务端排序 | `SecuritiesResult \| None` |
| `sort_securities_by_industry` | 按行业字段对传入证券集合排序 | `SecuritiesResult \| None` |
| `rank_constituent_contributions` | 查询指数或板块成分在指定区间内的表现贡献 | `list[PerformanceContributionItem] \| None` |
| `popularity_rank` | 查询个股当前人气、名次变化和榜单证券数 | `PopularityRankResult \| None` |
| `rank_securities_by_popularity` | 查询市场人气榜 | `PopularityRankTopResult \| None` |
| `realtime_statistics` | 批量查询涨停状态、类型、首次及最终涨停时间等统计 | `RealtimeStatsResult \| None` |
| `rank_securities_by_realtime_statistic` | 按实时统计指标对指定证券范围排序 | `RealtimeStatsResult \| None` |
| `securities_by_realtime_signal` | 筛选多个市场中命中指定实时交易信号的证券 | `list[RealtimeSignalSecurity] \| None` |

##### 涨跌停分析

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `limit_up_stock_quotes` | 今日涨停股票榜单 | `list[LimitUpStockQuote] \| None` |
| `limit_down_stock_quotes` | 今日跌停股票榜单 | `list[LimitDownStockQuote] \| None` |
| `limit_up_break_stock_quotes` | 炸板池，查询当日打开过涨停板的股票 | `list[BrokenPriceLimitStockQuote] \| None` |
| `limit_down_break_stock_quotes` | 翘板池，查询当日打开过跌停板的股票 | `list[BrokenPriceLimitStockQuote] \| None` |
| `price_limit_events` | 查询个股历史涨跌停、炸板和撬板事件 | `PriceLimitEventsResult \| None` |
| `limit_up_analysis` | 查询指定交易日的个股涨停原因和披露说明 | `LimitUpAnalysisResult \| None` |
| `market_price_limit_analysis` | 查询全市场涨跌停分时家数及证券列表 | `MarketPriceLimitAnalysisResult \| None` |
| `yesterday_limit_up_performance` | 昨日涨停股组合的今日分时表现 | `list[YesterdayLimitUpPerformancePoint] \| None` |

##### 龙虎榜

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `dragon_tiger_quotes` | 按交易日查询全部上榜名单与明细 | `list[DragonTigerQuote] \| None` |
| `dragon_tiger_institution_quotes` | 龙虎榜机构参与名单与上榜明细 | `list[DragonTigerQuote] \| None` |
| `dragon_tiger_active_trader_quotes` | 龙虎榜一线游资名单与上榜明细 | `list[DragonTigerQuote] \| None` |
| `dragon_tiger_news` | 龙虎解读资讯 | `list[DragonTigerNewsItem] \| None` |
| `dragon_tiger_profit_effect` | 昨日上榜组合与上证 50 的历史涨幅对比 | `DragonTigerProfitEffectResult \| None` |
| `dragon_tiger_trading_amounts` | 龙虎榜买卖金额历史日序列 | `list[DragonTigerTradingAmount] \| None` |

##### 其他精选策略

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `stock_patterns` | 查询形态选股目录 | `list[StockPattern] \| None` |
| `stock_pattern_quotes` | 查询匹配指定形态的股票及行情 | `list[StockPatternQuote] \| None` |
| `earnings_growth_forecast_quotes` | 查询业绩预增股票及业绩预告 | `list[EarningsGrowthForecastQuote] \| None` |
| `fund_heavy_holding_stock_quotes` | 按基金持有家数排列重仓股票及行情 | `list[FundHeavyHoldingStockQuote] \| None` |
| `recent_ipo_stock_quotes` | 次新股策略名单及行情 | `list[RecentIPOStockQuote] \| None` |
| `recent_resumption_stock_quotes` | 近日复牌策略名单及行情 | `list[RecentResumptionStockQuote] \| None` |
| `strategy_risk_warning_quotes` | 风险警示策略的分类计数及股票行情 | `StrategyRiskWarningResult \| None` |

#### 问财选股与指标

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `query_wencai` | 自然语言查询，返回字段定义、匹配证券和实时明细 | `WencaiQueryResult \| None` |
| `query_wencai_securities` | 查询满足自然语言条件的证券集合 | `WencaiSecuritiesResult \| None` |
| `query_wencai_base` | 通过问财基础 HTTP 接口查询符合条件的证券 | `WencaiSecuritiesResult \| None` |
| `query_wencai_nlp` | 通过问财 HTTP 接口查询股票表格，返回列定义和行 | `WencaiNLPResult \| None` |
| `resolve_wencai_securities` | 解析问句或表达式中的证券身份 | `ResolvedWencaiSecuritiesResult \| None` |
| `wencai_expression_fields` | 查询问财表达式涉及的字段定义 | `list[WencaiField] \| None` |
| `query_wencai_realtime_fields` | 批量查询证券的问财动态字段 | `WencaiRealtimeFieldsResult \| None` |
| `wencai_hot_blocks` | 查询问财推荐的热门概念或行业 | `WencaiHotBlocksResult \| None` |

#### 资讯与研报

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `list_news_items` | 按业务频道查询资讯时间线 | `NewsResult \| None` |
| `news_flashes` | 查询 7×24 快讯，支持 `page`、`older` 和 `newer` 三种翻页方式 | `NewsFlashesResult \| None` |
| `news_events` | 查询单只证券指定时间段的资讯事件 | `SecurityNewsItemsResult \| None` |
| `news_markers` | 查询单只证券的轻量资讯标记 | `SecurityNewsItemsResult \| None` |
| `research_reports` | 查询个股研报，含机构、评级、目标价和摘要 | `ResearchReportsResult \| None` |
| `hot_block_calendar_events` | 查询热点板块事件日历、题材和关联股票 | `HotBlockCalendarResult \| None` |
| `hot_event_news` | 查询热点事件板块的近期或归档资讯 | `HotEventNewsResult \| None` |
| `commodity_stock_linkage_news` | 查询商品指数与股票联动资讯 | `CommodityStockLinkageNewsResult \| None` |

#### 账号自选

##### 账号权限与自选读取

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `account_permissions` | 读取当前登录会话的增值行情权限 | `AccountPermissions` |
| `watchlist` | 读取云端主自选列表及版本号 | `WatchlistSnapshot \| None` |
| `watchlist_groups` | 读取云端自选分组快照 | `WatchlistGroups \| None` |

##### 自选写入

10 个写入接口需要有效的账号云端会话。整表替换使用 `watchlist()` 返回的版本号，分组操作使用 `watchlist_groups()` 返回的分组 ID。`clear_watchlist()` 清空主列表，替换接口传入空列表会清空对应列表。主列表写入结果包含 `status_code` 和 `status_message`，接口调用失败会抛出 `APIError`。

| 函数 | 用途 | 返回类型 |
| --- | --- | --- |
| `add_watchlist_securities(securities, add_to_front=False)` | 向主列表添加证券，可放在列表前部 | `WatchlistUpdate \| None` |
| `remove_watchlist_securities(securities)` | 从主列表移除指定证券 | `WatchlistUpdate \| None` |
| `replace_watchlist_securities(version, securities)` | 按版本整体替换主列表 | `WatchlistUpdate \| None` |
| `clear_watchlist()` | 清空主列表 | `WatchlistUpdate \| None` |
| `create_watchlist_group(name, securities=())` | 新建自选分组，可同时设置初始成员 | `WatchlistGroups \| None` |
| `rename_watchlist_group(group_id, name)` | 修改指定分组的名称 | `WatchlistGroups \| None` |
| `delete_watchlist_group(group_id)` | 删除指定分组及组内成员关系 | `WatchlistGroups \| None` |
| `add_watchlist_group_securities(group_id, securities)` | 向指定分组追加证券 | `WatchlistGroups \| None` |
| `remove_watchlist_group_securities(group_id, securities)` | 从指定分组移除证券 | `WatchlistGroups \| None` |
| `replace_watchlist_group_securities(group_id, securities)` | 整体替换指定分组成员 | `WatchlistGroups \| None` |

### 兼容查询名称

以下 58 个函数从 `thsdk` 顶层调用，保留原有查询名称和参数形式，并返回对应业务函数的模型。`security`、`window`、`traversal` 等参数的用法见 `thsdk/_compat.py`。

#### 行情与交易兼容接口

| 兼容函数 | 用途 | 对应业务函数 | 返回类型 |
| --- | --- | --- | --- |
| `list_security_k_lines` | 单只证券的历史 K 线，支持周期与复权设置 | `k_lines` | `list[thsdk.models.KLine] \| None` |
| `list_security_daily_k_lines_with_previous_close` | 单只证券各交易日的昨收基准价 | `daily_previous_closes` | `list[thsdk.models.DailyPreviousClose] \| None` |
| `list_security_intraday_bars` | 单只证券的指定交易日分时 | `intraday_bars` | `list[thsdk.models.IntradayBar] \| None` |
| `list_security_extended_hours_intraday_bars` | 单只美股的盘前或盘后分时 | `extended_hours_intraday_bars` | `list[thsdk.models.IntradayBar] \| None` |
| `list_security_order_books` | 批量查询证券的买卖盘口和各档价量 | `order_books` | `list[thsdk.models.QuoteOrderBook] \| None` |
| `list_security_ticks` | 按条数或时间范围查询普通逐笔成交 | `ticks`、`ticks_by_time_range` | `list[thsdk.models.Tick] \| None` |
| `list_security_extended_hours_ticks` | 按条数或时间范围查询单只美股盘前或盘后逐笔成交 | `extended_hours_ticks`、`extended_hours_ticks_by_time_range` | `list[thsdk.models.Tick] \| None` |
| `list_security_time_and_sales_ticks` | 查询最近的 TAS 成交明细 | `time_and_sales_ticks` | `list[thsdk.models.Tick] \| None` |
| `list_security_price_volume_levels` | 单只证券的分价成交统计 | `price_volume_levels` | `list[thsdk.models.PriceVolumeLevel] \| None` |
| `list_security_option_greeks` | 批量查询期权希腊值、波动率等指标 | `option_greeks` | `list[thsdk.models.OptionGreeksRow] \| None` |
| `list_security_call_auction_quotes` | 按交易日查询个股开盘或收盘集合竞价序列 | `call_auction_quotes` | `list[thsdk.models.CallAuctionQuote] \| None` |
| `list_index_call_auction_quotes` | 查询指定指数开盘或收盘集合竞价序列 | `index_call_auction_quotes` | `list[thsdk.models.IndexCallAuctionQuote] \| None` |

#### 市场证券与板块兼容接口

| 兼容函数 | 用途 | 对应业务函数 | 返回类型 |
| --- | --- | --- | --- |
| `search_securities` | 按证券代码、拼音缩写或中文名称搜索候选 | `search_meta_tickers` | `list[thsdk.models.SecurityCandidate] \| None` |
| `get_market_metadata` | 查询市场初始化配置与 `market.ini` 分区 | `market_metadata` | `thsdk.models.MarketMetadata \| None` |
| `get_market_security_names` | 读取市场证券名称的实时、历史和基础数据 | `market_security_names` | `thsdk.models.MarketSecurityNamesResult \| None` |
| `list_market_securities` | 分页列出指定市场的证券，支持服务端排序 | `market_securities` | `thsdk.models.SecuritiesResult \| None` |
| `get_security_trading_timeline` | 查询单只证券当日的交易时间轴 | `trading_timeline` | `thsdk.models.TradingTimeline \| None` |
| `list_security_corporate_actions` | 查询单只证券的历史分红、送转和配股等记录 | `corporate_actions` | `list[thsdk.models.CorporateAction] \| None` |
| `list_security_financial_snapshots` | 批量查询总股本、流通股本、每股净资产及各指标日期 | `financial_snapshots` | `list[thsdk.models.FinancialSnapshot] \| None` |
| `list_security_daily_capital_flows` | 批量查询当日累计的分档资金统计 | `daily_capital_flows` | `list[thsdk.models.DailyCapitalFlow] \| None` |
| `list_block_constituents` | 按板块 ID 或板块模型查询成分，支持排序与分页 | `block_constituents` | `thsdk.models.SecuritiesResult \| None` |
| `rank_block_securities` | 查询板块成分并按指定字段排序 | `block_constituents` | `thsdk.models.SecuritiesResult \| None` |
| `rank_block_securities_by_industry` | 按行业字段排序板块成分 | `block_constituents` | `thsdk.models.SecuritiesResult \| None` |
| `rank_block_securities_by_wencai_field` | 按问财动态字段对板块成分排序 | `block_constituents_by_wencai_field` | `thsdk.models.WencaiBlockRankingResult \| None` |
| `list_block_descriptions` | 按 URFI 完整代码批量查询板块简介 | `block_descriptions` | `list[thsdk.models.BlockDescription] \| None` |
| `list_security_block_memberships` | 查询单只证券所属的行业、概念、地域或指数板块 | `block_memberships` | `list[thsdk.models.BlockMembership] \| None` |
| `get_security_concept_tags` | 查询个股概念词云及标签权重 | `concept_tags` | `thsdk.models.ConceptTagsResult \| None` |
| `get_security_industry` | 查询单只证券所属的同花顺行业 | `industry` | `thsdk.models.IndustryMapping \| None` |
| `list_industry_children` | 查询指定行业的下级行业 | `industry_children` | `list[thsdk.models.IndustryChild] \| None` |
| `list_security_industry_mappings` | 批量查询证券的同花顺行业归属 | `industry_mappings` | `list[thsdk.models.IndustryMapping] \| None` |

#### 关联证券兼容接口

| 兼容函数 | 用途 | 对应业务函数 | 返回类型 |
| --- | --- | --- | --- |
| `list_security_ah_relations` | 查询同一公司在 A 股或 H 股另一地的对应证券 | `ah_relations` | `list[thsdk.models.AHRelation] \| None` |
| `list_security_link_relations` | 按 `stocklink.ini` 区段读取静态证券代码映射 | `link_relations` | `list[thsdk.models.LinkRelation] \| None` |
| `rank_related_securities` | 查询关联证券，支持服务端排序和分页 | `related_securities` | `thsdk.models.SecuritiesResult \| None` |
| `list_related_security_performances` | 查询关联证券及其实时涨跌幅 | `related_security_performances` | `list[thsdk.models.RelatedSecurityPerformance] \| None` |
| `list_security_futures_relations` | 查询指定期货品种关联的现货或股票证券 | `futures_relations` | `list[thsdk.models.FuturesRelation] \| None` |
| `list_futures_related_securities` | 查询同花顺维护的期货关联证券池 | `futures_related_securities` | `list[thsdk.models.FuturesRelatedSecurity] \| None` |

#### 异动与排行兼容接口

| 兼容函数 | 用途 | 对应业务函数 | 返回类型 |
| --- | --- | --- | --- |
| `list_market_call_auction_unusual_events` | 查询竞价阶段的异动事件 | `market_call_auction_unusual_events` | `list[thsdk.models.ShortTermEvent] \| None` |
| `list_market_change_events` | 查询首页市场异动资讯 | `market_change_events` | `list[thsdk.models.MarketChangeEvent] \| None` |
| `list_market_short_term_events` | 查询市场范围或指定证券范围的短线异动 | `market_short_term_events` | `list[thsdk.models.ShortTermEvent] \| None` |
| `get_security_short_term_highlights` | 查询个股短期亮点、主营、概念和热度摘要 | `short_term_highlights` | `thsdk.models.ShortTermHighlightsResult \| None` |
| `get_security_popularity_rank` | 查询个股当前人气、名次变化和榜单证券数 | `popularity_rank` | `thsdk.models.PopularityRankResult \| None` |
| `get_security_price_limit_events` | 查询个股历史涨跌停、炸板和撬板事件 | `price_limit_events` | `thsdk.models.PriceLimitEventsResult \| None` |
| `analyze_security_limit_up` | 查询指定交易日的个股涨停原因和披露说明 | `limit_up_analysis` | `thsdk.models.LimitUpAnalysisResult \| None` |
| `list_securities_by_realtime_signal` | 筛选多个市场中命中指定实时交易信号的证券 | `securities_by_realtime_signal` | `list[thsdk.models.RealtimeSignalSecurity] \| None` |
| `calculate_security_realtime_statistics` | 批量查询涨停状态、类型、首次及最终涨停时间等统计 | `realtime_statistics` | `thsdk.models.RealtimeStatsResult \| None` |
| `rank_constituents_by_performance_contribution` | 查询指数或板块成分在指定区间内的表现贡献 | `rank_constituent_contributions` | `list[thsdk.models.PerformanceContributionItem] \| None` |

#### 问财与资讯兼容接口

| 兼容函数 | 用途 | 对应业务函数 | 返回类型 |
| --- | --- | --- | --- |
| `list_wencai_expression_fields` | 查询问财表达式涉及的字段定义 | `wencai_expression_fields` | `list[thsdk.models.WencaiField] \| None` |
| `list_wencai_hot_blocks` | 查询问财推荐的热门概念或行业 | `wencai_hot_blocks` | `thsdk.models.WencaiHotBlocksResult \| None` |
| `list_news_items` | 按业务频道查询资讯时间线 | `news` | `thsdk.models.NewsResult \| None` |
| `list_news_flash_items` | 查询 7×24 快讯，支持 `page`、`older` 和 `newer` 三种翻页方式 | `news_flashes` | `thsdk.models.NewsFlashesResult \| None` |
| `list_security_news_events` | 查询单只证券指定时间段的资讯事件 | `news_events` | `thsdk.models.SecurityNewsItemsResult \| None` |
| `list_security_news_markers` | 查询单只证券的轻量资讯标记 | `news_markers` | `thsdk.models.SecurityNewsItemsResult \| None` |
| `list_security_research_reports` | 查询个股研报，含机构、评级、目标价和摘要 | `research_reports` | `thsdk.models.ResearchReportsResult \| None` |
| `list_hot_block_calendar_events` | 查询热点板块事件日历、题材和关联股票 | `hot_block_calendar_events` | `thsdk.models.HotBlockCalendarResult \| None` |
| `list_hot_event_news` | 查询热点事件板块的近期或归档资讯 | `hot_event_news` | `thsdk.models.HotEventNewsResult \| None` |
| `list_commodity_stock_linkage_news` | 查询商品指数与股票联动资讯 | `commodity_stock_linkage_news` | `thsdk.models.CommodityStockLinkageNewsResult \| None` |

#### 自选兼容接口

| 兼容函数 | 用途 | 对应业务函数 | 返回类型 |
| --- | --- | --- | --- |
| `get_account_watchlist` | 读取云端主自选列表及版本号 | `watchlist` | `thsdk.models.WatchlistSnapshot \| None` |
| `get_account_watchlist_groups` | 读取云端自选分组快照 | `watchlist_groups` | `thsdk.models.WatchlistGroups \| None` |

### 参数枚举与异常

以下枚举从 `thsdk` 导入，枚举定义位于 `thsdk/constants.py`。

| 场景 | 枚举 |
| --- | --- |
| K 线周期与复权 | `Period`、`Adjust` |
| 竞价、盘前盘后与盘口 | `CallAuctionPhase`、`IndexCallAuctionPhase`、`ExtendedHoursSession`、`OrderBookDepth` |
| 资讯频道、摘要和翻页 | `InfoType`、`InfoSummaryMode`、`NewsFlashTraversalMode`、`NewsTimeline`、`NewsTraversalMode`、`NewsDirection`、`HotEventNewsRange` |
| 实时统计、信号和排行 | `RealtimeStatsMetric`、`RealtimeSecuritySignal`、`ShortTermEventMode`、`PerformanceContributionTarget`、`PopularityRankTopType` |
| 财务、期权和问财 | `FinancialSnapshotField`、`OptionGreeksMetric`、`WencaiHotBlockKind` |

| 异常 | 用途 |
| --- | --- |
| `THSDKError` | SDK 基础异常，也用于报告运行组件或协议错误 |
| `AuthenticationError` | 登录或恢复会话失败 |
| `NotAuthenticatedError` | 当前进程尚无已认证会话 |
| `APIError` | 业务调用失败，可读取 `code`、`message`、`retry_after_ms`、`data` 和 `missing` |
