---
name: multi-factor-scoring
description: "Multi-factor scoring quantitative trading system across A/HK/US/futures, 1H-daily. Includes 4-layer scoring framework (sprout/volume-price/structure/confirmation) with veto rules; Log-HAR+TTM realized-volatility forecasting; bootstrap+conformal uncertainty quantification; FTS factor governance (walk-forward, decay test, circuit breaker, orthogonalization, atomic persistence); deployment discipline (ESS gate, shadow-before-swap model replacement); conformal-Kelly sizing, Wasserstein DRO allocation, Shapley attribution; production-feedback & scope-boundary; weekly arXiv layers (MoE volatility routing, CVaR sizing, backtest-robustness grading, option-implied crash-risk gate, spectral guard, benchmark guard, order-flow changepoint, ES factor model, EO proportion CI, EVaR parity). Triggers: multi-factor, factor selection, rotation, 4-layer scoring, volatility forecasting, conformal, Kelly sizing, robust allocation, drawdown budgeting, factor governance, backtest audit, attribution."

agent_created: true
version: 2.29.0
language: zh
type: strategy
priority: high
triggers:
  - "多因子评分系统"
  - "4层评分框架/萌芽-量价-结构-确认"
  - "因子选股/量化策略"
  - "multi-factor scoring"
  - "OI变化率/ATR/OBV/CMF"
  - "否决项/ADX/RSI极端"
  - "波动率预测/HAR/Log-HAR/TTM"
  - "realized volatility / TSFM ensemble"
  - "不确定性量化/置信区间/共形预测"
  - "仓位置信度/风控阀值/自助法"
  - "uncertainty quantification / conformal prediction / bootstrap CI"
  - "成本感知配置/RL组合优化/SciPhyRL/多期配置"
  - "基率诚实/方向准确率/TimesFM显著性/方向性信号"
  - "去噪相关/市场广度/板块协同/相关性网络"
  - "特征向量旋转/危机领先指标/TVP-Kalman/临界转变"
  - "厚尾风险/CVaR/尾部风险闸门/时变采样"
  - "新闻情绪/另类数据因子/transformer情绪"
  - "趋势跟随理论/谱质量/成本最优回看窗口"
  - "三闸门准入/信号审计/回测取证/purged split"
  - "校准评分/Brier/Winkler/过度自信缩仓"
  - "TDA拓扑聚类/保留机制/换手控制"
  - "非对称波动/GJR/CVaR配置/Rachev"
  - "特征驱动协方差/CD-DFM/零样本接入新标的"
  - "影子换模/前瞻门控晋升/Shadow Before Swap"
  - "有效样本量/ESS/能力归因/证据不足"
  - "分位数交叉/区间相干性投影/KQSP"
  - "被动市场冲击/限价单成交概率/未成交风险"
  - "羊群效应/CSAD/LSV/拥挤度/动量衰竭反转"
  - "市场对齐情绪RL/FinSMART"
  - "共形Kelly/区间宽度仓位/分数Kelly/Conformal Kelly"
  - "因子暴露图/MINGLE/暴露相似度/图局部性"
  - "回撤预算/最长恢复时间/长记忆回撤/非高斯回撤/fBM"
  - "Wasserstein鲁棒优化/分布鲁棒配置/认证近似LP/DRO"
  - "预测差归因/Shapley归因/CCAR/CECL"
  - "情绪分类vs收益可预测/QLoRA/前瞻IC显著性/Newey-West"
  - "板块嵌入/横截面异质性/短期反转/知情流持续性/龙虎榜席位"
  - "自动重校准/实盘反馈闭环/auto-recalibration trigger"
  - "在线学习护栏/权重热替换/shadow-before-swap 升级"
  - "实时成本监控/冲击成本实证标定/成本回流校准"
  - "ML组合层/学习排序/RL配置/组合器范围边界"
  - "另类数据准入/卫星数据/供应链数据/point-in-time校验"
  - "能力差距矩阵/FTS对标/演进路线"
  - "regime-gated MoE/专家路由波动率/soft routing/波动率集成"
  - "PTQ量化/激活校准/部署期覆盖/4-bit量化部署"
  - "解耦alpha/beta触发/认知不确定性协方差收缩/LLM小盘交易"
  - "目标导向量化投资/规范满足验证/搜索宽度deflation"
  - "有符号相关网络/部门间失衡/结构平衡极化/系统性风险监控"
  - "相关矩阵下谱/市场同步/最小特征值/分散度因子"
  - "FOMC预告/波动率曲面/事件驱动波动闸门"
  - "分类边界邻近/准入不确定性/ST监控状态"
  - "Itô签名/路径签名/可解释特征/模型无关对冲/Tradable Itô Signatures"
  - "共动结构重构/相关矩阵主角度/重构速率/方差风险溢价未定价维度"
  - "表征拥挤/惯例多重性/驱动空间重叠/表征均衡"
  - "粗糙波动率/跨资产Hurst/rough volatility/Hurst指数跨资产标尺"
  - "CVaR约束动态配置/状态依赖再配置/非对称再配置/终端CVaR"
  - "校准诱导退化/LLM预测校准/校准可行性检查点/标题计数信号"
  - "微观结构生成基础模型/M3/反事实订单流/LOB压力测试"
  - "自监督辅助任务/稳定RL/股票交易RL/元梯度"
  - "回测稳健性评级/MinervaScore/后选择过拟合/DSR+PBO+SPA+MTR"
  - "增长最优组合/KellyBoost/梯度提升树 Kelly/精确增长损失"
  - "环路增益矩阵/再平衡反馈/谱半径稳定性盲区/权杆ETF复杂"
  - "广义二次风险/Markowitz推广/切点≠最大Sharpe/SPD风险矩阵"
  - "期权隐含堵盘/IV伞差/风险中性偏度/regime依赖可预测性"
  - "系统性风险传染/时序多重图神经网络/银行CDS/边扰动传导"
  - "跨regime贝叶斯优化/信号超参搜索/三regime联合目标/Hybrid集成"
  - "时序相关随机矩阵/谱校准护栏/非iid相关矩阵/Marchenko-Pastur偏离"
  - "同日方向预测基准/方向信号样本量核算/bootstrap CI护栏"
  - "订单流变点检测/BOCPD/贝叶斯在线变点/regime 边界识别"
  - "非对称长记忆GARCH/ALM-GARCH/level-memory通道/弱识别检验"
  - "ES因子模型/共同损失严重度/尾部损失定价/EVaR风险平价"
  - "信号相关性vs PnL相关性/transverse Gram/IC交叉矩/各向同性检验"
  - "椭圆最优置信区间/EO CI/二元比例差/Wilson分数区间扩展"
  - "联合极值网络/Hüsler-Reiss/JEAM/市场信息邻接矩阵"
  - "regime稳健做市/C51分布式DQN/scenario-bandit/库存饱和"
keywords:
  - "multi-factor"
  - "quantitative-trading"
  - "scoring-system"
  - "factor-selection"
  - "A-shares"
  - "HK-stocks"
  - "US-stocks"
  - "futures"
  - "derivatives"
  - "OI"
  - "ATR"
  - "OBV"
  - "CMF"
  - "Supertrend"
  - "HMA"
  - "Donchian"
  - "DMI"
  - "MACD"
  - "realized-volatility"
  - "HAR"
  - "Log-HAR"
  - "TTM"
  - "TSFM"
  - "ensemble"
  - "VOLARE"
  - "uncertainty-quantification"
  - "conformal-prediction"
  - "block-bootstrap"
  - "tsbootstrap"
  - "confidence-interval"
  - "position-confidence"
  - "risk-gate"
  - "EnbPI"
  - "cost-aware-allocation"
  - "SciPhyRL"
  - "base-rate"
  - "directional-significance"
  - "correlation-denoising"
  - "market-breadth"
  - "eigenvector-rotation"
  - "early-warning"
  - "tail-risk"
  - "CVaR"
  - "news-sentiment"
  - "alternative-data"
  - "trend-following"
  - "spectral-mass"
  - "cost-optimal-span"
  - "triple-gate-admission"
  - "backtest-audit"
  - "purged-split"
  - "calibration"
  - "Brier-score"
  - "Winkler-score"
  - "TDA"
  - "topological-clustering"
  - "retention-mechanism"
  - "GJR-GARCH"
  - "asymmetric-volatility"
  - "Rachev-ratio"
  - "CD-DFM"
  - "characteristic-covariance"
  - "zero-shot-onboarding"
  - "critical-slowing-down"
  - "event-heterogeneity"
  - "shadow-before-swap"
  - "forward-gated-promotion"
  - "effective-sample-size"
  - "skill-attribution"
  - "quantile-crossing"
  - "KQSP"
  - "coherence-projection"
  - "passive-market-impact"
  - "fill-probability"
  - "non-execution-risk"
  - "herding"
  - "CSAD"
  - "LSV"
  - "crowding"
  - "momentum-exhaustion"
  - "market-aligned-RL"
  - "FinSMART"
  - "conformal-kelly"
  - "fractional-kelly"
  - "interval-width-sizing"
  - "MINGLE"
  - "exposure-similarity-graph"
  - "factor-graph"
  - "drawdown-budget"
  - "fractional-brownian"
  - "long-memory-drawdown"
  - "wasserstein-dro"
  - "distributionally-robust"
  - "certified-approximation"
  - "forecast-gap-attribution"
  - "shapley-attribution"
  - "CCAR"
  - "CECL"
  - "sentiment-return-gap"
  - "QLoRA"
  - "forward-IC"
  - "newey-west"
  - "sector-embeddings"
  - "cross-sectional-heterogeneity"
  - "short-term-reversal"
  - "informed-flow"
  - "LHB-seat-persistence"
  - "auto-recalibration"
  - "live-feedback-loop"
  - "online-learning-guard"
  - "hot-weight-replacement"
  - "real-time-cost-monitoring"
  - "cost-calibration"
  - "ml-portfolio-layer"
  - "learning-to-rank"
  - "rl-allocation"
  - "portfolio-scope-boundary"
  - "alternative-data-admission"
  - "satellite-data"
  - "supply-chain-data"
  - "point-in-time-validation"
  - "capability-gap-matrix"
  - "fts-benchmark"
  - "regime-gated-moe"
  - "volatility-routing"
  - "ptq-calibration"
  - "quantization-deployment-gate"
  - "alpha-beta-trigger"
  - "epistemic-covariance-shrinkage"
  - "spec-satisfaction-verification"
  - "intersectoral-imbalance"
  - "signed-network"
  - "lower-spectrum-sync"
  - "fomc-preannouncement"
  - "volatility-gate"
  - "classification-boundary-proximity"
  - "eligibility-monitorminervascore"
  - "backtest-robustness-grade"
  - "post-selection-luck"
  - "dsr-pbo-spa-mtr"
  - "kellyboost"
  - "growth-optimal-portfolio"
  - "xgboost-kelly"
  - "exact-growth-loss"
  - "loop-gain-matrix"
  - "spectral-radius"
  - "rebalancing-feedback"
  - "leveraged-etf"
  - "quadratic-risk-measure"
  - "generalized-markowitz"
  - "tangency-maxsharpe"
  - "spd-risk-matrix"
  - "option-implied-crash"
  - "iv-spread"
  - "risk-neutral-skewness"
  - "regime-dependent-predictability"
  - "systemic-risk-gnn"
  - "multiplex-network"
  - "cds-spread"
  - "contagion-pathway"
  - "cross-regime-bo"
  - "bayesian-optimisation"
  - "regime-robust-hp"
  - "hybrid-ensemble"
  - "temporally-correlated-rmt"
  - "spectral-calibration-guard"
  - "non-iid-correlation"
  - "same-day-directional"
  - "sample-size-accounting"
  - "bootstrap-ci-guard"
  - "order-flow-changepoint"
  - "bocpd"
  - "alm-garch"
  - "asymmetric-long-memory"
  - "expected-shortfall-factor-model"
  - "tail-loss-severity"
  - "signal-pnl-correlation"
  - "transverse-gram"
  - "isotropy-check"
  - "elliptically-optimal-ci"
  - "proportion-difference"
  - "joint-extremes-network"
  - "husler-reiss"
  - "jeam"
  - "regime-robust-market-making"
  - "c51-dqn"
  - "evar-risk-parity"
  - "tempered-stable"
config:
  framework: "6-category"  # or "4-layer"
  ashare_data_source: "akshare"
  us_data_source: "yfinance"
---

# Multi-Factor Scoring Quantitative Trading System

## Overview

This skill provides a complete framework for building and deploying a multi-factor scoring quantitative trading system. It evaluates stocks across six factor categories (momentum, technical indicators, volume, fundamentals, macro, sector) with customizable weights, generates buy/sell signals based on dynamic thresholds, and supports backtesting and simulated trading across A-shares, HK stocks, US stocks, and futures/derivatives on multiple timeframes (daily swing, 4H, 1H, 15M).

### Two Built-in Scoring Frameworks

This skill now supports two complementary scoring models. The user can choose one at the start of the task or combine them:

1. **6-Category Framework** (default): momentum / technical indicators / volume / fundamentals / macro / sector. Best for general equity multi-factor stock selection.
2. **4-Layer Framework** (new): sprout / volume-price / structure / confirmation. Best for short- to medium-term trend timing, especially when Open Interest (OI) data is available (futures, options, and some index/ETF contracts).

| Framework | Weight Style | Best For | Required Data |
|-----------|--------------|----------|---------------|
| 6-Category | Cross-sectional factor weights | Long-term equity factor portfolios | Price, volume, fundamentals, macro |
| 4-Layer | Sequential confirmation layers | Trend-sprout timing, futures/derivatives | Price, volume, **OI (optional)** |

When the user references the 4-layer framework, OI indicators, or veto rules (ADX<15, RSI extreme, OI divergence, high fee rate), switch to the 4-Layer Framework implementation. Otherwise, default to the 6-Category Framework.

## Core Capabilities

### 1. Multi-Factor Scoring Engine

To calculate a composite score for each stock, the system evaluates six factor categories:

**Factor Categories and Default Weights:**

| Factor Category | Default Weight | Description |
|----------------|----------------|-------------|
| Momentum | 25% | Price momentum, returns over multiple periods |
| Technical Indicators | 20% | RSI, MACD, Bollinger Bands, moving averages |
| Volume | 15% | Volume change, volume-price divergence |
| Fundamentals | 20% | P/E, P/B, ROE, revenue growth, profit margins |
| Macro Economy | 10% | Interest rates, CPI, PMI, monetary policy |
| Sector/Industry | 10% | Sector rotation, industry trends, relative strength |

**Customizing Weights:**

Users can customize factor weights by modifying the `factor_weights` dictionary in `scoring_engine.py`:

```python
factor_weights = {
    'momentum': 0.25,
    'technical': 0.20,
    'volume': 0.15,
    'fundamental': 0.20,
    'macro': 0.10,
    'sector': 0.10
}
```

Total weights should sum to 1.0.

### 2. Scoring Methodology

**Momentum Factor (25%):**
- 1-month, 3-month, 6-month returns
- Risk-adjusted momentum (return / volatility)
- Relative strength vs. benchmark

**Technical Indicators (20%):**
- RSI (14): Oversold/overbought conditions
- MACD: Trend and momentum
- Bollinger Bands: Volatility and mean reversion
- Moving averages: Trend direction (MA20, MA60, MA200)

**Volume (15%):**
- Volume change vs. 20-day average
- Volume-price divergence (price up, volume down = negative)
- Accumulation/Distribution line

**Fundamentals (20%):**
- Valuation: P/E, P/B, EV/EBITDA
- Profitability: ROE, ROA, profit margin
- Growth: Revenue growth, earnings growth
- Financial health: Debt/Equity, current ratio

**Macro (10%):**
- Interest rate trends
- Inflation (CPI, PPI)
- Economic growth (GDP, PMI)
- Monetary policy stance

**Sector (10%):**
- Sector relative strength vs. market
- Industry rotation signals
- Sector momentum

Each factor is normalized to a 0-100 score, then weighted and summed to produce a composite score.

### 3. 4-Layer Scoring Framework (萌芽 / 量价 / 结构 / 确认)

When the user asks for trend-sprout timing, OI-based filtering, or the specific 4-layer framework shown below, use this model instead of (or in addition to) the 6-category framework.

```
总满分 100 分 = L1 萌芽 55 分 + L2 量价 15 分 + L3 结构 15 分 + L4 确认 15 分
最终得分 = 各层加权得分 − 否决项扣分
```

| 层级 | 权重 | 指标 | 计算要点 | 评分方向 |
|------|------|------|---------|---------|
| **L1 萌芽** | 55% | OI变化率、ATR百分位、OBV趋势、CMF | 趋势早期放量 + 波动扩张 + 资金流确认 | 捕捉趋势萌芽 |
| **L2 量价** | 15% | CCI、Supertrend、HMA方向、量比 | 价格动量 + 趋势方向 + 成交量配合 | 确认量价共振 |
| **L3 结构** | 15% | RSI健康区、DMI(+DI/-DI)、前高突破 | 非极端 RSI + DMI 多头排列 + 价格突破前高 | 结构支撑 |
| **L4 确认** | 15% | Donchian突破、均线排列、MACD金叉 | 多周期均线顺向 + 通道突破 + 动量金叉 | 最终入场确认 |

#### L1 萌芽 (55%) — 早期趋势识别

1. **OI 变化率** (15%): 期货/期权市场使用。
   - 计算: `(OI_t − OI_t-5) / OI_t-5 × 100%`
   - 加分: OI 增长率 > 5%（资金流入）
   - 扣分: OI 增长率 < −5%（资金流出）
   - 无 OI 数据的股票场景: 用成交量 5 日增长率替代

2. **ATR 百分位** (15%): 衡量波动率处于近期什么位置。
   - 计算: 当前 ATR(14) 在过去 60 天 ATR 中的百分位
   - 加分: ATR 百分位 > 60%（波动扩张，突破在即）
   - 扣分: ATR 百分位 < 20%（盘整，无方向）

3. **OBV 趋势** (15%): 量价累积趋势。
   - 计算: OBV 斜率（线性回归 10 日）
   - 加分: OBV 斜率 > 0 且价格同步新高
   - 扣分: OBV 斜率 < 0 或价格与 OBV 顶背离

4. **CMF (Chaikin Money Flow)** (10%): 资金流向。
   - 计算: CMF(20) = 累计(ADL) / 累计(Volume)
   - 加分: CMF > 0.05
   - 扣分: CMF < −0.05

#### L2 量价 (15%) — 量价共振

1. **CCI** (4%): 商品通道指数。
   - 加分: CCI(14) 在 +100 上方（强势）或从 −100 下方回升（超卖反弹）
   - 扣分: CCI 在 +200 以上（超买）或 −200 以下（极度弱势）

2. **Supertrend** (4%): 趋势跟踪。
   - 加分: 收盘价在 Supertrend 线上方且方向向上
   - 扣分: 收盘价在 Supertrend 线下方

3. **HMA 方向** (4%): Hull Moving Average 方向。
   - 加分: HMA(16) 斜率向上且价格在 HMA 上方
   - 扣分: HMA 斜率向下

4. **量比** (3%): 当前成交量 / 过去 20 日平均成交量。
   - 加分: 量比 > 1.5
   - 扣分: 量比 < 0.5

#### L3 结构 (15%) — 结构支撑

1. **RSI 健康区** (5%): RSI(14) 处于 40-70 的健康区间。
   - 加分: 40 < RSI < 70
   - 扣分: RSI > 80（超买）或 RSI < 30（超卖）
   - 否决项: RSI 极端 30 以下或 80 以上，额外扣 20 分（见否决项）

2. **DMI(+DI / -DI)** (5%): 趋向指标。
   - 加分: +DI > −DI 且 ADX > 20
   - 扣分: +DI < −DI

3. **前高突破** (5%): 当前价格突破过去 20 日高点。
   - 加分: 收盘价 > 过去 20 日最高价 × 0.995
   - 扣分: 收盘价 < 过去 10 日最低价

#### L4 确认 (15%) — 最终确认

1. **Donchian 突破** (5%): 价格突破 Donchian 通道上轨。
   - 加分: 收盘价 > Donchian(20) 上轨
   - 扣分: 收盘价 < Donchian(10) 下轨

2. **均线排列** (5%): 短期、中期、长期均线多头排列。
   - 加分: MA5 > MA20 > MA60
   - 扣分: MA5 < MA20 < MA60

3. **MACD 金叉** (5%): DIF 上穿 DEA。
   - 加分: MACD 柱状线由负转正或最近 3 日内出现金叉
   - 扣分: MACD 柱状线持续缩小且 DIF 在 DEA 下方

### 4. Veto Rules (否决项)

After calculating the 4-layer composite score, apply the following veto deductions. The final score cannot fall below 0.

| Veto Item | Trigger | Penalty | Notes |
|-----------|---------|---------|-------|
| **ADX too low** | ADX(14) < 15 | −20 | Trend strength too weak; avoid entering |
| **RSI extreme** | RSI(14) < 30 or RSI(14) > 80 | −20 | Overbought/oversold condition; wait for reversion |
| **OI divergence** | Price makes new high but OI decreases, or vice versa | −20 | Smart money disagreement; requires futures OI data |
| **High fee rate** | Estimated transaction fee rate > 0.05% | −10 | Excessive cost for short-term trades |

**Veto application logic:**

1. Calculate raw 4-layer score (0-100).
2. Check each veto condition. If triggered, subtract the corresponding penalty.
3. Final score = max(0, raw_score − total_veto_penalty).
4. Use the final score for signal generation and position sizing.

**Important:** Veto rules are applied only in the 4-layer framework. If using the 6-category framework, the existing risk management thresholds (stop loss, take profit) and score distribution rules apply instead.

### 5. Dynamic Threshold Trading Signals

**Buy Signal (Add to Position):**
- Composite score rises above the 80th percentile of the universe
- Or score improves by >20 points from previous period
- Additional condition: score > 70 (out of 100)

**Sell Signal (Reduce/Clear Position):**
- Composite score falls below the 20th percentile of the universe
- Or score declines by >20 points from previous period
- Additional condition: score < 30 (out of 100)

**Position Sizing:**

Position size is proportional to the composite score:

```
Position Size (%) = (Composite Score - 50) / 50 * Max_Position_Size
```

Example: If max position size is 10% and score is 80, position size = (80-50)/50 * 10% = 6%.

### 6. Multi-Market Support

**A-Shares (China):**
- Data source: `akshare` library
- Trading hours: 9:30-11:30, 13:00-15:00 (Beijing time)
- T+1 settlement, 10% price limit (main board)
- Account: Required (user may provide access)

**HK Stocks:**
- Data source: `akshare`, `yfinance`
- Trading hours: 9:30-12:00, 13:00-16:00 (Hong Kong time)
- No price limit, T+2 settlement

**US Stocks:**
- Data source: `yfinance`, `akshare`
- Trading hours: 9:30-16:00 (EST), pre/post market available
- No price limit, T+2 settlement

**Futures / Derivatives (for 4-Layer Framework):**
- Data source: `akshare` futures module, `yfinance` for commodity/Index futures
- OI (Open Interest) data: typically available only for futures/options contracts; for single stocks, use volume growth as a proxy
- Example symbols: `IF2506.CCFX` (CSI 300 futures), `RB2510.SHF` (rebar futures), `GC=F` (COMEX gold)
- Fee rate: futures commission rates vary by broker; use actual rate in `VETO_RULES['high_fee_rate']`
- 4-layer framework is best suited for liquid index futures, commodity futures, and ETF options

**Data Availability Notes for OI:**
- A-share stocks do not publish real-time Open Interest. When running the 4-layer framework on A-shares, the `oi_change_rate` factor should be replaced by `volume_5d_growth_rate` or `turnover_change_rate`.
- For HK and US single stocks, OI is generally unavailable; use volume-based proxies.
- For futures/options contracts, OI is usually available in end-of-day or real-time market data feeds.

### 7. Multi-Timeframe Support

The system supports four timeframes:

| Timeframe | Use Case | Indicator Parameters |
|-----------|----------|---------------------|
| Daily | Swing trading (hold 5-20 days) | MA20, MA60, MACD(12,26,9) |
| 4H | Medium-term trend | MA50, MA200, RSI(14) |
| 1H | Short-term entries | MA20, Bollinger Bands(20,2) |
| 15M | Intraday timing | MA10, RSI(14), volume spikes |

Each timeframe has its own scoring calculation. Signals are generated by combining timeframes (e.g., daily score >70 AND 4H score >60 = strong buy).

### 8. Workflow

**Step 1: Data Collection**

To collect market data for scoring:

```python
from data_loader import MultiMarketDataLoader

loader = MultiMarketDataLoader()
data = loader.load_data(
    symbols=['600519.SH', '000858.SZ', 'AAPL', '0700.HK'],
    start_date='2024-01-01',
    end_date='2024-12-31',
    timeframe='daily'  # or '4h', '1h', '15m'
)
```

**Step 2: Calculate Factor Scores**

To calculate scores for each stock:

```python
from scoring_engine import MultiFactorScorer

scorer = MultiFactorScorer(factor_weights={
    'momentum': 0.25,
    'technical': 0.20,
    'volume': 0.15,
    'fundamental': 0.20,
    'macro': 0.10,
    'sector': 0.10
})

scores = scorer.calculate_scores(data)
```

**Step 3: Generate Trading Signals**

To generate buy/sell signals based on dynamic thresholds:

```python
from signal_generator import SignalGenerator

generator = SignalGenerator(
    buy_threshold_percentile=80,
    sell_threshold_percentile=20,
    score_improvement_threshold=20
)

signals = generator.generate_signals(scores, historical_scores)
```

**Step 4: Backtest**

To backtest the strategy:

```python
from backtest import BacktestEngine

engine = BacktestEngine(
    initial_capital=100000,
    commission=0.0003,  # 0.03%
    slippage=0.001  # 0.1%
)

results = engine.run_backtest(data, signals, scores)
engine.print_results()
engine.plot_results()
```

**Step 5: Simulate Trading**

To run simulated trading:

```python
from simulated_broker import SimulatedBroker

broker = SimulatedBroker(initial_capital=100000)
broker.execute_signals(signals, data)
broker.print_portfolio_summary()
```

### 9. File Structure

To use this skill, create the following files:

```
multi_factor_scoring/
├── data_loader.py          # Multi-market data loading (A-shares, HK, US)
├── scoring_engine.py       # Multi-factor scoring calculation
├── signal_generator.py     # Dynamic threshold signal generation
├── backtest.py             # Backtest engine
├── simulated_broker.py    # Simulated trading execution
├── visualization.py        # Plotting and reporting
├── config.py               # Configuration (weights, thresholds, symbols)
└── main.py                 # Main execution script
```

### 10. Dependencies

To install required libraries:

```bash
pip install pandas numpy matplotlib seaborn ta akshare yfinance scikit-optimize
```

**Key Libraries:**
- `pandas`, `numpy`: Data manipulation
- `matplotlib`, `seaborn`: Visualization
- `ta`: Technical indicators
- `akshare`: A-share and HK stock data
- `yfinance`: US stock data
- `scikit-optimize`: Parameter optimization (optional)

### 11. Configuration Example

To customize the strategy, edit `config.py`:

```python
# Factor weights (must sum to 1.0)
FACTOR_WEIGHTS = {
    'momentum': 0.25,
    'technical': 0.20,
    'volume': 0.15,
    'fundamental': 0.20,
    'macro': 0.10,
    'sector': 0.10
}

# Trading universe
SYMBOLS = {
    'ashare': ['600519.SH', '000858.SZ', '601318.SH'],  # Moutai, Wuliangye, Ping An
    'hk': ['0700.HK', '0941.HK', '9988.HK'],  # Tencent, China Mobile, Alibaba
    'us': ['AAPL', 'MSFT', 'GOOGL']
}

# Timeframes to use
TIMEFRAMES = ['daily', '4h', '1h', '15m']

# Signal generation thresholds
BUY_THRESHOLD_PERCENTILE = 80
SELL_THRESHOLD_PERCENTILE = 20
SCORE_IMPROVEMENT_THRESHOLD = 20  # points

# Risk management
MAX_POSITION_SIZE = 0.10  # 10% per stock
MAX_SECTOR_EXPOSURE = 0.30  # 30% per sector
STOP_LOSS = 0.08  # 8% stop loss
TAKE_PROFIT = 0.20  # 20% take profit
```

**4-Layer Framework Config Example:**

```python
# 4-Layer scoring framework (for trend-sprout timing / futures)
SCORING_FRAMEWORK = "4-layer"

LAYER_WEIGHTS = {
    'sprout': 0.55,       # L1 萌芽
    'volume_price': 0.15, # L2 量价
    'structure': 0.15,    # L3 结构
    'confirmation': 0.15  # L4 确认
}

# L1 萌芽 indicators
SPROUT_FACTORS = {
    'oi_change_rate': 0.15,      # OI 变化率 (stocks: use volume growth as proxy)
    'atr_percentile': 0.15,      # ATR 百分位
    'obv_trend': 0.15,           # OBV 趋势
    'cmf': 0.10                 # Chaikin Money Flow
}

# L2 量价 indicators
VOLUME_PRICE_FACTORS = {
    'cci': 0.04,                 # CCI(14)
    'supertrend': 0.04,          # Supertrend direction
    'hma_direction': 0.04,       # HMA(16) direction
    'volume_ratio': 0.03        # 量比
}

# L3 结构 indicators
STRUCTURE_FACTORS = {
    'rsi_health_zone': 0.05,     # RSI(14) 40-70 zone
    'dmi_plus_minus_di': 0.05,   # DMI +DI/-DI spread
    'new_high_breakout': 0.05    # Breakout above 20-day high
}

# L4 确认 indicators
CONFIRMATION_FACTORS = {
    'donchian_breakout': 0.05,   # Donchian channel breakout
    'ma_alignment': 0.05,        # MA5 > MA20 > MA60
    'macd_golden_cross': 0.05   # MACD golden cross
}

# Veto rules (deducted from raw 4-layer score)
VETO_RULES = {
    'adx_too_low': {'trigger': 'ADX(14) < 15', 'penalty': -20},
    'rsi_extreme': {'trigger': 'RSI(14) < 30 or RSI(14) > 80', 'penalty': -20},
    'oi_divergence': {'trigger': 'Price new high but OI decreases', 'penalty': -20},
    'high_fee_rate': {'trigger': 'fee_rate > 0.0005', 'penalty': -10}
}

# 4-layer framework thresholds
LAYER_BUY_THRESHOLD = 70
LAYER_SELL_THRESHOLD = 30
```

### 12. Output and Reporting

The system generates the following outputs:

**Trading Signals:**
- Current buy/hold/sell recommendations for each stock
- Composite scores and factor breakdowns
- Signal strength (weak/moderate/strong)

**Portfolio:**
- Current positions and scores
- P&L for each position
- Portfolio composite score

**Performance:**
- Backtest results (returns, Sharpe ratio, max drawdown)
- Benchmark comparison (CSI 300, Hang Seng, S&P 500)
- Factor contribution analysis

**Visualization:**
- Score heatmap (stocks × factors)
- Portfolio composition pie chart
- Equity curve with benchmark
- Factor exposure breakdown

## 13. Latest Research Integration (2026 arXiv Papers)

This skill now incorporates cutting-edge research from 12 top arXiv papers (May–July 2026). These features are enabled by default and can be toggled in `scoring_engine.py`, `volatility_forecaster.py`, `uncertainty_quantification.py`, and `simulated_broker.py`.

### 13.1 Market Impact Model (arXiv:2606.24019)

**Paper:** "Empirical Confirmation of the Square-Root Law of Market Impact in U.S. Large-Cap Equity"

**Implementation:** Added to `scoring_engine.py` as `_calculate_market_impact_adjustment()`

**Square-Root Law:**
```
Market Impact ∝ √(Q / V_D)
```
Where:
- Q = Order size (shares)
- V_D = Daily trading volume (shares)

**Usage:**
```python
scorer = MultiFactorScorer(
    enable_market_impact=True  # Enable market impact adjustment
)

# Calculate scores with position sizes (for impact adjustment)
position_sizes = {'600519.SH': 1000, '000858.SZ': 500}
scores = scorer.calculate_scores(data, fundamentals, macro, position_sizes)
```

**Effect:** High market impact orders (large relative to daily volume) receive a score penalty (up to 30% reduction) to account for execution difficulty.

---

### 13.2 Dynamic Transaction Cost Optimization (arXiv:2606.21784)

**Paper:** "KineticSim: A Lightweight, High-Performance Execution Engine for Real-Time Market Simulators"

**Implementation:** Added to `simulated_broker.py` as `_calculate_dynamic_commission()` and `_calculate_dynamic_slippage()`

**Features:**
1. **Dynamic Commission:** Adjusts commission based on:
   - Order size relative to daily volume (square-root law)
   - Market volatility (higher vol = higher commission)
   - Caps at 3x base commission

2. **Dynamic Slippage:** Adjusts slippage based on:
   - Order size vs. liquidity
   - Caps at 1% slippage

**Usage:**
```python
broker = SimulatedBroker(
    initial_capital=100000,
    enable_dynamic_costs=True  # Enable dynamic cost optimization
)

# Execute signals (pass data for dynamic cost calculation)
broker.execute_signals(signals, data)
```

**Effect:** Larger orders in illiquid stocks incur higher transaction costs, reducing unrealistic profits in backtests.

---

### 13.3 Adaptive Regime Detection (arXiv:2606.23596)

**Paper:** "Anatomy of the Market: A Body-Tail Test of Factor Models"

**Implementation:** Added to `scoring_engine.py` as `_detect_regime()` and `_apply_regime_adjustment()`

**Detected Regimes:**
- `'bull'`: Low volatility, positive returns → Boost momentum + technical factors
- `'bear'`: High volatility, negative returns → Boost fundamental + macro factors
- `'normal'`: Moderate volatility/returns → Balanced weights
- `'crisis'`: Extreme volatility → Boost volume + sector factors (defensive)

**Usage:**
```python
scorer = MultiFactorScorer(
    enable_regime_detection=True  # Enable regime detection
)

# Regime is automatically detected during calculate_scores()
scores = scorer.calculate_scores(data, fundamentals, macro)

print(f"Current regime: {scorer.current_regime}")
print(f"Regime confidence: {scorer.regime_confidence:.2f}")
```

**Effect:** Factor weights dynamically adjust based on market regime, improving performance across different market conditions.

---

### 13.4 Robust Bayesian Portfolio Selection (arXiv:2606.24212)

**Paper:** "Path Space Robust Bayesian Portfolio Selection"

**Status:** ⚠️ **Disabled by default** (requires >16GB RAM for Kalman filter optimization)

**To Enable:**
```python
scorer = MultiFactorScorer(
    enable_robust_bayesian=True  # Enable Robust Bayesian (requires cloud GPU)
)
```

**Note:** This feature is computationally intensive. For your hardware (i3-4170 + 4GB RAM), we recommend using cloud GPU (Google Colab, AWS, etc.) to run this module.

---

### 13.5 Excluded Papers (Not Relevant)

The following papers were excluded from integration:
- **arXiv:2606.23070, arXiv:2606.21769**: AMM dynamic fees (cryptocurrency, not stocks)
- **arXiv:2605.23007**: MadEvolve (LLM evolution, requires >16GB RAM)
- **arXiv:2605.05580, arXiv:2605.12532**: Multi-agent frameworks (requires >16GB RAM)

---

### 13.6 Realized-Volatility Forecasting: Log-HAR + TTM Equal-Weight Ensemble (arXiv:2607.05291)

**Paper:** "Forecasting Realized Volatility with Time Series Foundation Models: A Comparison with Econometric Benchmarks" — Brini (2026)

**Why this matters for your 5-factor WQUANT system:** In the 波动率 (volatility) dimension, the instinct is to reach for a large time-series foundation model (TSFM). This paper shows that is the wrong instinct.

#### Key empirical findings (VOLARE dataset, 50 assets, 3 horizons)

| Finding | Implication for WQUANT |
|---------|------------------------|
| 9 zero-shot TSFMs vs 8 econometric benchmarks (HAR family) — **no uniform win** for foundation models | Don't assume "bigger model = better volatility forecast" |
| Only **Tiny Time Mixers (TTM)** — a <1M-param model — beats Log-HAR at every horizon, by a **narrow margin** | A tiny model is enough; skip the heavyweights |
| Short-horizon gains come mostly from **better scale calibration** (Mincer-Zarnowitz), not better volatility-dynamics modelling | The "edge" is mostly debiasing the level/scale, not skill |
| **Equal-weight TTM + Log-HAR ensemble** enters the Model Confidence Set (MCS) for **98–100%** of assets — more often than either alone | Ensemble >> single best model; no need to pick per-asset winner |
| Architecture choice matters more than foundation-vs-econometric choice | Pick the right small model, not "a foundation model" |

#### Implementation (in `scripts/volatility_forecaster.py`)

Three components, composable:

1. **`LogHAR`** — log-Heterogeneous Autoregressive realized-volatility forecaster (Corsi 2009, log spec).
   - `log(RV_t) = b0 + b_d·log(RV_{t-1}) + b_w·log(mean RV_{t-1..t-5}) + b_m·log(mean RV_{t-1..t-22}) + e_t`
   - RV computed from daily (log) returns: `RV_t ≈ ret_t²` (use intraday bars when available for the exact `Σ r²`).
   - Multi-step `h`-day forecast by recursion. OLS via `np.linalg.lstsq`.

2. **`TTMForecaster`** — IBM TinyTimeMixer, zero-shot, lightweight (<1M params).
   - Package: `pip install granite-tsfm` (provides `tsfm_public`); model `ibm/TTM`.
   - Zero-shot: no fine-tuning. Runs on CPU; fits the low-RAM machine.
   - Loaded **lazily** and **only if enabled** — the skill works without it.

3. **`EnsembleVolForecaster`** — the durable result:
   - `RV_forecast_h = 0.5 · LogHAR_h + 0.5 · TTM_h`
   - **Graceful degradation**: if TTM is unavailable (package missing / load fails), it falls back to Log-HAR only and sets `ttm_available = False`.
   - Optional **Mincer-Zarnowitz recalibration** (`recalibrate=True`): removes level/scale bias using in-sample LogHAR errors (no lookahead into the forecast target).

**Mapping to the volatility dimension (0–100 score):**
`volatility_score_from_forecast()` returns the percentile of the h-day-ahead forecasted RV within the trailing 60-day distribution. Semantics match the 4-Layer **L1 ATR-percentile**: higher future volatility ⇒ higher score (vol expansion = breakout opportunity). This makes it a drop-in enhancement for L1's volatility read, or the standalone 波动率 factor in a 5-factor system.

#### Usage

```python
from volatility_forecaster import EnsembleVolForecaster, realized_variance, volatility_score_from_forecast

# From daily returns (or pass RV directly with as_rv=True)
ef = EnsembleVolForecaster(use_ttm=True, recalibrate=False)
forecast_rv = ef.forecast(daily_returns, h=5)          # 5-day-ahead RV
score = volatility_score_from_forecast(forecast_rv, realized_variance(daily_returns))
print(f"TTM used: {ef.ttm_available}, vol score: {score:.1f}")
```

**Plug into the scorer (opt-in, config-driven):**

```python
# config.py
ENABLE_VOL_FORECAST = True    # adds a 'volatility' column to scores
VOL_HORIZON = 5               # 1 (daily) / 5 (weekly) / 22 (monthly)
VOL_USE_TTM = True            # needs `pip install granite-tsfm`
VOL_CONTEXT_LENGTH = 64
VOL_RECALIBRATE = False       # Mincer-Zarnowitz scale debiasing

# scoring_engine.py
scorer = MultiFactorScorer(enable_vol_forecast=True)   # reads config by default
scores = scorer.calculate_scores(data)
# scores['600519.SH']['volatility']  -> 0-100 volatility-dimension score
```

**Integration paths:**
- **WQUANT 5-factor (趋势/成交量/市场宽度/资金流向/波动率):** use `scores[symbol]['volatility']` directly as the 波动率 dimension.
- **4-Layer L1 萌芽:** replace/augment the ATR-percentile sub-score with this forecast-based percentile for a forward-looking volatility read (current ATR = now; this = next h days).

**Caveats (from the paper):**
- TTM is **not** best on every asset — the ensemble, not TTM alone, is the robust choice.
- At the monthly horizon a genuine informational gain remains; at short horizons most of the gain is scale calibration.
- Validate `TTMForecaster` output on your machine once `granite-tsfm` is installed — the `tsfm_public` pipeline column names can vary across versions (handled defensively in code).

---

### 13.7 Distribution-Free Uncertainty Quantification: Bootstrap + Conformal CIs for Signals (arXiv:2607.06690)

**Paper:** "tsbootstrap: Distribution-Free Uncertainty Quantification and Conformal Prediction for Time Series" — Gilda (2026)

**Why this matters for your signals:** A point forecast (factor return, forecasted volatility, composite score) tells you *where*, never *how sure*. Sizing positions off a point estimate that sits inside the noise band is the classic risk trap. This module attaches a **calibrated confidence interval** to each signal, then turns interval width into a **position-confidence multiplier** and a **risk gate**.

#### Key empirical findings

| Finding | Implication for WQUANT |
|---------|------------------------|
| The **IID bootstrap undercovers sharply** under serial dependence | Never quantify a serially-dependent signal (returns, RV) with an IID bootstrap — intervals will be too tight and you'll over-size |
| **Dependence-aware** resampling (block / sieve) restores coverage near nominal; sieve nearest under short-memory linear dependence | Default to a **moving-block** bootstrap for financial signals |
| **Conformal calibration** gives a finite-sample coverage guarantee; adaptive variants (**EnbPI / ACI / NexCP / AgACI**) hold coverage on drifting streams | Use conformal for forecast prediction intervals; adaptive variants when the stream drifts |
| One typed API combines a dependence-aware resampling engine with an adaptive conformal layer | Single mental model: pick a *method spec*, get calibrated intervals |

#### Implementation (in `scripts/uncertainty_quantification.py`)

Distribution-free, with the same graceful-fallback pattern as the volatility module:

1. **`moving_block_bootstrap` / `auto_block_length`** — dependence-aware resampler. Block length picked from the first insignificant ACF lag (2/√n band) with an n^(1/3) floor — the block must span the memory of the series to restore coverage.
2. **`bootstrap_ci`** — distribution-free CI for *any* statistic (default: mean). **PRIMARY path** uses `tsbootstrap` `MovingBlock(block_length="auto")` (Politis–White) if installed; **FALLBACK** is the pure-numpy moving-block resampler. The statistic + percentile interval are always computed here, so results are correct regardless of backend.
3. **`conformal_halfwidth`** — split-conformal half-width `Q_{⌈(n+1)(1-α)⌉/n}(|residuals|)`; ≥ (1−α) marginal coverage under exchangeability, degrades gracefully on dependent streams (use block/adaptive conformal via `tsbootstrap.uq` for strict coverage).
4. **`position_confidence`** — maps relative CI width to a sizing multiplier: `clip( 1/(1 + k·rel_width), floor, 1 )`. Narrow CI ⇒ near 1 (full size); wide CI ⇒ near `floor` (shrink).
5. **`risk_gate`** — significance / risk-threshold decision on an expected-return CI. If the CI straddles zero the edge is indistinguishable from noise → veto (or scale down).
6. **`quantify_signal`** — one-call bundle: CI + confidence + risk gate.

**Install for the primary (dependence-aware) path:** `pip install tsbootstrap` (MIT, v0.6.1). Without it the module runs on numpy alone (`backend="numpy-fallback"`).

#### Usage

```python
from uncertainty_quantification import quantify_signal, signal_confidence_interval, position_confidence

# CI on the mean of a signal (factor returns, forecasted RV, ...)
ci = signal_confidence_interval(daily_returns, alpha=0.10)   # 90% CI, moving-block
# {'point':..., 'lower':..., 'upper':..., 'rel_width':..., 'backend':...}

conf = position_confidence(ci['rel_width'])                  # -> [0.30, 1.0] sizing multiplier

bundle = quantify_signal(daily_returns, alpha=0.10, direction="long", require_significant=True)
# bundle['confidence'], bundle['risk_gate']['significant'/'veto'/'scale']
```

**Plug into the scorer (opt-in, config-driven):**

```python
# config.py
ENABLE_UNCERTAINTY = True     # adds confidence/ci_low/ci_high/edge_significant/risk_scale columns
UQ_ALPHA = 0.10               # (1 - alpha) = 90% intervals
UQ_N_BOOTSTRAPS = 500
UQ_CONF_FLOOR = 0.30
UQ_REQUIRE_SIGNIFICANT = False  # True -> veto (scale->0) when the return CI straddles zero

# scoring_engine.py
scorer = MultiFactorScorer(enable_uncertainty=True)   # reads config by default
scores = scorer.calculate_scores(data)
# scores['600519.SH']['confidence']       -> position-sizing multiplier [0.30, 1]
# scores['600519.SH']['edge_significant'] -> True if CI on mean return excludes 0
```

**Integration paths:**
- **Position sizing:** multiply your target weight by `confidence` (or `risk_scale`). Precise signals get full size; noisy signals get shrunk — a distribution-free alternative to ad-hoc conviction weighting.
- **Risk-control threshold:** gate entries on `edge_significant` (CI excludes zero). Combine with the 4-Layer veto rules as an extra "signal is real, not noise" filter.
- **Volatility dimension:** wrap the Log-HAR + TTM forecast (§13.6) with `conformal_halfwidth` on its in-sample residuals to publish a *prediction interval* on next-h-day RV, not just a point.

**Caveats (from the paper):**
- The **IID bootstrap is the wrong default** for dependent signals — always use the moving-block (or sieve) path. The module defaults to moving-block for this reason.
- Split conformal assumes exchangeability; on strongly drifting streams prefer adaptive conformal (EnbPI/ACI/NexCP/AgACI) via `tsbootstrap.uq`.
- Wider `n_bootstraps` = smoother intervals but slower; 500 is a good balance for per-symbol scoring.

---

### 13.8 This-Week arXiv Integration (2026-07-14 ~ 2026-07-18)

Crawled the arXiv **q-fin** recent listing (announcements 2026-07-14 → 2026-07-17) plus cross-listings; scanned 50+ titles and selected 6 with a direct, non-speculative mapping to this skill's modules. Each adds a concrete signal/factor or strengthens an existing module. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6/§13.7.

#### 13.8.1 Signal→Cost-Aware Multi-Period Allocation (arXiv:2607.15195)

**Paper:** "SciPhy Reinforcement Learning for Portfolio Optimization" — Halperin & Itkin (2026-07-16)

**Key findings:** Formulates portfolio optimization as continuous-time Scientific Physics-Informed RL (SciPhy-RL). A pathwise HJB is solved via PINN in a *single offline sweep* (no value/policy iteration). The control is recast from a continuous trading rate to a **discrete target holding**, so signal-implied positions are reached immediately, while execution cost is priced with a microstructure-grounded quadratic price-impact model. On a 14-asset ETF universe with an engineered oracle signal, the learned Gibbs policy yields substantial **out-of-sample Sharpe improvement** over static/myopic baselines, with strictly controlled volatility and turnover.

**Framework mapping:** Strengthens the **Position Sizing** block (§5) and the dynamic-cost module (§13.2). Current sizing is a single-period linear rule `size = (score-50)/50*max`; this paper turns a *given signal* into an optimal **cost-aware, multi-period holding path**.

**Signal design:** Add `cost_aware_allocate(scores, cost_model)` to `simulated_broker.py`:
- Input: composite scores (signal quality) + quadratic price-impact cost estimate (from §13.2).
- Output: discrete target weights per asset, solved offline (PINN/HJB) once per rebalance, then applied as target holdings.
- Feed the current linear sizing in as the *signal* to this allocator, not as the final weight.
- Risk control: cap turnover (paper shows controlled turnover) and bound volatility using the §13.6 forecast as the vol constraint.

**Caveat:** PINN/HJB solve is offline + compute-heavy; default **OFF** (same guidance as §13.4). The portable takeaway is the **discrete-target-holding recast** — prefer it over continuous trading-rate control in backtests to avoid execution look-ahead.

---

#### 13.8.2 Base-Rate-Honest Significance Test for ML Forecast Signals (arXiv:2607.12248)

**Paper:** "When Directional Accuracy Lies: A Base-Rate-Honest Benchmark for LoRA-Adapted TimesFM on Equity Forecasting" — Cheung (2026-07-15)

**Key findings:** Directional-accuracy metrics for time-series foundation models (TimesFM, LoRA-adapted) on equity forecasting are misleading when the market's up/down **base rate** is ignored. A model can post high "directional accuracy" yet add no value vs a naive base-rate classifier. Directly reinforces the §13.6 warning that TSFMs are not automatically superior.

**Framework mapping:** Strengthens the **Uncertainty Quantification** module (§13.7), specifically `edge_significant` and `risk_gate`. Adds a base-rate-honest layer on top of the moving-block CI.

**Signal design:** Extend `uncertainty_quantification.py` with `base_rate_honest_significance()`:
- Compute the market's empirical up/down base rate `p0` over the trailing window.
- For a directional ML signal, test whether its hit rate `p̂` exceeds `p0` by more than the CI half-width allows: significant only if `p̂_lower > p0`.
- Feed into `risk_gate`: if the directional signal is **not** base-rate-honest-significant, push `risk_scale` toward floor (don't size on a signal that beats chance only by noise).
- Guards the volatility forecast (§13.6) and any TSFM-based factor from being over-trusted on directional calls.

**Caveat:** Base rate must use the **same labeling horizon** as the signal (next-day vs next-5d up differ). Mismatch → false significance.

---

#### 13.8.3 Denoised Correlation-Breadth Factor (arXiv:2607.10297)

**Paper:** "Recovering Structural Organization in Noisy Correlation Networks Using Financial Systems as a Testbed" — Ansari, Jain & Iyer (2026-07-14)

**Key findings:** Financial correlation matrices are noisy; structural organization (blocks/clusters) can be recovered from noisy correlation networks via a denoising method. The recovered structure is a more stable basis for breadth/sector-comovement than raw correlations.

**Framework mapping:** Strengthens the **Sector/Industry** factor (§2) and the **regime-detection** input (§13.3). Supplies a denoised correlation matrix for breadth and sector-rotation reads.

**Signal design:** Add `denoised_correlation_breadth(prices)` to `scoring_engine.py`:
- Build the trailing correlation matrix from returns, denoise (recover block structure), then compute **market breadth** = fraction of assets with positive denoised comovement to the market eigenvector, and **sector coherence** = intra-cluster correlation strength.
- Use breadth as a regime input (`crisis` when breadth collapses) and as a sector-factor sub-score.
- Replaces naive equal-weight breadth with a structure-aware read → less whipsaw in regime calls.

**Caveat:** Denoising window must be long enough to estimate the correlation block structure; short windows → unstable clusters. Use **≥ 60 observations**.

---

#### 13.8.4 Leading Indicator for Crisis Regime: Eigenvector-Rotation Early-Warning (arXiv:2607.11935)

**Paper:** "Eigenvector rotation precedes eigenvalue-based early-warning signals: a TVP-Kalman approach to detecting critical transitions" — Ngueuleweu (2026-07-15)

**Key findings:** In systems approaching a critical transition, the **rotation of eigenvectors** (loadings) *leads* the eigenvalue-based early-warning signals. A time-varying-parameter Kalman filter detects this rotation earlier than traditional variance/eigenvalue metrics.

**Framework mapping:** Strengthens **Adaptive Regime Detection** (§13.3), adding an *early-warning* layer that flips `crisis` detection from reactive (volatility spike) to **leading** (eigenvector rotation in the return covariance).

**Signal design:** Add `covariance_early_warning(returns)` to `scoring_engine.py` (feeds `_detect_regime()`):
- Track the *rate of eigenvector rotation* of the rolling covariance via TVP-Kalman (or a cheap proxy: week-over-week change in top-PC loadings).
- When rotation accelerates beyond a trailing threshold while eigenvalues are still calm → raise `crisis_warning=True` (leading indicator), tightening the 4-Layer veto / shrinking `risk_scale` **before** vol explodes.
- Combine with §13.3: rotation-warning promotes a defensive weight tilt (volume + sector) earlier.

**Caveat:** TVP-Kalman is the heavy part; default to the **proxy** (top-PC loading change), full Kalman opt-in.

> ⚠️ **Partially superseded — read §13.10.2 before using this as a leading indicator.** arXiv:2607.27070 (2026-07-29) shows the entire critical-slowing-down family (variance, AC(1), eigenvalue **and** eigenvector-rotation) is **event-heterogeneous**: it fires on endogenous-buildup cascades but is structurally silent on exogenous shocks. Treat this subsection's output as a population-level prior with a capped effect on `risk_scale`, never as the sole tail defence. See constraint #31.

---

#### 13.8.5 Fat-Tail-Aware Risk Gate (arXiv:2607.10810)

**Paper:** "Diachronic Sample Integration: Robust Tail-Risk Estimation with Generative Models" — Zhao et al. (2026-07-14)

**Key findings:** Standard tail-risk estimates understate risk when the sample is non-stationary; a *diachronic* (time-aware) sample-integration with generative models gives more robust tail-risk (VaR/CVaR) estimates than i.i.d. historical sampling.

**Framework mapping:** Strengthens the **Uncertainty Quantification** risk gate (§13.7) and drawdown control. Augments `risk_gate` with a fat-tail-aware CVaR check that respects time structure — pairs naturally with the moving-block bootstrap in §13.7 (which already forbids IID resampling).

**Signal design:** Extend `uncertainty_quantification.py` with `tail_risk_gate(returns, alpha)`:
- Estimate CVaR using **time-aware (block/diachronic)** sampling, not i.i.d. historical.
- If CVaR (scaled to position) breaches the user's loss budget → veto/scale-down the position even when the point signal is positive.
- Reuses the moving-block backend from §13.7 (no IID), consistent with the no-IID rule (constraint #11).

**Caveat:** Generative tail-model is opt-in (compute); the time-aware block-CVaR is the default and needs no ML.

---

#### 13.8.6 News-Sentiment Alternative Factor (arXiv:2607.13968)

**Paper:** "Measuring Sentiment News with Transformer-Based Language Models" — Mavillonio et al. (2026-07-16)

**Key findings:** Transformer-based LMs measure news sentiment reliably; a news-sentiment score is a tradable alternative-data signal that leads price action when integrated as a factor.

**Framework mapping:** Adds an **alternative-data** input to the **Fundamentals** factor (§2) / composite score — a news-sentiment sub-score, distinct from the price/volume technical factors.

**Signal design:** Add `news_sentiment_score(news_texts)` (pluggable; default = transformer sentiment score, cached daily):
- Map sentiment ∈ [-1, 1] to a 0–100 sub-score; blend into the composite with a small weight (e.g., 5% of the fundamentals bucket, or a standalone alt-data column).
- Use as a *confirmation* overlay: strongly negative news-sentiment can apply a soft veto on buy signals (narrative risk), without replacing the price-based 4-Layer score.
- For crypto/derivatives, pair with on-chain sentiment (arXiv:2607.15258 "Decoding Market Emotion from Blockchain Activity") as a crypto-specific sentiment factor.

**Caveat:** News sentiment is slow vs price; treat as a **low-frequency overlay**, not an intraday signal. Avoid double-counting with momentum.

---

### 13.9 This-Week arXiv Integration (2026-07-20 ~ 2026-07-24)

Crawled the arXiv **q-fin** recent listing (announcements 2026-07-20 → 2026-07-24, 64 papers) plus cross-listings; scanned all titles and selected 6 with a direct, non-speculative mapping to this skill's modules. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.8. This week's theme is **evaluation honesty + trend theory**: three papers are rigorous *audits* of popular signals, two upgrade risk/diversification machinery, one gives closed-form trend-following theory.

#### 13.9.1 Analytical Trend-Following Design: Spectral-Mass Alpha & Cost-Optimal Span (arXiv:2607.19497)

**Paper:** "The Science and Practice of Trend-Following Systems" — Sepp & Lucic (2026-07-23)

**Key findings:** Unified theory of TF systems (European / American / TSMOM). Exact P&L ↔ autocorrelation ↔ drift relation in vol-normalized returns; TF is profitable when long-term autocorrelation is positive **even under short-term mean reversion**. In the frequency domain, TF alpha = **excess spectral mass at low frequencies** (Poisson-kernel reading of the spectrum). Closed-form Sharpe (excess kurtosis enters via a single loading), closed-form **cost-optimal lookback span** under trading costs, and structurally **positive skewness** of TF returns peaking near half the filter span. All TF variants are strongly correlated empirically.

**Framework mapping:** Strengthens the **Momentum** factor (§2) and the 4-Layer **L2 量价** trend reads (Supertrend/HMA). Replaces ad-hoc lookback choice with a principled one.

**Signal design:** Add `trend_quality_diagnostic(returns)` to `scoring_engine.py`:
- Estimate the low-frequency spectral mass of vol-normalized returns (Welch periodogram, kernel-weighted); sub-score = percentile of excess low-freq mass vs universe. High mass ⇒ trend-followable asset ⇒ boost momentum weight for that symbol.
- Select the momentum lookback as the **cost-optimal span** given the asset's estimated cost (reuse §13.2 dynamic costs) instead of fixed 20/60/120.
- Position management: TF positive skew is structural — avoid tight stop-losses that truncate the right tail (document in risk config).

**Caveat:** Spectral estimates need ≥ 250 obs to be stable; below that fall back to fixed spans.

---

#### 13.9.2 Triple-Gate Factor Admission: Statistical × Economic × Survival (arXiv:2607.20093)

**Paper:** "Retail Trader's Ruin: An Anatomy of Popular Signal Failure" — Darmanin (2026-07-23)

**Key findings:** Tests 5 popular retail signal families with **three predeclared gates**: (1) statistical edge after multiplicity correction (hierarchical Benjamini-Yekutieli), (2) economic viability after costs, (3) finite-bankroll survival under leverage. Result: oscillator / volume / calendar / candlestick families **REFUTED**; trend & momentum **INCONCLUSIVE** (not refuted); none SUPPORTED. Key methodology: distinguish "statistically refuted" from "unresolved" — non-significance ≠ proof of absence.

**Framework mapping:** Strengthens **§14 factor governance** (admission chain) and the S_appendix veto philosophy. The three-gate conjunction is a direct upgrade to `evaluate_factor_3level` L3.

**Signal design:** Extend `factor_governance.py` with `triple_gate_admission(factor_returns, cost_model, bankroll)`:
- Gate 1: stationary-bootstrap CI + BY-corrected p-value on the factor's exposure-matched excess return (reuses §13.7 moving-block backend).
- Gate 2: net-of-cost edge > 0 using §13.2 dynamic costs.
- Gate 3: ruin probability under the intended leverage < threshold (Kelly-fraction check).
- A factor enters the composite only if **all three gates pass**; INCONCLUSIVE factors may stay at reduced weight but must be flagged, never treated as validated.
- Down-weight prior: oscillator/candlestick/calendar-type sub-factors carry refuted-in-literature priors — require stronger evidence to admit.

**Caveat:** Gates need enough sample; small-N factors default to INCONCLUSIVE (reduced weight), not auto-admission.

---

#### 13.9.3 Calibration Benchmarking for Probabilistic Signals: Brier + Winkler (arXiv:2607.16229)

**Paper:** "FinBench: Time-Gated Calibration and Uncertainty Benchmarking for Agentic Financial Forecasting" — Ghosh & Devarakonda (2026-07-21)

**Key findings:** The critical failure mode of LLM/ML forecasters used for sizing is the **confidence–competence gap** — slightly-better-than-chance but consistently overconfident models produce negative long-run growth under bet-sizing rules. Fix: strictly **time-gated** evaluation (no look-ahead) + **strictly proper scoring rules** — Brier score for P(up), Winkler interval score for the 80% prediction interval — with skill scores vs hard baselines.

**Framework mapping:** Strengthens **§13.7 UQ** and complements the base-rate-honest test (constraint #14). Where #14 tests *direction* honesty, this tests *probability/interval* honesty.

**Signal design:** Extend `uncertainty_quantification.py` with `calibration_report(probs, intervals, outcomes)`:
- Rolling Brier + Winkler scores per signal source; skill score vs base-rate classifier and vs the §13.6 vol-forecast interval.
- Map calibration quality to the sizing multiplier: `risk_scale *= clip(brier_skill, floor, 1)` — an overconfident source gets structurally shrunk even when its point signal is strong.
- All evaluation windows strictly time-gated (train < gate < test), consistent with walk-forward (§14.2).

**Caveat:** Proper-score estimates are noisy on short windows; require ≥ 60 scored forecasts before letting calibration modify sizing.

---

#### 13.9.4 Asymmetric-Volatility CVaR Allocation & Measure Disagreement (arXiv:2607.16450)

**Paper:** "Portfolio Optimization under Heavy Tails and Asymmetric Volatility: Evidence from Taiwan-Exposed ETFs" — Lee, Shirvani, Afroz (2026-07-21)

**Key findings:** On 30 tech-concentrated ETFs (2015–2025): heavy tails everywhere, but cross-sectional differences in extreme downside risk are driven by **return scale, not tail index**; GJR-GARCH shows persistent **asymmetric** volatility, and apparent long memory in squared returns is mostly conditional heteroskedasticity. **CVaR optimization concentrates allocations** far more than mean-variance; Sharpe/STARR favor equal-weight while Rachev favors CVaR portfolios — **the measure choice changes the ranking**.

**Framework mapping:** Strengthens the **fat-tail risk gate** (§13.8.5) and the volatility dimension (§13.6). Adds sector-concentration awareness to position sizing.

**Signal design:** Extend `tail_risk_gate` in `uncertainty_quantification.py`:
- Scale CVaR by an **asymmetric-vol multiplier**: when GJR-style leverage effect is detected (down-move vol > up-move vol), inflate the loss-budget check for concentrated/tech-heavy symbols.
- For tail comparisons across symbols use **scale (VaR/CVaR level)**, not tail-index estimates — matching the paper's finding.
- Report **both** Sharpe-type and Rachev-type metrics in backtest output (§12); flag when they disagree on portfolio ranking instead of silently trusting one.

**Caveat:** CVaR-optimal weights are concentrated — always cap per-symbol/per-sector exposure (`MAX_POSITION_SIZE` / `MAX_SECTOR_EXPOSURE`) on top of CVaR optimization.

---

#### 13.9.5 Topological Diversification Distance + Retention-Based Turnover Control (arXiv:2607.21170)

**Paper:** "Portfolio Optimization under Dynamic Rebalancing via Topological Data Analysis and News Sentiments" — Garg (2026-07-24)

**Key findings:** TDA-based distance inside agglomerative clustering identifies **topologically dissimilar** assets better than correlation/Euclidean distances (captures nonlinear relations); FinBERT news sentiment adjusts for perception shifts technicals miss; a **retention mechanism** keeps high-quality assets across consecutive rebalancing windows, cutting turnover and costs. Outperforms correlation-distance and benchmark portfolios on S&P 500, robust in stress periods.

**Framework mapping:** Alternative/upgrade to the **denoised-correlation breadth factor** (§13.8.3) for the diversification step, and adds a turnover-control primitive to §13.8.1 / §5 position sizing. News-sentiment part reuses §13.8.6 (no duplication).

**Signal design:** Add `tda_diversification_clusters(prices)` to `scoring_engine.py`:
- Compute pairwise TDA distance (persistence-diagram distance on sliding-window point clouds) → agglomerative clusters → pick top-scored symbol per cluster (composite score as ranker).
- **Retention rule** in `signal_generator.py`: a held symbol is replaced only if its score falls below the challenger by a margin (e.g. > 10 pts) — hysteresis that cuts churn.
- Choice rule vs §13.8.3: denoised correlation for **regime/breadth** reads; TDA distance for **portfolio construction** diversification. Don't run both for the same purpose.

**Caveat:** TDA is compute-heavy; default to weekly cluster refresh, and fall back to denoised-correlation clustering when `giotto-tda`/`ripser` is unavailable (graceful degradation).

---

#### 13.9.6 Backtest Forensics: AUC ≠ Profit, Purged Splits, Protocol Standards (arXiv:2607.19453 + arXiv:2607.20168)

**Papers:** "Predictive Extrema, Unprofitable Policies: An AI-Assisted Audit of Candle-Based Binance Spot Timing Models" — Jadouli (2026-07-23); "Quantum Kernels and the Cross-Section of Stock Returns: Anatomy of a Vanishing Advantage" — Shen (2026-07-23)

**Key findings:** (a) Extrema classifiers hit ROC-AUC 0.87–0.90 yet **average precision only ~0.12–0.13** and lose 44% net — high AUC on imbalanced extrema labels is *not* a tradable edge; every audited policy ends NO_TRADE. Forensic failures: outcome horizon **not purged at split boundaries**, **same-close entry** (look-ahead), missing raw result directories. (b) Quantum-kernel "advantage" on A-share cross-section **vanishes** under a controlled protocol: point-in-time universe, kernel-swap controls, budget-equalized comparisons, family-wise correction — a full-sample-screened universe manufactures the opposite conclusion.

**Framework mapping:** Hardens **backtest hygiene** (§8 Step 4, §14 governance) and the ML-signal admission rules (#14, #25, #26). These are *negative results* — their value is as guard-rails, not new factors.

**Signal design:** Codify in `backtest.py` as `audit_checklist()` (run before accepting any backtest):
- [ ] Splits **purged** by at least the label horizon (+ embargo) at every boundary.
- [ ] Entry uses **next-bar open** (or later), never same-close as the signal bar.
- [ ] Imbalanced-label classifiers report **average precision + net-of-cost P&L**, never AUC alone.
- [ ] Universe is **point-in-time** (no full-sample screening before splitting).
- [ ] Model comparisons are budget-equalized with family-wise correction before claiming superiority.
- Any unchecked box ⇒ backtest result flagged UNRELIABLE and blocked from factor admission (feeds `triple_gate_admission`, §13.9.2).

**Caveat:** These checks reject bad evidence; they cannot create edge. A strategy passing all checks may still be INCONCLUSIVE (§13.9.2 taxonomy).

---

### 13.10 This-Week arXiv Integration (2026-07-27 ~ 2026-07-31)

Crawled the arXiv **q-fin** recent listing (announcements 2026-07-27 → 2026-07-31, **76 papers** incl. cross-lists); scanned all titles, read 8 abstracts, and selected 7 subsections with a direct, non-speculative mapping. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.9.

This week's theme is **deployment discipline + evidence sufficiency**: three papers constrain *when you are allowed to believe or swap a model*, two upgrade the risk/cost machinery, one repairs interval coherence, one supplies an A-share-specific crowding read. Notably, §13.10.2 is a **negative result that partially retracts §13.8.4** — it is integrated as a guard-rail, not as new alpha.

#### 13.10.1 Characteristic-Driven Covariance with Zero-Shot Asset Onboarding (arXiv:2607.24410)

**Paper:** "The Fundamental Structure of Risk: From Characteristics to Covariance" — Alouadi & Lehalle (2026-07-27)

**Key findings:** Return-based covariance estimation is hostage to noisy, asset-specific time series. The **Characteristic-Driven Dynamic Factor Model (CD-DFM)** instead builds the cross-sectional representation from *observable firm characteristics* (mainly fundamentals). The latent space jointly yields interpretable factor exposures and a **forward** covariance estimator, trained end-to-end on a Stein covariance loss + factor-reconstruction term targeting out-of-sample second moments. Because the encoder depends only on characteristics, **previously unseen assets can be embedded at inference time without retraining** (zero-shot onboarding). On S&P 500 equities it delivers competitive covariance forecasts despite using substantially lower-frequency information than return-based approaches.

**Framework mapping:** Strengthens the **Fundamentals** factor (§2) and the correlation/covariance backbone shared by §13.8.3 (denoised-correlation breadth), §13.9.5 (diversification clustering) and §13.9.4 (CVaR allocation). Fixes a structural weakness: every correlation consumer in this skill currently requires a long return history per symbol, which fails on IPOs, newly listed ETFs and symbols with regime breaks.

**Signal design:** Add `characteristic_covariance(characteristics, returns=None)` to `scoring_engine.py`:
- Fit the characteristic→exposure encoder on the universe's fundamentals panel; produce forward covariance `Σ̂` **without** requiring a per-symbol return window.
- Route `Σ̂` into the same consumers as the denoised correlation matrix: breadth (§13.8.3), diversification clustering (§13.9.5), CVaR budget (§13.8.5/§13.9.4).
- **Zero-shot path** (the main practical gain): a symbol with < 60 return observations — new listing, post-restructuring, newly included index member — gets a covariance row from characteristics alone instead of being dropped or given a garbage estimate.
- Blend rule: `Σ_use = w·Σ̂_char + (1−w)·Σ_denoised_returns`, with `w → 1` as the symbol's return history shortens. Never silently fall back to a return-based estimate on a short window (that is exactly the noise the paper removes).

**Caveat:** Characteristics are **low-frequency** (quarterly fundamentals). CD-DFM is a *risk-model* upgrade, not a short-horizon signal — do not use it to time entries. Interpretability of the latent factors must be re-checked per market; the paper validates on S&P 500 only.

---

#### 13.10.2 Early-Warning Signals Are Event-Heterogeneous — Guard-Rail on §13.8.4 (arXiv:2607.27070)

**Paper:** "Where does the criticality live? Early-warning signals are event-heterogeneous across seven crypto-perpetual liquidation cascades" — Garcia Seuma (2026-07-29)

**Key findings:** Across seven major BTC liquidation cascades (2022–2025, incl. the record $19B event of 2025-10-10), rolling variance and lag-1 autocorrelation on detrended residuals were Kendall-tau tested over **39 analysis configurations per variable per event**. Result: **no variable is event-invariant.** Price carries the critical-slowing-down (CSD) signature in 5 of 7 events but is **silent in exactly the two exogenous news (tariff) shocks** — implying a two-type structure: *endogenous buildup* vs *exogenous shock* cascades. The October-2025 event, where the signature appeared to live in leverage rather than price, is the **outlier, not the rule**. The only regularity surviving all events is a **compression of taker order-flow variance** (300-onset placebo test, Fisher-combined p ≈ 5e-6) — but it is a *population-level precursor, not a per-event alarm*. Conclusion: single-event CSD claims in derivatives are **fragile by construction**; slowing-down is absent precisely where the destabilising mechanism is most abrupt.

**Framework mapping:** Directly **constrains §13.8.4** (eigenvector-rotation crisis early-warning) and §13.3 regime detection. §13.8.4 was adopted as a *leading* crisis indicator; this paper shows that any CSD-family early-warning — variance, AC(1), eigenvalue *and* eigenvector-rotation reads — is only valid for the **endogenous-buildup** cascade type and is structurally blind to exogenous shocks.

**Signal design:** Amend `covariance_early_warning()` in `scoring_engine.py`:
- Return a **typed** warning: `{'signal': bool, 'regime_type': 'endogenous'|'unknown', 'population_level': True}` — never a bare boolean alarm.
- Treat the output as a **population-level prior that tilts weights**, not a per-event trigger that flips the book. Concretely: cap its effect on `risk_scale` (e.g. max −30%) instead of allowing a full defensive switch.
- **Never** rely on early warning as the sole tail defence. The exogenous-shock branch is undetectable by construction, so the standing tail protections — `tail_risk_gate` (§13.8.5), position caps, asymmetric-vol CVaR (§13.9.4) — must remain armed **at all times**, regardless of the warning state.
- Add order-flow-variance **compression** as a secondary input where taker/aggressor flow is available (the one regularity that survived all seven events); still population-level.
- Reporting discipline: any CSD-type claim must state the number of analysis configurations swept and pass a placebo/onset test — a single tuned configuration is not evidence (feeds `audit_checklist()`, §13.9.6).

**Caveat:** Evidence base is crypto perpetuals; the *mechanism* argument (abrupt shocks cannot slow down first) generalises, the *magnitudes* do not. This subsection **removes confidence**, it does not add a factor.

---

#### 13.10.3 Shadow-Before-Swap: Forward-Gated Factor/Model Replacement (arXiv:2607.28577)

**Paper:** "Train Often, Deploy Selectively: Forward-Gated Model Replacement in Crypto Markets" — Dutta (2026-07-30)

**Key findings:** A retrained candidate does **not** necessarily beat a continuously maintained incumbent. **Shadow Before Swap (SBS)** warm-refits a challenger *off the serving path*, evaluates it against the maintained incumbent on the **same next week of delayed labels**, and promotes only after a fixed **paired negative-log-likelihood (NLL) advantage**. Over 48 UTC weeks, 3 seeds, 8 underlyings and 2 contract types, SBS cut NLL by 0.147% vs calendar replacement, 0.076% vs schedule-matched automatic promotion, and 0.043% vs continuous maintenance — while promoting only **114 of 528 challengers (−78.4% deployed model changes)**. Effect directionally consistent across seeds, trial budgets, promotion margins and an earlier 20-asset panel.

**Framework mapping:** Generalises the **retention/hysteresis rule** of §13.9.5 from *portfolio holdings* to *factors and models*, and slots into **§14 factor governance** as a deployment gate downstream of `evaluate_factor_3level` / `walk_forward_validate`. Fills a real gap: the governance chain currently decides *admit vs reject* but has no rule for *replace incumbent vs keep incumbent*.

**Signal design:** Add `shadow_before_swap(incumbent, challenger, holdout_labels, margin)` to `factor_governance.py`:
- Refit the challenger **off the serving path**; score both models on the **same forward holdout** of delayed labels (never on the challenger's own fit window).
- Promote only if `NLL(incumbent) − NLL(challenger) > margin` on a **paired** comparison (same samples, same horizon). Default `GOV_SWAP_MARGIN` conservative — the paper's value is that most challengers are correctly *not* promoted.
- Apply the identical rule to factor rotation: a candidate factor replaces an incumbent only on a paired forward-holdout advantage, not on backtest IC superiority.
- Log every non-promotion. A high promotion rate is a red flag for an under-strict margin, not a sign of a productive research pipeline.

**Caveat:** Paired NLL requires a **probabilistic** output. For point-forecast factors, substitute a paired proper score (Brier for direction, §13.9.3; pinball for quantiles). Delayed-label evaluation must respect the purge/embargo rules of §13.9.6 — the "same next week" holdout is only valid if labels are fully realised.

---

#### 13.10.4 Effective Sample Size Gate: When Outcome Records Cannot Attribute Skill (arXiv:2607.27544)

**Paper:** "Lucky or Good? Outcome Noise, Effective Sample Size, and the Attribution of Skill" — Ulrich (2026-07-30)

**Key findings:** Any decision domain is characterised by two parameters — the **noise in each outcome** and the **effective number of independent outcomes** over the observation window. Plotted in that 2-D space, the domains where capital and prestige are routinely allocated on realised outcomes — **mutual fund management, venture capital, executive performance** — fall in the region where outcome records contain **too little signal to support reliable individual-level inference**. The prescribed substitute is the population-level empirical validation used in medicine: ask whether the actor **adopted the practices** that are associated with better outcomes at the population level.

**Framework mapping:** Supplies the missing *precondition* for §13.9.2 (triple-gate admission) and §13.9.3 (calibration multiplier). Both currently ask "did it pass the test?"; this paper asks the prior question — **"does this record even have enough effective observations for the test to mean anything?"** It also formalises the existing L2 economic-logic gate of §14.2: the "practices" criterion *is* the process-based substitute when outcomes are uninformative.

**Signal design:** Add `effective_sample_gate(factor_returns, outcome_noise)` to `factor_governance.py`, executed **before** the three gates:
- Compute **ESS** with the autocorrelation correction `ESS ≈ n / (1 + 2·Σρ_k)` — overlapping windows and serially correlated factor returns inflate raw `n` badly (consistent with the no-IID rule, constraint #11).
- Compute the noise-to-signal ratio per outcome; locate the factor in the (noise, ESS) plane. If it lands in the **insufficient-signal region**, the verdict is `INSUFFICIENT_EVIDENCE` — distinct from both PASS and REFUTED, and distinct from §13.9.2's INCONCLUSIVE (which means *tested and unresolved*; this means *not testable*).
- On `INSUFFICIENT_EVIDENCE`, the outcome record is **inadmissible**. Fall back to the **process criterion**: does the factor implement a mechanism with population-level support (L2 four-dimension economic rubric, §14.2)? Admission then requires ≥ 3/4 L2 dimensions *and* a hard weight cap.
- Same test on *strategy* evaluation: a live track record with low ESS may not be used to raise leverage or to claim manager skill.

**Caveat:** ESS is itself estimated and is fragile when the ACF is poorly determined; prefer a conservative (lower) ESS. This gate **only removes false confidence** — passing it grants no edge.

---

#### 13.10.5 Coherence Projection for Probabilistic Intervals (arXiv:2607.26792)

**Paper:** "Crossing-Free Probabilistic K-Line Forecasts Without Retraining" — Yu, Tao, Chen, Wang & Bunn (2026-07-29)

**Key findings:** Probabilistic OHLC ("K-line") forecasts suffer two incoherence modes: **quantile crossing** (a higher-quantile forecast below a lower one) and **K-line crossing** (forecast low above open/close, or forecast high below open/close). Existing fixes handle only one, via output reordering, specialised architectures, or penalised training. **KQSP (K-line–Quantile Sequential Projection)** is **parameter-free and training-free**, applies to forecasts from *any* model (including pretrained foundation models), drives both crossing rates to **zero on all test data**, and does so with **substantially smaller corrections** to the original forecasts than competing methods.

**Framework mapping:** A drop-in post-processor for **§13.7 UQ** (`conformal_halfwidth`, `bootstrap_ci`) and **§13.6** volatility prediction intervals. Relevant to this skill because interval outputs already feed sizing: `ci_low`/`ci_high` drive `position_confidence`, and an incoherent interval silently corrupts the multiplier.

**Signal design:** Add `project_coherent_intervals(quantiles, ohlc=None)` to `uncertainty_quantification.py`:
- Sequential projection onto the coherence constraint set: (a) monotone quantiles `q_τ1 ≤ q_τ2` for `τ1 < τ2`; (b) OHLC ordering `low ≤ min(open, close) ≤ max(open, close) ≤ high`; (c) `ci_low ≤ point ≤ ci_high` for every scalar signal interval.
- **Training-free and model-agnostic** — run it as the last step on *any* interval, whether from moving-block bootstrap, split conformal, Log-HAR+TTM (§13.6) or an external TSFM.
- Additional constraint for this skill: forecast **RV must be non-negative**, so project the volatility interval onto `[0, ∞)` before percentile scoring.
- Log the projection magnitude. A large correction means the upstream forecaster is badly miscalibrated — feed that into the Brier/Winkler calibration multiplier (§13.9.3) rather than quietly repairing it.

**Caveat:** Projection enforces *coherence*, not *coverage*. A crossing-free interval can still undercover; conformal calibration (§13.7) remains mandatory. Apply projection **after** calibration, never as a substitute.

---

#### 13.10.6 Passive Market Impact: Limit-Order Fills Are Not Free (arXiv:2607.28323)

**Paper:** "Optimal Execution with Passive Market Impact" — Barzykin, Boyce, Neuman & Tuschmann (2026-07-30)

**Key findings:** A mesoscopic optimal-execution model built on two empirical observables: (1) limit-order **fill probability decays approximately exponentially** with distance from the midprice, and (2) price changes respond **linearly, short-term, to order-flow imbalance**. Combining them yields a reduced-form **passive impact rate that decays exponentially with quote distance**. Passive execution therefore trades off higher fill intensity + larger accumulated impact against lower impact + greater **non-execution risk**, together with adverse selection and opportunity cost. Calibrated on NASDAQ equities and public FX; extensions cover heterogeneous decay rates, transient impact and target schedules.

**Framework mapping:** Extends **§13.1** (square-root law, aggressive impact) and **§13.2** (dynamic commission/slippage) to the **passive** side, which both currently treat as free. Also hardens `audit_checklist()` (§13.9.6): a backtest assuming limit orders fill at the quoted price with zero impact is optimistic in two independent directions at once.

**Signal design:** Extend `_calculate_dynamic_slippage()` in `simulated_broker.py` with a passive branch:
- Model fill probability as `p_fill ≈ exp(−δ/κ)` in quote distance `δ` from mid (calibrate `κ` per symbol from realised fill data; default from the symbol's spread and volatility).
- Charge a **passive impact** term that decays exponentially in `δ` — do **not** book passive fills at zero cost.
- Book **non-execution risk** explicitly: with probability `1 − p_fill` the order does not fill, and the backtest must either miss the trade or cross the spread later. Both outcomes must be recorded; silently assuming a fill is look-ahead.
- Add to `audit_checklist()`: *"Passive/limit-order fills are modelled with a fill probability and a non-zero passive impact; unfilled orders are accounted for."* Unchecked ⇒ UNRELIABLE.
- Practical read for the 4-Layer framework: the **high-fee-rate veto** (−10) understates true cost for passive strategies. Include expected passive impact + non-execution cost in the fee-rate estimate before evaluating the veto.

**Caveat:** Calibration needs order-level fill data, unavailable in most retail daily feeds. Default to a conservative parametric `κ`; the actionable takeaway without microstructure data is simply **stop assuming free passive fills**.

---

#### 13.10.7 A-Share Herding Crowding Read + Market-Aligned Sentiment (arXiv:2607.27063, arXiv:2607.28127)

**Papers:** "Herding, Momentum, and Reversal in China's A-Share Market: An Agent-Based Network Model with Information Diffusion" — Weng (2026-07-29); "FinSMART: Financial Sentiment Analysis for Algorithmic Trading through Market-Aligned Reinforcement Learning" — Iacovides, Zhou & Mandic (2026-07-30)

**Key findings (2607.27063):** An agent-based model on lattice and network topologies (von Neumann/Moore, Erdős–Rényi, Watts–Strogatz) shows that **local herding + delayed information diffusion jointly generate momentum and its subsequent reversal**. Stronger herding ⇒ spatially clustered trading, larger price fluctuations, higher **excess kurtosis**. Faster diffusion shortens convergence to the signal-implied value, but *diffusion + social reinforcement together produce overshooting and reversal*. Empirically on A-shares: conventional **CSAD** and **LSV** herding measures are compared with a **rolling tail-based herding indicator (after Johnson SU transformation)**; all display similar time variation and **rise during major market disruptions**. Momentum and reversal are attributed to information delay, local reinforcement, and the eventual **decay of herding**.

**Key findings (2607.28127):** Existing financial-sentiment LLMs are **market-agnostic** — supervised on static, human-annotated data, unable to adapt as conditions change. FinSMART is a **market-aligned RL** framework that optimises sentiment signals directly against **realised market outcomes**, using market-aware data filtering plus a discrete **asymmetric** trading reward for stability under noisy, non-stationary, multifactorial data. Reported +220% cumulative return over the strongest baseline, and it supports **market-aware retraining at any time** by substituting newly observed articles + realised outcomes for manual annotation.

**Framework mapping:** (a) 2607.27063 adds an **A-share crowding factor** to §2 sector/breadth and a **momentum-exhaustion condition** to §13.9.1 trend-quality — the skill's momentum block has no crowding-decay read today. (b) 2607.28127 upgrades §13.8.6 news sentiment from static supervised scoring to market-aligned, retrainable scoring, and pairs with §13.10.3 for *when* to promote a retrained sentiment model.

**Signal design:**
- Add `herding_indicator(cross_section_returns, method="tail_johnson_su")` to `scoring_engine.py`: compute CSAD, LSV, and the rolling tail-based measure after Johnson SU transformation; report all three and flag divergence (the paper finds them concordant — divergence is a data-quality alarm).
- **Regime input:** rising herding ⇒ crowding buildup. Feed into `_detect_regime()` alongside denoised breadth (§13.8.3); herding spikes coincide with major disruptions, so it is a **coincident stress read**, deliberately *not* claimed as leading (consistent with §13.10.2's warning against fragile early-warning claims).
- **Momentum-exhaustion condition:** high herding + decaying herding slope + price extended vs signal-implied value ⇒ elevated **reversal** risk. Apply as a soft veto on fresh momentum entries (shrink `risk_scale`), **not** as a short signal.
- **Fat-tail linkage:** stronger herding predicts higher excess kurtosis ⇒ raise the CVaR loss-budget requirement in `tail_risk_gate` (§13.8.5) when the herding indicator is elevated.
- **Sentiment upgrade:** make `news_sentiment_score()` pluggable with a market-aligned backend — train/refresh the sentiment scorer against realised forward returns with an asymmetric reward, rather than static annotation labels. Promote any refreshed sentiment model only through `shadow_before_swap` (§13.10.3).

**Caveat:** The A-share herding evidence is model-plus-indicator, not a validated tradable factor — admit only through the ESS gate (§13.10.4) and triple-gate (§13.9.2). FinSMART's +220% headline is a single-paper backtest claim: it must clear `audit_checklist()` (§13.9.6) before its sizing is trusted, and market-aligned RL optimised on realised outcomes has an **elevated overfitting surface** precisely because it trains on the target. Keep the sentiment weight small (§13.8.6 caveat: low-frequency overlay, ~5% of the fundamentals bucket).

---

### 13.11 This-Week arXiv Integration (2026-08-04 ~ 2026-08-10)

Crawled the arXiv **q-fin** recent listing (announcements 2026-08-04 → 2026-08-10, **92 papers** incl. cross-lists); scanned all titles, read 8 abstracts, and selected 8 papers grouped into 7 subsections with a direct, non-speculative mapping. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.10.

This week's theme is **uncertainty → sizing, co-movement → structure, sharp → robust**, with a strong *evidence-discipline* throughline. Three of the eight papers are as much about **how not to fool yourself** as about new alpha: Conformal Kelly's development-window edge collapsed out-of-sample under pre-registration (§13.11.1); a QLoRA LLM sentiment benchmark shows classification accuracy does **not** survive as tradable IC (§13.11.6); and a Shapley forecast-gap attribution supplies the missing "why did the number change" decomposition for shadow-before-swap (§13.11.5).

#### 13.11.1 Conformal Kelly: Interval-Width Position Sizing + an Honest OOS Collapse (arXiv:2608.01494)

**Finding:** Reuse a 75% conformal interval (from the §13.7 / `uncertainty_quantification` module) as the **scale** in fractional Kelly — wider interval ⇒ shrink the position, narrower ⇒ grow it. Counter-intuitive robustness result: when an interval **sizes** a position rather than describing a forecast, **width stability beats local sharpness** — the winner was the *simplest* slow, unweighted, per-asset rolling quantile; every faster-adapting tweak cost 0.7–5.3 pts of annual growth, and it beat textbook std-dev sizing by 2.1 pts at matched leverage. A downside-breach de-lever (cut leverage when intervals miss low far above their historical rate) cut max DD 27.7%→20.3% while raising Sharpe, beating all 40 placebo timings (p = 1/41). **But**: the 28.5% development-window CAGR came from an autonomous 200-config LLM-agent search; after sealing 2022+ data and pre-registering, the two chosen configs earned only 8.5% / 7.0% — **below passive benchmarks** — even though calibration held (0.745 vs 0.750 nominal).

**Framework mapping:** Directly connects the **uncertainty-quantification module** (§13.7 conformal half-width `ci_low`/`ci_high`) to **position sizing** (§5) and `risk_scale`. Fills a gap: the skill already computes conformal intervals and a linear `risk_scale`, but has no principled interval-width → Kelly-fraction map nor a downside-breach de-lever rule.

- `conformal_kelly_scale(point, ci_low, ci_high, kelly_fraction)`: map interval **width** to a fractional-Kelly multiplier; **default to slow, unweighted, per-asset rolling quantiles** (do not adaptively reweight for speed — width stability is the design goal). Run through coherence projection (#34) and calibration (§13.9.3) **before** sizing.
- Downside-breach de-lever: track rolling downside coverage; when realized downside misses exceed the nominal rate by a margin, tighten the `risk_scale` floor (a leverage cut, **not** a directional/short signal).
- Config-driven, default off (`ENABLE_CONFORMAL_KELLY=False`); `kelly_fraction ≤ 0.5`.

**Caveat (evidence discipline, feeds §13.9.6 / §13.10.4):** the paper is itself a cautionary tale — a 200-config agentic search produced a development edge that **did not survive pre-registered OOS**. Any Conformal-Kelly config must be sealed / pre-registered and clear `audit_checklist()` (#25) + the ESS gate (#33) before its sizing is trusted; *calibration holding is not evidence of growth*. Keep all standing tail protections (#31) armed.

#### 13.11.2 MINGLE: Locality by Factor Exposures, Not Co-Movement (arXiv:2608.06618)

**Finding:** MINGLE jointly learns a latent factor representation and its induced graph topology via a unified ADMM, redefining graph **locality** through **systematic factor-exposure similarity** rather than observed co-movement. The exposure-similarity graph aligns more closely with established economic sectors than correlation-based graphs; portfolios built on it consistently beat correlation-based counterparts across volatility regimes and transaction-cost levels (confirmed by paired statistical testing).

**Framework mapping:** Upgrades the correlation/covariance backbone shared by §13.8.3 (denoised-correlation breadth), §13.9.5 (TDA diversification clustering), §13.10.1 (CD-DFM covariance) and §2 sector. All of these currently derive structure from *observed return co-movement*; MINGLE groups by *why* assets move together (shared exposures), which is more stable and sector-aligned.

- `exposure_similarity_graph(returns, factor_loadings)`: build the breadth/clustering graph from exposure profiles, not raw correlation; feed the sector-aligned graph into breadth (§13.8.3), diversification clustering (§13.9.5) and the covariance consumers (§13.10.1 / §13.9.4).
- Graceful fallback: when factor loadings are unavailable (IPOs, short history), fall back to the denoised-correlation graph (§13.8.3) / CD-DFM zero-shot covariance (§13.10.1).
- Config-driven, default off.

**Caveat:** MINGLE requires a credible factor model; a mis-specified exposure set yields a confidently wrong graph. Treat exposure-graph vs correlation-graph disagreement as a **data-quality flag**, and keep single-name / sector caps (#30) armed regardless of which graph is used.

#### 13.11.3 Drawdown Beyond Brownian: Non-Gaussian, Long-Memory Drawdown Calibration (arXiv:2608.00127)

**Finding:** Extends the Rej–Seager–Bouchaud drawdown framework as a transparent Monte-Carlo experiment mapping Sharpe + return structure to four decision measures — **max drawdown, max loss, longest negative time, longest recovery time**. Relaxing Gaussianity (skew, fat tails, vol clustering, Sharpe-estimation uncertainty) moves the four measures *differently* — a single Gaussian table mis-warns. Under fractional Brownian motion, the apparent persistence-driven amplification of *max-DD depth* is almost entirely self-similar dispersion scaling **T^(H−1/2)** — a **square-root-of-time calibration failure**, not intrinsic path danger.

**Framework mapping:** Upgrades §13.8.5 `tail_risk_gate` and drawdown expectations, and continues the standing "no-IID / no-Gaussian" rule (#11 / #17). Also refines §13.10.2: don't over-attribute danger to persistence — correct the time-scaling first.

- `drawdown_budget(sharpe, return_stats, horizon)`: return expected {maxDD, maxLoss, negTime, recoveryTime} from a Monte-Carlo lookup **calibrated to the strategy's own skew / kurtosis / vol-clustering**, not a Gaussian closed form; use it to set drawdown alarms and de-lever thresholds.
- Long-memory correction: scale DD-depth expectations by T^(H−1/2) rather than √T when H≠0.5; **label the difference as calibration, not new risk**.
- Config-driven, default off; fall back to the Gaussian table with an explicit "mis-warn risk" log when higher moments can't be estimated.

**Caveat:** the four measures must be budgeted **separately** — a strategy can be fine on max-DD depth yet fail on recovery time. Report all four; never collapse to a single drawdown number.

#### 13.11.4 Certified Wasserstein Distributionally-Robust Allocation (arXiv:2608.07032)

**Finding:** A **certified**, scalable approximation for high-dimensional Wasserstein DRO portfolio optimization. For long-only box-support portfolios under the one-norm ground metric, the robust expected-utility problem reduces to a **polynomial-size linear program** (hyperplane majorization + support dualization); the uniform utility-approximation error **bounds both the robust-value error and the near-optimality gap**. Demonstrated on 476-asset monthly rebalancing, scalable to 1,000 assets.

**Framework mapping:** Upgrades §5 allocation and §13.9.4 CVaR allocation with a *worst-case-robust* weight solver carrying an explicit **certificate** — a stronger guarantee than point-estimate mean-variance / CVaR. Pairs naturally with §13.11.2 / §13.10.1 covariance inputs.

- `wasserstein_robust_weights(mu, support_box, radius, utility)`: solve the finite hyperplane-dual LP over polyhedral constraints; expose the approximation-error bound as the allocation's **certificate** and log it.
- Set the Wasserstein radius from estimation uncertainty (link to ESS #33 — smaller effective sample ⇒ larger ambiguity radius).
- Config-driven, default off; fall back to CVaR / mean-variance when the LP is infeasible or the asset count is small.

**Caveat:** robustness is not free — an over-large radius yields overly conservative, near-equal-weight portfolios. Tune the radius by OOS performance under `audit_checklist()`, and keep single-name / sector caps (#30).

#### 13.11.5 Forecast-Gap Attribution as a Cooperative Game (arXiv:2608.04547)

**Finding:** When a forecast changes run-to-run, decompose the total change into per-input contributions (portfolio data, macro scenario, model spec, business assumptions, management overlays) as a **cooperative game** — exact Shapley, nested/hierarchical Shapley, Integrated Gradients, Gradient/Permutation/Kernel SHAP — with an allocation that **reconciles to the total** without an arbitrary sequence of input replacements. The paper compares allocation rules, cost, and governance suitability (CCAR / CECL context).

**Framework mapping:** Fills a real gap in **§14 governance** and **§13.10.3 shadow-before-swap**. Today the governance chain decides admit/replace but has **no principled decomposition of why a challenger's or incumbent's forecast moved**. Forecast-gap attribution answers "which input drove the delta," which is exactly what a shadow-before-swap decision and a §13.10.4 skill-attribution audit require.

- `attribute_forecast_gap(inputs_run_a, inputs_run_b, model)`: return an additive, total-reconciling attribution over inputs; default to **nested Shapley** for hierarchical input groups, fall back to Kernel SHAP when exact Shapley is infeasible (record which estimator was used).
- Wire into `shadow_before_swap` (#32): before promoting a challenger, report the attribution of its edge to inputs vs model change; an edge driven purely by a single volatile input is a **demotion flag**.
- Config-driven, default off.

**Caveat:** attribution explains a change, it does **not** validate it — a large "model-spec" contribution is not evidence the model is better; it still must clear the triple gate (#27) and ESS gate (#33). Approximate SHAP estimators need not reconcile exactly; use exact/nested Shapley only when reconciliation to the total is required for governance sign-off.

#### 13.11.6 Sentiment Classification ≠ Return Predictability — Guard on §13.8.6 / §13.10.7 (arXiv:2608.04200)

**Finding:** A unified QLoRA benchmark separates linguistic performance from economic value. Mistral-7B tops classification (acc 0.884, macro-F1 0.877) and QLoRA lifts Qwen2.5's macro-F1 from 0.727→0.862 — **but** on a temporally separate 2019 sample (10,637 headlines, S&P100), all seven downstream models give only small positive one-day rank IC (largest **0.0143**, FinBERT), and **none of the 28 model-horizon tests survive Newey–West + FDR**; portfolio results show no robust advantage.

**Framework mapping:** A rigorous guard-rail on the §13.8.6 news-sentiment factor and the §13.10.7 market-aligned upgrade. It mandates: do **not** size a sentiment factor by its classification accuracy; require forward-return IC that survives multiple-testing correction with HAC / Newey–West inference.

- Harden `news_sentiment_score()` admission: gate on **forward-return rank IC significant after Newey–West + BH-FDR**, not classification F1 (feeds triple gate #27 and audit #25). QLoRA is confirmed effective for *adaptation*, so keep it as the encoder — just don't trust its labels as alpha.
- Enforce the existing small-weight cap (#18, ~5% of the fundamentals bucket) until the IC clears correction; if it never does, the factor stays a soft confirmation overlay, never a sizer.

**Caveat:** consistent with §13.10.7's warning that market-aligned RL sentiment has an elevated overfitting surface. Classification benchmarks are necessary but not sufficient; the burden of proof is **tradable, multiple-testing-robust IC**.

#### 13.11.7 Cross-Sectional Heterogeneity: Sector Embeddings + Informed-Flow Persistence (arXiv:2608.05755, arXiv:2608.04373)

**(a) Sector embeddings (2608.05755):** An LSTM augmented with **learnable sector embeddings + macro covariates** beats a plain LSTM, Random Forest and buy-and-hold on a cross-sectional S&P500 long-short; the predictive signal decomposes into a **short-term reversal factor + an industry-momentum factor**, and a weight-based contribution metric quantifies sector influence. Confirms that a single one-size-fits-all cross-sectional model is mis-specified — heterogeneity must be modeled explicitly.

**(b) Informed-flow persistence (2608.04373):** On a fully public-identity DEX order book (17.1B messages, 147k wallets), **informativeness is a persistent per-wallet attribute** (10-day rank corr 0.52); adding top-ranked wallets' live activity to an anonymous benchmark raises 1-second OOS R² by 13.2% (t = 9.2), 1.6× the best of 200 placebo cohorts.

**Framework mapping:** (a) Strengthens §2 **sector** (heterogeneous, sector-aware treatment rather than pooled scoring — aligns with §13.11.2's exposure grouping), reinforces the §13.9.1 **industry-momentum** read, and legitimizes a **short-term reversal** factor. (b) Supplies an informed-flow read for §2 volume/fund-flow — its A-share analog is **龙虎榜 (LHB) seat-level informativeness persistence**: rank broker/seat identities by post-print price impact and treat persistently informed seats as a fund-flow confirmation.

- Sector-aware scoring: allow per-sector factor treatment (learnable/embedded sector adjustment or, minimally, sector-conditional normalization); add a short-term-reversal sub-factor alongside industry momentum, both admitted through the triple gate (#27) and ESS gate (#33).
- Informed-flow (A-share): `informed_seat_score()` — rank LHB seats by persistence of post-appearance forward returns over adjacent windows; use persistent-informed-seat activity as a small fund-flow confirmation, **never** a standalone sizer.
- Config-driven, default off.

**Caveat:** (a) sector embeddings risk overfitting on short histories — regularize and validate OOS. (b) The public-wallet mechanism does **not** transfer directly to A-shares (no per-order public identity); the LHB-seat analog is delayed (T+1 disclosure), coarse (seat-level, not order-level) and gameable — admit only through the ESS gate (#33) and treat as a coincident / short-horizon confirmation, **not** a leading signal (consistent with #31).

---

## Usage Examples

**Example 1: Build a multi-factor scoring system for A-shares**

User: "帮我构建一个A股多因子评分系统，包含动量、技术指标、成交量、基本面、宏观经济、行业板块六个维度"

To complete this task:
1. Create the file structure (data_loader.py, scoring_engine.py, etc.)
2. Implement data loading for A-shares using `akshare`
3. Calculate factor scores with equal weights (16.7% each)
4. Generate trading signals using dynamic thresholds
5. Run backtest and visualize results

**Example 2: Optimize factor weights**

User: "帮我优化多因子模型的权重，动量因子的重要性更高"

To complete this task:
1. Run parameter optimization (`optimization.py`) to find best weights
2. Use grid search or Bayesian optimization
3. Evaluate performance with different weight combinations
4. Update `config.py` with optimized weights

**Example 3: Run simulated trading**

User: "帮我运行模拟交易，初始资金10万，交易A股和港股"

To complete this task:
1. Initialize `SimulatedBroker` with 100,000 capital
2. Load data for A-shares and HK stocks
3. Calculate scores and generate signals
4. Execute trades according to signals
5. Track portfolio performance and generate report

## Notes

- **Data Quality:** Ensure data quality before calculating scores. Handle missing data, adjust for stock splits and dividends.
- **Survivorship Bias:** Include delisted stocks in backtests to avoid survivorship bias.
- **Transaction Costs:** Account for commissions, slippage, and market impact in backtests.
- **Overfitting:** Avoid over-optimizing factor weights. Use out-of-sample testing.
- **Regime Changes:** Factor performance varies across market regimes. Consider regime-dependent weights.

## Troubleshooting

**No trading signals generated:**
- Check if factor weights sum to 1.0
- Lower buy threshold percentile (e.g., from 80 to 70)
- Verify data quality and indicator calculations

**Poor backtest performance:**
- Review factor definitions and calculations
- Check for data snooping bias
- Validate with out-of-sample testing
- Consider transaction costs and slippage

**Data loading fails:**
- Verify symbol formats (A-shares: `600519.SH`, HK: `0700.HK`, US: `AAPL`)
- Check internet connection for `akshare` and `yfinance`
- Use local data cache to avoid repeated downloads

## References

For detailed implementation of each module, refer to the code files created in the user's project directory. Each file contains detailed comments and examples.

**External References:**
- `akshare` documentation: https://akshare.akfamily.xyz/
- `yfinance` documentation: https://pypi.org/project/yfinance/
- `ta` library documentation: https://technical-analysis-library-in-python.readthedocs.io/

---

### 13.12 This-Week arXiv Integration (2026-08-10 ~ 2026-08-16)

> 本周扫描 arXiv q-fin 公告（2026-08-10~08-14 的 daily archive + new listing，约 120 篇标题，含摘要精读 35 篇），筛 8 篇映射到技能模块，1 篇作护栏落位。本周主题：**波动率集成回归（regime 路由 + 部署期校准）**、**信号解耦（alpha/beta 触发 + 认知不确定性收缩）**、**回测可取性证明**、**结构网络（部门间失衡 / 下谱同步 / 事件驱动波动）**、**准入边界（分类边界邻近）**。全部遵循 opt-in / config-driven / graceful-fallback 范式：仅文档化函数签名与准入条件，不写投机性新 `.py`。

#### §13.12.1 Regime-Gated Volatility Routing (arXiv:2608.12251)
- **论文**：Regime-Gated Residual Mixture-of-Experts for Cross-Sectional Volatility Forecasting（q-fin.ST，2026-08-12）。5 日实现波动率预测，1027 支美股 walk-forward。
- **核心发现**：将 regime 状态**仅用于专家路由**（gating），**不**作为预测输入直接拼接；直接拼接 regime 反而同时损害预测精度与训练稳定性；soft routing 稳定优于 hard routing。
- **Framework mapping**：升级 §5 `volatility_forecaster` 与 §13.3 regime 接入方式——regime 信息应通过路由门控影响残差修正，而非作为特征进入主干。与 #16（regime 领先指标）互补。
- **信号设计**（opt-in）：
  - `regime_routed_vol_correction(base_pred, regime_state) -> residual_correction`：regime 状态变量仅输入 gating network；base predictor 不含 regime 特征；soft routing（`softmax` 权重），默认关闭 hard routing。
  - 优雅回退：无 regime 状态（初创/短史标的）→ 退化为容量匹配的 plain MLP（§5 基础路径），不报错。
  - 验证：walk-forward 滚动评估，RG-ResMoE 须在 VaR 校准误差上优于容量匹配 MLP 方可启用（过 #25 审计）。

#### §13.12.2 Calibration-Period-Aware Deployment Gate (arXiv:2608.12259)
- **论文**：Calibration Bets on the Past: Post-Training Quantization for Financial Time-Series Forecasting（cs.LG，2026-08-12）。跨截面波动率预测 PTQ 系统研究，7 架构 × 8 walk-forward 年 × 560 模型。
- **核心发现**：4-bit 激活量化下，校准方式成为预测性能首要决定因素——默认 abs-max 静态校准抹掉 11–62% 全精度 IC；改用 **percentile 校准**可恢复 53–94%；且**优选激活范围随市场状态变化**——窄范围在常态市提升分辨率，但当测试期市场离散度超过校准历史时优势丧失。
- **Framework mapping**：强化 §15.1 实时成本标定 / 部署纪律层——量化部署的激活校准窗口必须覆盖当前市场离散度 regime，否则退化为更稳健配置。延续 #33 ESS / #35 范围边界精神。
- **信号设计**（opt-in）：
  - `calibration_coverage_gate(live_dispersion, calib_dispersion_window) -> {'PASS','DEGRADE','FALLBACK_8BIT'}`：计算当前市场离散度相对校准窗口的分位；> 上尾阈值 → `DEGRADE`（缩窄量化位宽收益预期）/ 远超 → `FALLBACK_8BIT`（或 weight-only 4-bit）；默认 8-bit 激活或 weight-only 4-bit 为稳健 fallback。
  - 优雅回退：无实盘/历史校准数据 → 保留全精度或 8-bit，记日志，不强制 4-bit。
  - 验证：每条部署 path 记录校准窗口覆盖度，纳入 `audit_checklist()`（#25）。

#### §13.12.3 Disentangled Alpha/Beta Triggers + Epistemic Covariance Shrinkage (arXiv:2608.12283)
- **论文**：Large Language Model-Driven Small-Capitalization Trading: Integrating Financial News Sentiment, Macroeconomic Indicators, and Technical Signals（q-fin.PM，2026-08-12）。Russell 2000，不确定性感知（aleatoric + epistemic 分解）注入协方差。
- **核心发现**：将模型风险分解为**认知（epistemic）/ 偶然（aleatoric）**两类并直接注入配置协方差（而非仅调收益）；三种选股机制——pure-alpha（宏观未解释的个股异动）、pure-beta（个股异动前宏观/行业已动）、beta 交集；**分离的独立 alpha/beta 腿通常优于要求两者同时触发的交集**；最强保守组合为 pure-beta + GPT-4o-mini 情绪 + Student-t 目标 + 40 日持有 + 风险平价（Sharpe 2.33 @100bps）。
- **Framework mapping**：升级 §2 另类数据（新闻情绪）+ §13.11.6 情绪护栏（"分类≠收益"）。本文明示——**信号触发应解耦为 OR 而非 AND**，与 #43（情绪须过前瞻 IC 校正）一致；epistemic 不确定性 → 协方差收缩（呼应 §13.7 UQ）。
- **信号设计**（opt-in）：
  - `alpha_trigger(stock_features, macro_features) -> bool`：个股异动不被宏观因子解释时触发。
  - `beta_trigger(stock_features, macro_features) -> bool`：宏观/行业指标先于个股异动时触发。
  - `epistemic_shrinkage(cov, epistemic_var) -> cov_shrunk`：以 epistemic 不确定性缩放协方差，降低高不确定标的的配置权重。
  - 组合默认 `alpha_trigger OR beta_trigger`（非 AND）；情绪编码器保留为软确认，权重受 #18 上限约束。
  - 优雅回退：无宏观数据 → 退化为 pure-alpha 单腿；情绪模型未过 IC 校正（#43）→ 仅作软确认。

#### §13.12.4 Specification-Satisfaction Backtest Verification (arXiv:2608.10410)
- **论文**：Objective-oriented quantitative investment: A specification-driven framework for automated synthesis of trading strategy pipelines（q-fin.PM，2026-08-11）。OOQI：投资者意图形式化为可证伪条款，编译器验证逐条满足。
- **核心发现**：结果导向（result-oriented）选股常在高信息比但同时仅满足 25% 规范；规范导向满足 100% 规范但仅 5.5% 分数代价。因大装配空间搜索会**膨胀表观满足率**，须将满足率本身视为统计量，对**搜索宽度、时间留痕（temporal holdout）、随机装配零模型**做 deflation。
- **Framework mapping**：强化 §14 因子治理 / §13.9.6 `audit_checklist()`——把"in-sample 成功"视为需 deflation 的统计对象，新增规范满足度检验。与 #25 审计一致。
- **信号设计**（opt-in）：
  - `spec_satisfaction_test(pipeline, spec_clauses, search_width, temporal_holdout) -> {'satisfied':bool, 'deflated_rate':float, 'null_p':float}`：对每条可证伪规范条款逐条验证；表观满足率须经搜索宽度 deflation + 时间留痕 + 随机装配零模型校正；`null_p` 不显著（即优于随机装配）方可采信。
  - 接入 `audit_checklist()`：任何经大量组件搜索得到的策略，须报告 `deflated_rate` 与 `null_p`。
  - 优雅回退：无规范条款 → 退化为既有 IC/稳定性检验。

#### §13.12.5 Inter-Sectoral Imbalance Monitor (arXiv:2608.12023)
- **论文**：Sectoral inter-dependencies drive the loss of structural balance in signed financial networks（physics.soc-ph，2026-08-12）。S&P 500 符号相关网络，结构平衡极化分解。
- **核心发现**：系统性风险期，结构失衡**主要源于行业间（inter-sectoral）交互而非行业内（intra-sectoral）**；全球极化可 regression 解释为宏观变量（供应链中断 + 通胀不确定性）。
- **Framework mapping**：升级 §2 板块轮动 / §13.11.7 板块嵌入横截面异质性——新增**行业间失衡**读数作为系统性风险状态。与 #39 暴露图结构互补。
- **信号设计**（opt-in）：
  - `intersectoral_imbalance_index(corr_matrix, sector_labels) -> {'index':float, 'intra':float, 'inter':float}`：将相关矩阵分解为符号网络，按 triadic motif 极化度量，分离 intra/inter 分量；`inter` 分量上升超阈值 → 系统性风险告警（收紧否决项、降 `risk_scale`）。
  - 优雅回退：无板块标签（单标的）→ 退化为全局极化/吸收比；仅作监控状态，不作方向信号。

#### §13.12.6 Lower-Spectrum Synchronization Factor (arXiv:2608.09641)
- **论文**：Lower spectrum of financial correlation matrices: a new perspective on market synchronization（q-fin.ST，2026-08-10）。相关矩阵**最小特征值**含市场同步信息。
- **核心发现**：经典 PCA/RMT 只看最大特征值（主导市场因子）；最小特征值同样携带有效市场结构信息，在描述性与**预测性**设定下均验证有效。
- **Framework mapping**：升级 §13.8.3 去噪相关 / §2 市场广度——新增**下谱同步因子**作为广度/同步的补充读数。与 #39 结构建图呼应。
- **信号设计**（opt-in）：
  - `lower_spectrum_sync_factor(corr_matrix, k=min_eig_count) -> float`：取相关矩阵最小 k 个特征值聚合（如均值/轨迹）；作为市场同步/分散度反向读数（下谱越低 → 同步越高/分散越差）。
  - 优雅回退：相关矩阵退化（标的过少）→ 回退上谱 PCA 主导因子；下谱仅作辅助确认。

#### §13.12.7 FOMC Pre-Announcement Volatility Gate (arXiv:2608.10693)
- **论文**：When the Fed Speaks: Dynamics and Forecasts of the Volatility Surface（q-fin.ST，2026-08-11）。IV 曲面在 FOMC 预定会议前的预公告效应。
- **核心发现**：IV 在公告前上升，短期限 OTM 期权、高波动 regime 下更显著；ML（CNN-2D-LSTM）可学习预公告不确定性，但直接对 IV 曲面建模受噪声限制。
- **Framework mapping**：升级 §5 波动率预测 + §13.10.2 事件异质性护栏——新增**事件日历驱动的波动预公告闸门**。与 #16 regime 领先指标协同。
- **信号设计**（opt-in）：
  - `fomc_preevent_gate(calendar, today, vol_surface) -> {'window':bool, 'elevated_uncertainty':bool}`：距 FOMC 会议 N 日（默认 1–2 日）内 → `window=True`，收窄 sizer、抬升 `risk_scale`；结合 IV 曲面预公告抬升确认 `elevated_uncertainty`。
  - 优雅回退：无 IV 曲面数据 → 仅用日历窗口；非美股/无 FOMC 标的 → 退化为通用事件日历闸门（财报/央行）。

#### §13.12.8 Classification-Boundary Proximity Monitor (arXiv:2608.12634)
- **论文**：The Price of Permission: Classification Uncertainty in Constrained Capital Markets（q-fin.ST，2026-08-12）。受限资本市场（如 Shariah 合规筛选）的**分类不确定性**→ 允许投资者基数（permitted investor mass）。
- **核心发现**：二元合格标签不指示可行投资者基数是否碎片化或临近变更；规则分歧 + 距边界邻近度可排序下月筛选隐含转换。证据支持将**分类风险作为组合监控状态**（非无条件溢价）。
- **Framework mapping**：升级 §2 基本面筛选 / 准入——A 股类比：ST 状态、指数调整（调入/调出）、沪股通/深股通标的变动等"分类边界邻近"作为**监控状态**而非可交易 alpha。呼应 #43 准入纪律。
- **信号设计**（opt-in）：
  - `eligibility_proximity_monitor(stock, rulebooks, boundary_dist) -> {'proximity':float, 'disagreement':float, 'state':'MONITOR'}`：当标的 eligibility 临近规则边界或多家规则书分歧时 → 标记 `MONITOR` 状态（非交易信号）；仅触发组合层监控（如降低集中度、准备再分类）。
  - 优雅回退：无多规则书 → 仅用单一边界距离；仅作监控，绝不作 sizer 或方向信号。

> **Guard / 负结果落位（呼应证据纪律）**：
> - **Triadic Stress Index（arXiv:2608.10788）**：TSI 对相关性网络的 per-node 集中度分解（diag(A³)）优于吸收比，OOS F1 +0.273；但 **lead-lag 峰值在零滞后——这是同步（coincident）状态指数，非前瞻预测**。落位为**实时集中度监控 + per-node 归因**（与 §13.12.5 网络失衡监控并列），**明确禁止**当作领先信号使用。
> - §13.12.3 / §13.12.8 的信号均定义为**监控状态或软确认**，非直接 sizer/方向信号，避免越过 #43 / #18 护栏。

---

## 13.13 This-Week arXiv Integration (2026-08-17 ~ 2026-08-23)

Crawled the arXiv **q-fin** `pastweek` listing (announcements 2026-08-17 → 2026-08-21, ~50+ papers incl. cross-lists) plus the `q-fin.TR` API set; scanned all titles, read 8 abstracts, and selected 8 papers grouped into 8 subsections with a direct, non-speculative mapping. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.12.

This week's theme is **interpretable/structural features + evidence-integrity gates**: three papers supply *model-free, transparent features* (Itô signatures, correlation-reconfiguration rate, representation crowding), two upgrade the *volatility/risk machinery* (cross-asset rough-vol, CVaR state-dependent sizing), and three are *guard-rails / diagnostic engines* (LLM calibration-viability checkpoint, microstructure stress simulation, stable-RL auxiliary-task discovery). Notably, §13.13.6 is a **negative-result guard** — it says "your expensive LLM signal may be degenerate; verify calibration transmits to forecast," not new alpha.

#### §13.13.1 Tradable Itô Signatures: 模型无关可解释路径特征 (arXiv:2608.18120)

**Paper:** "Tradable Itô Signatures: A Model-Free, Interpretable Framework for Dynamic Hedging" (Guo, Wang, Zhang; submitted 2026-07-14)

**Method:** The Itô signature transform turns asset-price paths into a set of *linear* features that universally represent nonlinear functions on time series. Each discretized signature component can be perfectly replicated by a simple self-financing strategy using only the underlying and cash — making each component a **tradable, transparent hedging basis**. Avoids estimating future conditional expectations. Empirically strong sample efficiency at far lower compute than NN benchmarks; a signature-kernel-weighted variant localizes estimation to similar historical paths.

**Framework mapping:** Upgrades **§2 trend/structure factors** and pairs with **§13.11.2 exposure graph** and the interpretability philosophy of **§13.8.6 / §13.10.7**. Signature components are *model-free, interpretable* features for dynamic hedging/derivative payoffs — a natural **"signature feature" factor** that is transparent (each term = a tradable strategy) and resistant to NN overfitting. Avoids the "black-box factor" failure mode flagged in #43/#37.

**Signal design (opt-in, default OFF):**
- `signature_features(prices, depth=3)` → intercept + level + iterated 2D/3D integrals; feed as interpretable inputs to L2/L3 scoring (e.g. a microstructure/trend "signature factor"), replacing or augmenting raw-moment features.
- `signature_kernel_localize(query_path, hist_paths, k)` → kNN localization in signature space (the paper's kernel-weighted variant) for path-similar estimation.
- **Admission:** requires ≥ ~20 bars for stable signatures; graceful fallback to raw return moments when path length < minimum. Enable via `ENABLE_SIGNATURE_FEATURES` in `config.py`.
- **Caveat:** validated on S&P 500 index options hedging; A-share application must clear `audit_checklist()` (#25) + ESS gate (#33) and must **not** replace veto rules. Treat as a factor input, not a sizer.

#### §13.13.2 Reconfiguration Premium: 共动结构重构速率作为未定价维度 (arXiv:2608.20020)

**Paper:** "The Reconfiguration Premium: Co-movement Structure as an Unspanned Dimension of the Variance Risk Premium" (Carvalho; submitted 2026-08-20)

**Method:** Measures the *rate* at which the cross-sectional organization turns — the mean squared sine of the principal angles between subdominant eigenspaces of consecutive 12-month S&P 500 correlation matrices. A typical month rewrites ~1/5 of the structure and carries 4/5 forward. This rate is **priced**: it couples to the aggregate variance risk premium at t = 5.40, while no level measure correlates above 0.32 and the implied-correlation surface spans ≤ 6.7% of it. Only the *persistent* component is priced (premium compensates pace of revision, not distance traveled). Mechanism is prepayment: implied variance rises on impact, realized vol follows 2–3 quarters later (simulated-null p < 0.03 at h = 1–9). Three pre-registered nulls hold: no timing alpha, no crash protection, downside inseparable from intensity.

**Framework mapping:** Upgrades **§2 market breadth / correlation-regime**, **§13.3 regime**, **§13.8.3** denoised-correlation breadth, and **§13.11.2** exposure graph. The contribution is a *velocity* of correlation-structure change — strictly superior to a static correlation *level* as a regime input.

**Signal design (opt-in, default OFF):**
- `correlation_reconfiguration_rate(corr_t, corr_{t-12m})` → mean-squared-sine of principal angles between subdominant eigenspaces; feed `_detect_regime()` as a **structural-velocity read**.
- High rate ⇒ structural instability ⇒ tighten `risk_scale` / widen CI (pairs with #31/#43).
- **Admission:** requires ≥ 12-month rolling correlation history; recompute monthly; graceful fallback to eigenvalue-gap / breadth rate-of-change when < 12m.
- **Caveat (evidence discipline):** the paper's three pre-registered nulls make clear this is a **risk premium, not a timing alpha**. Use as risk/regime modulation only — never as a directional signal.

#### §13.13.3 Market Conditioning Representation: 表征拥挤与惯例多重性 (arXiv:2608.18299)

**Paper:** "The Market's Conditioning Representation: Equilibrium, Crowding, and Convention Multiplicity" (Rodriguez Dominguez; submitted 2026-08-18)

**Method:** Endogenizes the market's conditioning architecture: portfolios choose representations whose induced exposures affect prices. A *representation equilibrium* is the fixed point of the configuration–price–certification loop. It separates **position crowding** (market impact) from **representation crowding** (driver-space overlap, priced via a basis-invariant information-capacity cost). A spectral statistic combining cross-impact, covariance, and deployed capacity determines three position-path regimes: below 0.5 the fundamental solution is unique; at the boundary only innovation-free deviations remain; above it, destabilizing directions support a continuum of self-confirming conventions. The multiplicity threshold is *not estimated in data* — only an out-of-sample, driver-specific signature is documented.

**Framework mapping:** Extends **§13.8.3 crowding / §13.10.7 A-share herding** and **§13.11.7 sector embeddings**. Moves crowding from *return co-movement* to *driver-space overlap* (representation crowding), and supplies a spectral crowding/instability monitor feeding `risk_scale`.

**Signal design (opt-in, default OFF):**
- `representation_crowding_read(cross_impact, cov, deployed_capacity)` → spectral statistic ρ; ρ > 0.5 ⇒ convention-multiplicity / destabilizing regime ⇒ flag crowding, tighten position caps; ρ at boundary ⇒ only innovation-free deviations admissible.
- **Admission:** requires cross-impact estimates (from order-flow / LOB or a proxy); graceful fallback to CSAD/LSV herding (§13.10.7) when cross-impact unavailable.
- **Caveat (evidence discipline):** the multiplicity threshold is *not estimated in data* — only an out-of-sample signature is documented. Treat as a **diagnostic / monitoring state**, never a precise trigger; pair with §13.12.5 inter-sectoral imbalance. Avoids 越过 #43 / #18.

#### §13.13.4 Rough Volatility Across Assets: 跨资产粗糙波动率标尺 (arXiv:2608.16749)

**Paper:** "Rough Volatility Across Assets" (Mouti; submitted 2026-08-17)

**Method:** Measures volatility roughness on a common pipeline across 3,926 US equities, 34 CME futures roots, rates, FX, commodities, and options on 44 underlyings (2010–2025). Realized vol is **rough everywhere**. Class-median Hurst estimate: 0.05 (livestock) → 0.07–0.10 (rates, FX, agriculture, energy, metals) → 0.13 (single stocks) → 0.20 (equity indices). Option-implied H is only identifiable where the leverage effect gives a clean skew (indices 0.21–0.28, just above realized). Provides a mean-reversion contamination correction for the fOU second-moment estimator and a failure taxonomy.

**Framework mapping:** Upgrades **§2 volatility factor**, **§13.3 regime**, **§13.8.5** tail/vol gate, **§13.11.3** long-memory drawdown, and **§13.10.2** event-heterogeneity. Supplies a *cross-asset empirical Hurst baseline* that calibrates the rough-vol regime read and the long-memory drawdown exponent (§13.11.3's T^(H−1/2) scaling), and a calibration correction relevant to that estimator.

**Signal design (opt-in, default OFF):**
- `roughness_regime(hurst_estimate, asset_class)` → compare estimated H to the cross-asset median table (asset-class baseline); deviation ⇒ vol-regime classification; feed §13.8.5 tail gate and §13.11.3 drawdown exponent.
- Apply the mean-reversion contamination correction when log-realized-vol has additive noise.
- **Admission:** requires ≥ N obs for a stable H; graceful fallback to ATR / realized-vol z-score when H estimate is unstable. H is a **regime descriptor, not a directional signal**.
- **Caveat:** implied-vol H estimation **fails** (R² ≈ 0) for rates/FX even though realized vol is rough — do **not** rely on implied skew there; use realized.

#### §13.13.5 Dynamic Portfolio Optimization under CVaR Constraints: 状态依赖的非对称再配置 (arXiv:2608.20179)

**Paper:** "Dynamic Portfolio Optimization under CVaR Constraints" (Hu, Pesenti, Shi; submitted 2026-08-20)

**Method:** Continuous-time dynamic portfolio optimization under a terminal-loss CVaR constraint. The auxiliary-threshold CVaR representation gives existence + strong duality without market completeness. A dual-based nested bisection–golden-search over threshold + Lagrangian converges to the optimal control. When the constraint is nonbinding → Merton policy; when binding → **state-dependent**: the investor reduces risky exposure after adverse outcomes but preserves (and near maturity may increase) exposure after favorable ones — an **asymmetric reallocation across states, not uniform de-risking**. Nontraded endowment risk amplifies the conservative adjustment; price impact lowers desired positions/speeds.

**Framework mapping:** Upgrades **§5 position sizing**, **§13.7 risk gate**, **§13.9.4 CVaR allocation**, and **§13.11.4** Wasserstein DRO. Key upgrade: a CVaR constraint yields *state-dependent asymmetric* reallocation, refining the tail-risk gate (#11/#17) and the conformal-Kelly sizing (§13.11.1) with a state-contingent rule.

**Signal design (opt-in, default OFF):**
- `cvar_state_dependent_sizing(posture, terminal_cvar_budget)` → after an adverse P&L shock, scale down risky weight; after a favorable one, preserve or (near horizon) increase — asymmetric; replaces blanket vol-target de-risking.
- **Admission:** requires a terminal CVaR budget estimate (from §13.7 / §13.9.4); graceful fallback to symmetric vol-target when CVaR budget unavailable.
- **Caveat:** the asymmetric rule needs a *verified* shock classifier; pair with `audit_checklist()` (#25) before trusting state-dependent sizing. Consistent with the §13.11.1 honest-OOS caveat.

#### §13.13.6 Calibration-Induced Degeneracy in LLM Forecasting: 校准可行性检查点 (arXiv:2608.20304)

**Paper:** "Calibration-Induced Degeneracy in LLM Financial Forecasting: An Audit-Trailed Case Study on Next-Day Market Risk" (Mohanty; submitted 2026-08-20)

**Method:** Costly LLM features only matter if calibration lets them affect the forecast. Documents a failure: full-history scoring preceded the 2022 calibration; calibration then set **all four LLM weights to zero** → the 856 later scores could not affect evaluation ("calibration-induced degeneracy"). Allowing signed weights reactivated the mappings; none improved forecasts after familywise correction. By contrast, a near-zero-cost **headline count** reduced SPY variance-forecast loss by 0.001720 (95% FI [0.000719, 0.002830]). Proposes a **calibration-viability checkpoint**: fit the mapping, perturb the feature over prespecified calibration values, and require a meaningful forecast response *before* acquiring holdout/paid features. Uses no holdout outcomes.

**Framework mapping:** A strong **guard-rail** on **§2 alternative-data (news/LLM sentiment)**, **§13.8.6**, **§13.10.7** market-aligned sentiment, **§13.11.6** "classification ≠ return," and **§13.12.3** disentangled alpha/beta. A paid LLM feature that passes fitting but whose calibrated weights → 0 is *degenerate*; the cheap baseline (headline count) beats it. Mandates a **calibration-viability checkpoint** before any alt-data/LLM feature is acquired or trusted.

**Signal design (guard, opt-in, recommended ON for all alt-data features):**
- `calibration_viability_checkpoint(feature_fn, calibration_grid)` → fit mapping on in-sample, sweep the feature over prespecified calibration values, require a forecast-response Δ beyond a meaningful threshold *before* acquiring holdout/paid features; if calibrated weights → 0 (or response is flat), **reject** the feature as degenerate.
- **Admission:** applies to **all** alt-data/LLM features (§13.10.7, §13.11.6, §13.12.3). Uses no holdout outcomes, so it is a *pre-acquisition gate*. Stricter than #43 (it checks calibration *transmission*, not just IC).
- **Caveat:** this is a **negative-result guard**, not new alpha. It lands as a governance checkpoint in §14 / §13.10.4. Pair with #43 (IC must survive multiple-testing) — calibration-viability is the *necessary* precondition for any IC claim to be meaningful.

#### §13.13.7 M3 Generative Foundation Model for Microstructure: 反事实订单流仿真与压力测试 (arXiv:2608.19227)

**Paper:** "M3: A State-Event Generative Foundation Model for Market Microstructure Dynamics" (Zhang et al.; submitted 2026-07-29)

**Method:** M3 is a state-event generative foundation model for microstructure that generates future order-flow trajectories while accounting for the evolving interaction between order events and LOB liquidity. Trained on large-scale order-level stock data; shows predictable scaling, reproduces key stylized facts, and enables simulation-based forecasting, **stress testing**, and market-impact analysis — i.e. counterfactual trajectory-level simulation.

**Framework mapping:** Upgrades **§13.10.6 passive market impact**, **§13.12.5 inter-sectoral imbalance**, and **§13.13.3 representation crowding**. M3 supplies *counterfactual LOB trajectories* → a simulation engine for stressing market impact and liquidity under hypothetical scenarios, feeding the cost/impact calibration (§13.10.6) and the crowding/imbalance monitors with synthetic stress paths.

**Signal design (opt-in, default OFF):**
- `microstructure_stress_sim(lob_state, scenario)` → generate counterfactual order-flow / LOB paths under a stress scenario (e.g. liquidity withdrawal); estimate the expected market-impact / fill-probability distribution to calibrate `simulated_broker` cost model (§13.10.6) and stress the crowding read (§13.13.3).
- **Admission:** requires LOB / order-flow data (A-share L2); graceful fallback to historical stress replay when LOB unavailable. Configure via `ENABLE_MICRO_SIM`.
- **Caveat:** a *generative* model — validate that trajectories reproduce stylized facts (the paper's check) before trusting impact estimates; pair with §13.12.4 specification-satisfaction backtest. It is a **scenario generator, not a directional signal**.

#### §13.13.8 Self-Supervised Auxiliary Task Discovery for Stable RL in Trading: 自动发现辅助任务稳定训练 (arXiv:2608.15841)

**Paper:** "Self-Supervised Auxiliary Task Discovery for Stable Reinforcement Learning in Stock Trading" (Orra, Choudhary, Thakur; submitted 2026-08-16)

**Method:** RL for stock trading suffers from non-stationarity and noisy rewards. Proposes a self-supervised framework that *automatically discovers* auxiliary tasks (formulated as General Value Functions) to enrich state representation and stabilize training. Two networks: a main network (policy + aux predictions) and a secondary network that generates aux-task definitions via learned cumulants + discount factors, updated by a meta-gradient accounting for long-term trading impact. Evaluated on DJI, FTSE, Sensex, TAIEX — more robust learning and improved trading vs baselines.

**Framework mapping:** Upgrades **§15.3 online-learning guard** and **§15.4 ML-portfolio scope boundary**, and pairs with **§13.10.3 shadow-before-swap**. RL trading is in-scope only as a *meta-stabilizer*; this paper's auto-discovered auxiliary tasks address the #46 scope-boundary concern (fixed auxiliary designs fail across regimes) by discovering *regime-adaptive* aux tasks.

**Signal design (opt-in, default OFF; only if an RL component is enabled):**
- `stable_rl_aux_discovery(state, policy_net, aux_net)` → meta-gradient updates aux-task definitions (cumulants + discount) to maximize long-term trading stability; use as a *training-stability protocol* for any in-skill RL component, gated by §15.3 + `shadow_before_swap`.
- **Admission:** applies only if an RL component is enabled (§15.4 boundary); otherwise N/A. Requires the dual-network + meta-gradient infra; graceful fallback to manually-designed aux tasks or disable RL.
- **Caveat:** improves *stability/robustness*, not necessarily alpha; pair with §13.12.4 spec-satisfaction backtest + #25 before any RL promotion.

> **本周集成小结**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。信号设计以「函数签名 + 准入条件 + Caveat」表述，延续 §13.6–§13.12 的文档化范式。其中 §13.13.6（校准诱导退化）为**负结果护栏**，明确"昂贵 LLM 信号可能退化，须先验证校准是否传导至预测"，非新 alpha。

---

## 13.14 This-Week arXiv Integration (2026-08-24 ~ 2026-08-30)

Crawled the arXiv **q-fin** `pastweek` listing (announcements 2026-08-24 → 2026-08-28, ~60+ papers across q-fin.{CP,PM,ST,RM,MF,TR} + cross-lists from cs.LG/cs.AI/stat.ML/cond-mat/econ) plus the per-category pastweek pages to recover the Tue-25 overflow; scanned all titles, read 9 abstracts, and selected 9 papers grouped into 9 subsections with a direct, non-speculative mapping. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.13. Two of the nine (§13.14.5, §13.14.9) are re-announced this week via cross-list/replacement though originally submitted earlier in 2026; both are highly relevant and kept, with original dates noted.

This week's theme is **backtest evidence-discipline upgrade + growth-optimal / generalized-risk allocation + rebalancing & systemic-stability monitoring + spectral/coherence calibration guards**: MinervaScore turns the backtest audit from a checklist into a *quantitative post-selection robustness grade*; KellyBoost and quadratic-risk Markowitz upgrade the *sizing engine*; the loop-gain matrix and systemic-risk GNN upgrade *rebalancing & contagion monitoring*; option-implied crash signals and cross-regime BO refine *regime-dependent signal gates*; and the temporally-correlated random-matrix result plus the same-day directional benchmark are *calibration/skepticism guards* (the latter a negative-leaning benchmark).

#### §13.14.1 MinervaScore: 回测后选择稳健性评级 (arXiv:2608.23808)

**Paper:** "Equity Strategy Backtesting: Luck or Edge? The MinervaScore as a Statistical Robustness Grade" (Santoni, Jouanne, Scullin; submitted 2026-08-24)

**Method:** A post-selection robustness grade that combines four established validation quantities — Deflated Sharpe Ratio (DSR), Probability of Backtest Overfitting (PBO), Superior Predictive Ability (SPA), Minimum Track Record Length (MTR) — with a regime-stability diagnostic. Each is converted to a signed margin from its admissibility threshold, aggregated into a raw score, mapped to a 0–100 display tied to a binary Robustness Seal (≥ 80 only when all five gates pass). Calibrated on 359,062 production backtest records. AUROC 0.989 vs true signal in synthetic markets with known ground truth; but a pre-registered real-market test showed **no significant forward relationship** (Spearman ρ_s = 0.013, p = 0.40) — the score ranks statistical support, not the probability of future profit.

**Framework mapping:** Upgrades **§13.12.4 spec-satisfaction backtest verification** and **`audit_checklist()` (#25)**, and pairs with **§13.10.4 backtest audit**. Moves the backtest gate from a *pass/fail checklist* to a *continuous, multi-component robustness grade* with an explicit Robustness Seal — directly attacking the "search luck vs genuine edge" failure mode (#25 already flags purge/embargo/point-in-time; MinervaScore adds the post-selection multiplicity accounting).

**Signal design (opt-in, default OFF; recommended ON as a pre-promotion gate):**
- `minervascore(backtest_record)` → {DSR, PBO, SPA, MTR, regime_stability} margins → 0–100; returns `robustness_seal` (True only if score ≥ 80 AND all 5 gates pass). Wire as a **mandatory pre-promotion gate** before any strategy leaves `shadow_before_swap` (#32) / goes live.
- **Admission:** requires the backtest to already expose candidate-count, OOS validation, and history length (the three quantities standard summaries omit). Graceful fallback to `audit_checklist()` (#25) when components unavailable.
- **Caveat (evidence discipline):** the score **does not predict future profit** (real-market pre-registered ρ_s = 0.013, p = 0.40). It is an *auditing/reporting layer*, not alpha — and must never be read as "this strategy will make money." Pairs with #25; strengthens the §13.13.6 calibration-viability spirit (acquire/trust only what survives evidence).

#### §13.14.2 KellyBoost: 增长最优梯度提升树组合 (arXiv:2608.23393)

**Paper:** "KellyBoost: Growth-Optimal Portfolio Construction with Gradient-Boosted Trees" (Jiayu Li; submitted 2026-08-24)

**Method:** A single multi-output XGBoost whose softmax output *is* the portfolio: with y the vector of per-asset holding-period returns, the training loss is −log(1 + w·y), the negative log growth rate, so the fitted model is the growth-optimal (Kelly) allocation conditioned on the features. The objective is **exact** (not a surrogate): closed-form gradient, analytic diagonal Hessian, and full Hessian, all finite-difference verified; ships a dependency-free reference engine.

**Framework mapping:** Upgrades **§13.11.1 conformal-Kelly sizing**, **§5 position sizing**, and **§15.4 ML-portfolio layer**. Bridges *Kelly growth-optimality* with a *tree-ensemble feature map* — the portfolio becomes a directly-trained growth-optimal function of features, refining the fractional-Kelly sizing of §13.11.1 with a learnable, feature-conditioned allocation.

**Signal design (opt-in, default OFF):**
- `kellyboost_alloc(features, returns)` → multi-output XGBoost softmax weights maximizing the exact growth rate −log(1+w·y); use as a feature-rich drop-in for §13.11.1 sizing when feature coverage is rich.
- **Admission:** requires feature matrix + per-asset holding-period returns; apply **fractional Kelly** (kelly_fraction ≤ 0.5, per #38) — full-Kelly is aggressive; graceful fallback to §13.11.1 conformal-Kelly when features thin. Must clear walk-forward (#25) + ESS gate (#33); A-share features must be point-in-time (§13.10.7).
- **Caveat:** tree ensembles can overfit (#37/#43); the exact-growth objective does not by itself guarantee OOS growth — require `audit_checklist()` (#25) + ESS (#33) before trusting. Consistent with #38's "calibration ≠ growth" warning.

#### §13.14.3 The Loop-Gain Matrix: 耦合再平衡反馈的稳定性盲区 (arXiv:2608.22768)

**Paper:** "The Loop-Gain Matrix: Coupled Rebalancing Feedback and the Blind Spots of Scalar Stability Monitoring" (Jihwan Woo; submitted 2026-08-24)

**Method:** Leveraged-ETF complex stability is governed by the **spectral radius ρ(L)** of a loop-gain matrix L, not by any single product's scalar loop gain — scalar per-product monitoring *underestimates* system feedback by construction. Two blind spots: (i) cycle amplification (ρ(L) ≥ max_i l_ii for nonnegative coupling, strict under two-way coupling); (ii) transmitted displacement (arises under one-way coupling, invisible to the receiver's own gain). A reduced-form estimator of L needs only prices + public fund assets (via cross-asset overnight reversals). In the 2026 Korean single-stock LETF episode it detects transmission from the SK Hynix complex into Samsung's close (DiD z = −2.82; p = 0.0055), with ~41% of Samsung's closing-displacement variance imported — invisible to its own "moderate" scalar gain of 0.24.

**Framework mapping:** Upgrades **§13.10.3 shadow-before-swap / rebalancing discipline**, **§13.13.5 state-dependent reallocation**, and **§13.10.6 market-impact**. Reframes rebalancing-risk monitoring from *per-product scalar gain* to a *coupled (complex × venue) matrix spectral radius* — directly exposing the feedback blind spots that scalar monitoring misses.

**Signal design (opt-in, default OFF; monitoring state):**
- `loop_gain_matrix(complex_prices, fund_assets)` → estimate L via cross-asset overnight reversals; compute ρ(L); elevated ρ(L) vs scalar gains ⇒ flag *systemic rebalancing-feedback risk* ⇒ tighten rebalancing cadence / widen impact buffer (§13.10.6) / lower `risk_scale`.
- **Admission:** requires ≥ 2 correlated underlyings with public fund AUM (LETF/ETN complexes, A-share leveraged/futures complexes); graceful fallback to per-product loop-gain when matrix inestimable. Estimator is convention-sensitive — report measurement-convention sensitivity.
- **Caveat:** a *monitoring/diagnostic state*, not a directional signal. Organize monitoring around the (complex × venue) matrix, not products (#43/#18 discipline). Pairs with §13.12.5 inter-sectoral imbalance.

#### §13.14.4 Generalizing Markowitz by a Quadratic Risk Measure: 广义二次风险配置 (arXiv:2608.24449)

**Paper:** "Generalizing Markowitz Portfolio Optimization by a Quadratic Risk Measure" (Gasparavičius, Grigutis; submitted 2026-08-25)

**Method:** The key closed-form results of classical Markowitz (variance risk) remain available under a broader class of **strictly convex quadratic risk measures**: replace the covariance matrix with an arbitrary symmetric positive-definite matrix and allow additional linear + constant terms. Closed forms are derived for the efficient frontier, global-minimum-risk portfolio, maximum-Sharpe portfolio, Capital Market Curve, tangency portfolio, and maximum-utility portfolio. A new geometric phenomenon: under the generalized measure the **tangency portfolio no longer coincides with the maximum-Sharpe portfolio**.

**Framework mapping:** Upgrades **§5 position sizing**, **§13.9.4 CVaR allocation**, and **§13.11.4 Wasserstein DRO**. Supplies a *drop-in generalized quadratic-risk solver* covering transaction-cost penalties, benchmark-relative optimization, covariance regularization, and factor models — all within one closed-form family, refining the mean-variance core of §5.

**Signal design (opt-in, default OFF):**
- `quadratic_risk_portfolio(R, lin, const, mu)` → closed-form weights for efficient frontier / tangency / max-Sharpe under generalized quadratic risk R (e.g. shrunk/regularized covariance, transaction-cost quadratic penalty, factor-model risk). Use as a replacement for the §5 mean-variance solver.
- **Admission:** requires SPD risk matrix R; graceful fallback to classical Markowitz (variance) when R reduces to Σ. Validate OOS vs §13.11.4 Wasserstein DRO.
- **Caveat:** stays within the *quadratic-risk class* (not for CVaR/DRO explicitly); because tangency ≠ max-Sharpe under generalization, the objective must be chosen **explicitly** (do not assume the classical coincidence). Theoretical; pair with #25/#33 before live sizing.

#### §13.14.5 Option-Implied Signals and Crash Risk: 区间依赖的崩盘信号 (arXiv:2608.26115)

**Paper:** "Option-Implied Signals and Crash Risk: Predictability and Machine-Learning Evidence from U.S. Equity Options" (Li, Wang; submitted 2026-06-10, re-announced in q-fin.ST pastweek 2026-08-28)

**Method:** Re-estimates canonical option-implied predictability on a unified 2015–2026 panel of 12.36M U.S. equity firm-day observations across 10,026 underlyings, split into three regimes (late-post-crisis low-vol 2015–2019; high-vol transition 2020–2022; AI/mega-cap concentration 2023–2026). The Xing et al. (2010) smirk–return relation **decays**: next-month univariate smirk coefficient falls from −0.023 (t = −5.5) in 2015–2019 to an insignificant −0.006 (t = −1.5) in 2023–2026, turning positive at the 3-month horizon. By contrast, the Cremers–Weinbaum IV spread and a Bakshi-style risk-neutral skewness stay significant across regimes and specs. A boosted tree beats linear models for next-month return only in the AI/mega-cap regime (R²OOS +1.29 vs +0.07); for 5-day crash classification AUC is highest in calm markets (0.706) and lowest in the high-vol transition (0.561).

**Framework mapping:** Upgrades **§13.8.5 tail / CVaR gate** and **§13.13.4 cross-asset rough-vol**. Supplies *regime-dependent option-implied crash inputs*: the IV spread and risk-neutral skewness are robust across regimes (use them), while the canonical smirk is regime-decayed (do not use stale coefficients) — refining the tail-risk gate with regime-conditioned signal selection.

**Signal design (opt-in, default OFF; feeds §13.8.5 tail gate):**
- `option_implied_crash_gate(iv_spread, rn_skew, regime)` → use Cremers–Weinbaum IV spread + RN skewness (NOT the weakening smirk) as crash-risk inputs to §13.8.5 tail gate; regime-switch the model (linear vs tree by regime, tree only where edge exists).
- **Admission:** requires option-chain IV spread + RN-skew series (A-share options thin → graceful fallback to §13.8.5 parametric tail). 5-day crash AUC only 0.561 in high-vol — weak; treat as a *risk modulator*, not a directional signal.
- **Caveat (evidence discipline):** the smirk signal is **regime-decayed** (insignificant post-2023) — never ship stale smirk coefficients; the boosted-tree edge is regime-localized (AI/mega-cap only). Pairs with #18/#31 — option-implied predictability is real but regime-dependent.

#### §13.14.6 Systemic Risk Transmission: 时序多重图神经网络 (arXiv:2608.27295)

**Paper:** "A Temporal Multiplex Graph Neural Network for Systemic Risk Transmission in Global Banking" (Umeorah, Fadina; submitted 2026-08-27)

**Method:** A Temporal Heterogeneous Multiplex GNN assesses systemic risk and contagion channels in global banking. Builds a harmonized quarterly panel (bank fundamentals + CDS spreads + macro) represented as dynamic multiplex networks linking banks via financial similarity and liquidity co-movement, augmented with country-level macro relationships. Integrates graph convolution with recurrent GRU dynamics and a learnable fusion gate capturing time-varying reliance on alternative contagion channels. Outperforms econometric/ML/graph benchmarks for short-term CDS-spread changes; provides interpretable bank-level systemic importance (stress testing), country-level spillovers, and transmission pathways via edge-perturbation analysis.

**Framework mapping:** Upgrades **§13.12.5 inter-sectoral signed-network imbalance** and **§13.13.3 representation crowding**. Supplies a *temporal multiplex network* view of contagion with interpretable transmission pathways (edge perturbation) — a richer systemic-risk overlay than the static signed-network imbalance of §13.12.5.

**Signal design (opt-in, default OFF; macro/systemic overlay):**
- `systemic_risk_read(multiplex_net)` → bank-level systemic importance + country spillover + transmission pathways; feed as a *macro/systemic-risk overlay* to `risk_scale` / regime (§13.3). Edge-perturbation analysis → identify contagion channels to monitor.
- **Admission:** requires bank fundamentals + CDS + macro panel (A-share: needs domestic interbank/CDS proxies; quarterly frequency = slow). Graceful fallback to §13.12.5 intersectoral imbalance index.
- **Caveat:** trained on global banking CDS; A-share application needs domestic proxies and is low-frequency. Diagnostic/monitoring, not alpha. Pairs §13.12.5.

#### §13.14.7 Cross-Regime Bayesian Optimisation for Signal Generation: 跨regime稳健信号搜索 (arXiv:2608.27076)

**Paper:** "Tabular Deep Learning for Algorithmic Trading: Cross-Regime Bayesian Optimisation for Equity Signal Generation" (Le Grice; submitted 2026-08-27)

**Method:** Five model classes trained on ~300 large-cap US equities over 11 years, with Bayesian optimisation configured to target trading performance **across three statistically different regimes** (not just in-sample fit). Regime-robust hyperparameter selection yields OOS generalisation: signal precision stays above the random baseline across all four test quarters; portfolio performance degrades slowly under simulated input noise before collapsing beyond a threshold. No single tabular architecture beats gradient-boosted trees, but XGBoost + TabNet rank aggregation (Hybrid) reaches annualised return 51.26%, Sharpe 2.44, CAPM alpha 0.423 (p = 0.011, near-zero beta → stock-selection driven). Alternative data plays a secondary role once technical/fundamental features are in.

**Framework mapping:** Upgrades **§15.3 online-learning guard**, **§13.12.1 regime-gated volatility routing**, and **§13.10.3 shadow-before-swap**. Supplies a *regime-robust hyperparameter-selection protocol*: the BO objective is cross-regime OOS trading performance, directly attacking the #46 scope-boundary concern (HP tuned on one regime fails in others).

**Signal design (opt-in, default OFF):**
- `regime_robust_hp_search(model, regime_splits)` → BO objective = cross-regime OOS trading performance (not accuracy); select HP keeping signal above random baseline in **all** regimes; rank-aggregate XGBoost + TabNet as the Hybrid ensemble.
- **Admission:** requires pre-labeled regime splits (use §13.12.1 router or external); graceful fallback to single-regime BO when regimes unlabeled. Must clear walk-forward (#25) + ESS (#33); the 51% return is a research result on 300 large-caps (survivorship/look-ahead risk) — require §13.12.4 before trusting.
- **Caveat:** alternative data is secondary once tech/fundamental in (#18); the Hybrid's headline return needs walk-forward + ESS before any live use. Pairs #46/#43.

#### §13.14.8 Temporally Correlated Random Matrices: 谱校准护栏 (arXiv:2608.23944)

**Paper:** "Bulk Phase Transition and Edge Behavior in Temporally Correlated Random Matrices" (Hisakado, Kaneko; submitted 2026-08-25)

**Method:** Studies long-range-correlated Wigner-type matrices from row-independent stationary Gaussian sequences. For exponentially decaying (AR(1)) correlations the bulk spectral density deforms from the semicircle law via an explicit "hub" mechanism, with Tracy–Widom edge universality holding for every fixed ρ < 1. For power-law correlations d_t ∼ t^−γ, γ_c = 1/2 is the critical point for divergence of the bulk fourth-moment, while γ = 1 marks breakdown of the flatness condition governing the MDE edge analysis. The fourth-moment transition is proved exactly; the self-consistent edge varies smoothly across γ = 1.

**Framework mapping:** Upgrades **§13.11.2 exposure-similarity graph** and **§13.12.6 lower-spectrum synchronization factor**. Supplies a *temporal-correlation correction* to the random-matrix spectral assumptions underlying exposure-graph eigen-analysis and lower-spectrum factors: strong temporal correlation (γ < 1/2) pushes the bulk/edge away from the iid Marchenko–Pastur reference, so eigenvalue shrinkage and lower-spectrum calibration must be adjusted.

**Signal design (guard, opt-in, default OFF; spectral calibration):**
- `correlation_matrix_spectral_guard(corr, temporal_gamma)` → estimate the temporal-correlation exponent γ of the empirical correlation matrix; if γ < 1/2 (strong long-range correlation) ⇒ bulk/edge deviate from iid reference ⇒ adjust eigenvalue-shrinkage / lower-spectrum factor (§13.12.6) calibration and flag non-iid contamination.
- **Admission:** applies to any spectral method on empirical correlation matrices (§13.11.2 / §13.12.6). Pure theory on Wigner-type matrices — translate to financial correlation matrices with care.
- **Caveat:** a *calibration guard* for spectral methods, not a signal. Directly enforces the #16 no-IID-assumption rule (and #11/#17 dependency-aware sampling) at the eigenstructure level. Pairs with §13.12.6.

#### §13.14.9 [GUARD] Same-Day Directional Benchmark: 同日方向预测的证据纪律 (arXiv:2608.26106)

**Paper:** "A Statistical-Finance Benchmark for Same-Day Directional Stock Prediction: Walk-Forward Evidence from SPY" (Alex Chen; submitted 2026-05-01, re-announced in q-fin.ST pastweek 2026-08-28)

**Method:** Benchmarks XGBoost / RF / LightGBM / LogReg under expanding-window walk-forward on SPY (1993–2024) predicting whether the same day's close beats the prior close from open + two lagged prices. Logistic Regression attains the highest close-direction accuracy 71.09% on the last 800 days; XGBoost 58.45% (95% CI [54.94%, 62.08]); XGBoost accuracy rises to 72.7% only when the predicted move exceeds 1%, but the usable sample collapses to 154 observations. Concludes: simple daily features contain *detectable* same-day directional information, but the result needs careful sample-size accounting and supports only *limited* economic claims.

**Framework mapping:** A strong **guard** on **§13.11.6 sentiment-classification ≠ return**, **§13.12.8 classification-boundary proximity**, and **#14 base-rate honesty**. Re-enforces *directional-signal skepticism*: a 71% accuracy number is meaningless without sample-size accounting and bootstrap CI, and the economically usable edge shrinks sharply once a meaningful threshold is imposed.

**Signal design (guard, opt-in, recommended ON for all directional classifiers):**
- `same_day_directional_guard()` → *calibrate expectations*: any directional signal's accuracy must be reported with (a) bootstrap CI, (b) sample-size accounting, (c) the usable-sample size at the trading threshold; reject strategies whose edge vanishes under proper sample-size accounting. Mirror #14 (base-rate-honest CI) at the *evaluation* stage.
- **Admission:** applies to **all** directional/classification signals (§13.11.6, §13.12.8, #14, #43). Uses walk-forward + bootstrap, no holdout leakage.
- **Caveat:** this is a **benchmark/guard**, not alpha. 71% accuracy is on a narrow task (SPY same-day close vs prior close) with an economically limited edge; do not read it as "daily directional prediction works." Pairs with §13.11.6 and #25/#33 — directly strengthens the "directional signal skepticism" discipline.

> **本周集成小结**：9 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。信号设计以「函数签名 + 准入条件 + Caveat」表述，延续 §13.6–§13.13 的文档化范式。其中 §13.14.1（MinervaScore）为回测审计的量化升级、§13.14.9（同日方向基准）为**负倾向护栏**（明确"同日方向预测虽可检但经济意义有限，须严格样本量核算"）、§13.14.8（时序相关随机矩阵）为谱方法**校准护栏**，三者均非新 alpha。


## 13.15 This-Week arXiv Integration (2026-08-31 ~ 2026-09-06)

Crawled the arXiv **q-fin** `pastweek` listing (announcements 2026-08-31 → 2026-09-04, **50 papers** across q-fin.{CP,PM,ST,TR,RM,MF,GN} + cross-lists from cs.LG/cs.AI/cs.CL/econ/stat) plus the September 2026 monthly listing; scanned all titles, read 8 abstracts, and selected 8 papers grouped into 8 subsections with a direct, non-speculative mapping. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.14.

This week's theme is **agentic workflow discipline + robust factor/correlation structure + honest evaluation (evidence discipline continues)**: one survey frames the agentic quant workflow that this skill's own skillevolver/loop evolution embodies; three papers harden the factor/covariance backbone (entropic replication, neural small-cap shrinkage, order-flow long-memory); two upgrade the risk machinery (VRP derisking, illiquidity-at-risk); and two are *guard-rails* on LLM/agentic strategy discovery (regime-conditioned disclosure betas with a calibration gate, and leakage-safe search-aware evaluation).

#### §13.15.1 Agentic Quantitative Trading: A Workflow Survey (arXiv:2608.31041)
- **论文**：Agentic Quantitative Trading: A Survey of Workflows, Systems, and Evaluation（q-fin.CP，2026-08-31）。
- **核心发现**：量化交易正从孤立预测模型走向"推理 + 工具 + 记忆 + 反馈"的 agentic workflow；综述覆盖五阶段——因子挖掘、信号发现、组合构建、订单执行、风险管理。关键发现：(1) 现有系统**高度集中于信号发现**，与组合构建/执行/风控的完整集成仍罕见；(2) benchmark 证据显示**强模型/强预测能力并不必然转化为实盘交易表现**（在可靠性控制下）；(3) 多智能体仍重度依赖聚合，工作流结构已更多样。
- **Framework mapping**：直接框定本技能的**自身 agentic 演化范式**（skillevolver + loop + §14/§15 治理）。技能已天然分五阶段：因子挖掘(scoring_engine) → 信号发现(uncertainty_quantification) → 组合构建(§5 sizing) → 执行(simulated_broker) → 风控(否决项/tail gate)。综述的"集成缺口"与"预测≠交易表现"恰恰印证本技能贯穿的证据纪律主线（#25 审计、#38 校准≠增长、#63 MinervaScore）。
- **信号设计**（meta，opt-in，默认 ON 作为工作流纪律）：
  - `workflow_stage_coverage_check(stages)`：校验 agentic loop 是否覆盖全部五阶段（而非仅信号发现），任一阶段缺失 → 标记为不完整工作流；
  - `reliability_matched_eval(capability)`：按被评估能力的层级选用匹配评估工具（信号用方向 IC、组合用 OOS Sharpe、执行用冲击成本、风控用 tail 覆盖），禁止跨层级错配。
  - 优雅回退：单阶段脚本无需 coverage 校验；仅当启用多阶段 agentic 流程时强制。
- **Caveat（证据纪律）**：本文是**综述/元层**，非新 alpha；其"预测≠实盘"结论正是 #38（校准≠增长）、#71（方向信号怀疑论）的文献支撑。本技能须把 skillevolver/loop 的演化产出经 #25/#33 审计后再采纳，避免"agent 能发现信号"被误读为"能赚钱"。

#### §13.15.2 Entropic Factor Model for Robust Portfolio Replication (arXiv:2609.03552)
- **论文**：An Entropic Factor Model for Robust Portfolio Replication（q-fin.PM / math.OC / q-fin.CP，2026-09-03）。
- **核心发现**：组合复制（用可交易篮子匹配目标基准的风险收益）本质是病态逆问题；经典 OLS 方差最小化在资产子集上常给出不稳定、高杠杆、对冲击脆弱的组合。提出两阶段熵方法：(1) 以**熵最小化原理**（Fermi-Dirac 型熵，定义在逆问题约束集上）在 data-driven 经验界内估计因子载荷；(2) 同法确定最优复制权重。五组数值实验（含 COVID 崩盘与严重特异性数据损坏）显示 EFM 在年化换手与费后收益上持续优于 OLS；关键地，在压力情景下熵框架充当**概率性"熔断"**——防御性地削减对受损资产的资本配置。
- **Framework mapping**：升级 **§5 仓位 / §13.10.1 特征驱动协方差（CD-DFM）**——提供一类**稳健因子复制权重估计器**：与 CD-DFM 同样不依赖长回报历史，且在压力下自带防御性（充当 CircuitBreaker）。把"复制权重估计"从 OLS 替换为熵最小化，直接强化 §13.9.4 CVaR 配置与 §5 配置层的稳健性。
- **信号设计**（opt-in，默认 OFF）：
  - `entropic_replication_weights(target, factors, asset_returns, bounds)` → 熵最小化（Fermi-Dirac）约束下的因子载荷 + 复制权重；验证其在压力期充当防御性熔断（受损资产权重自动收缩）。
  - 优雅回退：无熵求解器 → 退化为 §13.10.1 特征协方差 / OLS 复制；不报错。
  - 验证：在 COVID 类压力样本上须展现权重收缩（接 #21 CircuitBreaker 语义）。
- **Caveat**：权重估计器，**非收益预测器**；论文验证含股权跟踪/多资产/压力三类，但未接本技能实盘成本模型——须经 `audit_checklist()`(#25) + ESS 闸(#33) 后再用于实盘配置；与 #21 熔断语义一致，可作防御性兜底。

#### §13.15.3 End-to-End Neural Shrinkage of Indefinite Correlation Matrices for Small-Cap-Inclusive Portfolios (arXiv:2608.30446)
- **论文**：End-to-End Neural Shrinkage of Indefinite Pairwise Correlation Matrices for Small-Cap-Inclusive Portfolios（q-fin.PM / cs.LG / q-fin.ST，2026-08-31）。
- **核心发现**：小盘含权宇宙含新上市/间歇性交易标的，强制统一回看会丢弃大量信息；pairwise-complete 估计保留每对最长重叠，但不同样本算出的相关矩阵**可能非正定（indefinite）**，既无法用于 Markowitz，也超出标准随机矩阵收缩假设。本文把旋转不变神经协方差估计器适配到此场景：mask-aware 边缘矩 + 成对相关代理 → 处理其**带符号谱** → 用基于因子对齐有效样本长度（来自重叠矩阵与特征向量载荷）的双向 GRU，把包括负特征值在内的所有特征值映射到正逆谱，得到**正定**协方差，端到端最小化 5 日实现全局最小方差风险。2000–2025 年 26 个扩张窗口、最多 1500 支美股、含时点选择/佣金/融资/公司行动/市场冲击的收盘竞价模拟器中，神经估计器相对次优协方差估计**年化 5 日波动降约 20%、Sharpe 升约 40%**，且 99.9% Model Confidence Set 仅保留该神经估计器。
- **Framework mapping**：直接升级协方差主干——(a) pairwise-complete 估计保留小盘信息，正是 §13.10.1 **零样本标的接入**的协方差侧实现；(b) 神经收缩把 indefinite 矩阵转为 PD，修复了 §13.11.2 暴露图 / §13.12.6 下谱因子 / §13.14.8 谱校准护栏对 PD 协方差的隐含假设；(c) 有效样本长度条件化直接对接 **ESS 闸(#33)**。
- **信号设计**（opt-in，默认 OFF）：
  - `neural_shrinkage_covariance(pairwise_corr, overlap_matrix, factor_loadings)` → PD 协方差，路由进 §5 / §13.9.4 CVaR / §13.10.1；
  - 优雅回退：无神经估计器 → 退化为 Ledoit-Wolf 收缩（技能已有）；仅当小盘含权且 pairwise-complete 产生 indefinite 矩阵时启用收益最大。
  - 验证：在 1500 美股时点宇宙上须复现 PD + 低于 Ledoit-Wolf 的 5 日方差（接 #33 ESS，有效样本长度来自重叠矩阵）。
- **Caveat**：需重叠矩阵 + 因子载荷 + 已训神经估计器；99.9% MCS 与 26 年 OOS 很强，但用收盘竞价模拟器——须在 A 股 L2 上重验；与 #33（有效样本长度）、#70（谱校准护栏）直接衔接。默认关闭，避免把重模型当默认。

#### §13.15.4 Switching Frictions, Heterogeneous Trading Horizons, and Long-Memory Order Flow (arXiv:2609.02525)
- **论文**：Switching Frictions, Heterogeneous Trading Horizons, and Long-Memory Order Flow（q-fin.PM，2026-09-02）。
- **核心发现**：构建机制说明"组合选择所用表征的昂贵切换"如何贡献于持续的有符号订单流。异质切换阈值与机会波动生成异质驻留时间，renewal 聚合把其执行加权尾部映射到聚合流协方差的衰减；在共同执行权重下，**同一尾部同时决定**：表征持续时长指数、订单流记忆指数、以及有限市场标度必须终止的视界。首通 renewal 分析建立这些联合约束；结构仿真从实现路径复原它们，量化错配权重的扭曲，并展示有限横截面如何缩短可用推断视界。
- **Framework mapping**：升级 **§13.13.4 跨资产粗糙波动率标尺** 与 **§13.11.3 长记忆回撤预算**——给出订单流长记忆指数的**理论推导**（与 Hurst H 关联），以及有限市场标度视界（§13.11.3 的 T^(H−1/2) 标度须在此视界内有效）；同时衔接 §13.13.3 表征拥挤（表征持续时长 = 表征维持多久）。
- **信号设计**（opt-in，默认 OFF）：
  - `order_flow_memory_exponent(signed_flow, switch_thresholds)` → 估计长记忆/订单流指数（→ Hurst 校准 §13.13.4、回撤视界 §13.11.3）；
  - 优雅回退：无订单流数据 → 退化为 ATR / 已实现波动率 Hurst z 分数；H 是**regime 描述符非方向信号**（#58）。
- **Caveat**：重 renew 理论推导；"有限横截面缩短可用推断视界" → 直接对接 #33 ESS（小横截面 ⇒ 短推断视界）；理论结果须谨慎迁移至金融相关矩阵；与 #58（H 非方向）、#31（系统/事件异质）一致。

#### §13.15.5 Harvesting the Variance Risk Premium in Nuclear and Energy Equities (arXiv:2609.01183)
- **论文**：Harvesting the Variance Risk Premium in Nuclear and Energy Equities: A Short-Put Portfolio Derisking Strategy（q-fin.PM，2026-09-01）。
- **核心发现**：检验核/能源相关股权期权是否存在可收割的方差风险溢价（VRP）。用 CRSP + OptionMetrics（2000–2024），在精选核相关公司宇宙上构建系统化现金担保卖 Put 策略：比较 ATM Put 隐含波动率与 GARCH 实现波动率预测，评估无条件与 IV/RV 过滤的卖 Put 组合。结果：正期权溢价、高胜率、波动显著低于等权股票基准——但**业绩为费前、固定宇宙、仅 4 页初步稿**。
- **Framework mapping**：强化 **§13.13.2 共动结构重构速率（VRP 的未定价维度）** 与 **§13.8.5 尾部/CVaR 闸门**——提供 VRP 收割 + 去风险的机制；IV-vs-GARCH-RV 过滤衔接 §13.6 波动率预测（GARCH 类比）与 §13.14.5 期权隐含崩盘闸门。
- **信号设计**（opt-in，默认 OFF；作风险调制/去风险，**非主 alpha**）：
  - `vrp_short_put_gate(iv_atm, garch_rv_forecast, regime)` → 当 IV ≫ GARCH-RV（正 VRP）且非压力 regime → 经卖 Put 去风险收割；IV/RV 过滤同时喂给 §13.8.5 尾部闸门。
  - 优雅回退：无期权链 → 仅用 §13.6 波动率预测做 VRP 代理；
- **Caveat**：费前 + 固定宇宙 + 初步稿（4 页），**不得**当作主 alpha；与 #18（小权重软确认）、#67（期权隐含 regime 闸门，须按 regime 选信号）一致。默认关闭，待更完整实证。

#### §13.15.6 DisclosureBeta: Regime-Conditioned Betas from LLM-Read Risk Disclosures (arXiv:2609.02900)
- **论文**：DisclosureBeta: A Measurement-Channel Theory for Regime-Conditioned Betas from LLM-Read Risk Disclosures（q-fin.RM / cs.CL / q-fin.GN，理论预印本 2026-07-05，本周 pastweek 重现）。
- **核心发现**：解决"价格历史太短不可信时的 beta"问题（S-1 申报、新上市、刚过 regime 断裂的标的）。把 LLM 建模为对公司潜在风险特征的**噪声测量信道**，把信道噪声写入资产定价误差预算；在分段平稳 FF5 模型中，载荷是潜在风险特征与推断 regime 的函数。证明在显式假设下 regime-条件载荷函数的**识别与一致性**，并给出下界（披露噪声 + 检测器误分类项对任意仅观察收益/因子/LLM 特征/regime 估计的估计器均不可避免）。披露激励推论使估计精度随公司级披露激励测度（DIM）单调；文本与滚动窗口估计的自适应凸组合**永不差于任一分量**，并在价格历史短/陈旧/跨 regime 断裂时把权重移向文本。实证在冻结预注册面板上（结果待伴生论文）。
- **Framework mapping**：直接升级 **§13.10.1 CD-DFM 零样本接入**（价格历史薄标的 = 正是零样本情形）与 **§13.12.3 解耦 alpha/beta**（regime-条件 beta）；属另类数据（LLM 披露），须服从 #43/#18/#60 校准闸门。
- **信号设计**（opt-in，默认 OFF；仅作软确认/零样本 beta）：
  - `disclosure_beta(llm_features, rolling_beta, price_history_len, regime)` → 自适应凸组合；当历史薄/陈旧/跨 regime 断裂时权重移向文本；
  - 准入：必须过**校准可行性检查点(#60)** + 前瞻收益秩 IC 校正(#43) 方可使用；价格历史薄标的作**零样本 beta 软确认**，**绝不**作 sizer。
  - 优雅回退：无 LLM 披露 → 退化为 §13.10.1 特征协方差 beta / 可比公司 peer beta。
- **Caveat**：**理论预印本**，实证待发表（已预注册）；下界证明披露+检测器噪声不可避免 ⇒ 权重须小(#18)；与 #43（情绪 IC 校正）、#60（校准可行性，比 IC 更严）一致。默认关闭，待实证验证；不得因"LLM 版更强"放大权重。

#### §13.15.7 Leakage-Safe, Search-Aware Evaluation of LLM Trading Strategy Discovery (arXiv:2608.27734)
- **论文**：What survives honest evaluation? Leakage-safe, search-aware assessment of LLM-driven trading strategy discovery（q-fin.ST，2026-08-27）。
- **核心发现**：LLM 发现交易策略的文献普遍缺陷——生成大量候选、只报最优、既不校正前视偏差也不校正搜索强度。本文把两类校正**结构化**（非流程化）：(1) agent 只能通过**注册表校验工具**行动，其特征空间**按构造排除前视**；证明此护栏**不冗余于**统计校正——一个故意泄漏、Sharpe 35 的 oracle 能完全通过 DSR + PBO 检验；(2) 系统记录搜索执行的**每一次评估**，用试验次数对报告业绩做** deflation**，追踪最优 in-sample Sharpe 随试验上升、而由 agent 自身搜索驱动的 deflation 阈值上升更快。在 453 股时点宇宙 + 39 ETF 多资产宇宙（含真实交易成本/冲击/借券）上，诚实评估**认证被动基准**（OOS 置信区间排除零）、**拒绝每一个 LLM 发现策略**（两前沿模型、搜索预算至 100 候选、5 次重复），并用人交易员生产规则系统做同工具评估。框架形式化了"预注册假设比暴力搜索获得更低证据门槛"及"可信认证中等边缘所需样本量"。
- **Framework mapping**：强化 **#25 `audit_checklist()`** 与 **#50 deflation**——新增**结构性**（非流程）前视护栏（注册表校验工具，特征空间按构造无前视）与**搜索试验次数 deflation**。直接支撑证据纪律主线，与 §13.12.4 规范满足回测、§13.14.1 MinervaScore 并列。
- **信号设计**（护栏，opt-in，推荐 ON 于所有 LLM/agentic 策略发现）：
  - `leakage_safe_eval(registry_tools, trial_log)` → (a) 强制注册表校验工具、特征空间按构造无前视（结构护栏，#25）；(b) `search_deflation(reported_sharpe, n_trials)` → 按试验次数 deflation，与 agent 自身搜索驱动的阈值比较，低于则**拒绝**；
  - 落位为**晋升前治理检查点**（接 #25/#50/#63），**非新 alpha**；与 #71（方向信号怀疑论）一致。
- **Caveat**：**负结果护栏**——论文结论拒绝所有 LLM 发现策略，是"诚实评估"的警示基准，强化 #38（校准≠增长）、#71（方向信号怀疑论）；与 §13.13.6 校准可行性同属"获取/信任前须验证"的精神。仅作审计层，不得读作"本技能策略会赚钱"。

#### §13.15.8 Illiquidity-at-Risk: A Jump-Aware Liquidity Tail Metric (arXiv:2609.00943)
- **论文**：Illiquidity at Risk（q-fin.RM / econ.EM，2026-09-01）。
- **核心发现**：提出尾部流动性风险新指标 **IlliQaR**，量化极端流动性枯竭的幅度。基于**实现 Amihud**（高频数据推导的精确非流动性测度 = 实现波动率 / 成交量），评估多种线性/非线性计量模型的预测力，重点在**不连续跳跃成分**的影响。计入跳跃对系统性压力期的准确概率覆盖与更好 IlliQaR 预测至关重要（标准连续模型系统性低估流动性蒸发严重性）。实证（S&P 500 + 25 支美股横截面）显示计入跳跃显著改善预测；个股 IlliQaR 违例常在 S&P 500 流动性压力期聚集——表明 IlliQaR 非局部问题而是**系统性**问题，主指数作个股流动性极端枯竭的**领先指标**。
- **Framework mapping**：为 **§13.8.5 尾部/CVaR 闸门** 与 **§13.10.6 市场冲击** 新增**流动性尾部风险读数**——与 CVaR 互补；S&P 500 IlliQaR 作系统性**领先指标**（流动性维度），衔接 §13.13.3 表征拥挤与 §13.12.5 行业间失衡的系统性监控。
- **信号设计**（opt-in，默认 OFF；监控/风险调制态）：
  - `illiquidity_at_risk(amihud_realized, jump_component, spx_illiq)` → 估计 IlliQaR（非流动性尾部分位）；S&P 500 IlliQaR 作系统性领先指标，当个股违例聚集 → 收紧 `risk_scale` / 冲击缓冲 / 否决项；
  - 优雅回退：无高频数据 → 退化为成交量/ADV 流动性代理（§13.10.6 被动冲击 κ 标定）；
- **Caveat**：需高频（实现 Amihud）数据，A 股 L2 可得；跳跃成分对覆盖必要，须用跳跃感知模型；属**同步/系统性读数非方向信号**，与 #31（系统非外生领先）、#35（冲击建模）一致。

> **本周集成小结**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。信号设计以「函数签名 + 准入条件 + Caveat」表述，延续 §13.6–§13.14 的文档化范式。其中 §13.15.1 为 agentic 工作流元层（综述，框定本技能自身 skillevolver/loop 演化）、§13.15.7 为**诚实评估护栏**（结构化无前视 + 搜索 deflation，拒绝 LLM 发现策略）、§13.15.6 为另类数据 beta（须过校准闸门，理论预印本）——三者均非新 alpha；§13.15.2/3/4 升级因子/协方差主干，§13.15.5/8 升级风险机器（VRP 去风险 / 流动性尾部）。新增约束 #72–#79。

## 13.16 This-Week arXiv Integration (2026-09-07 ~ 2026-09-13)

Crawled the arXiv **q-fin** `pastweek` listing (announcements 2026-09-07 → 2026-09-11, ~50 papers across q-fin.{TR,ST,CP,PM,RM,MF,PR,GN} + cross-lists from math.ST / stat.ME / econ.EM / cs.LG) plus the September 2026 monthly listing; scanned all titles, read 8 abstracts verbatim, and selected 8 papers (submitted 2026-09-06 → 2026-09-10, no overlap with the §13.15 window) grouped into 8 subsections with a direct, non-speculative mapping. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.15.

This week's theme is **inference rigor + tail/regime risk-machinery refinement**: one paper supplies a *priced new factor dimension* (common tail-loss severity) and one generalizes the risk-parity risk measure (volatility → EVaR); four harden the regime/tail/execution risk machinery (order-flow changepoint detection, asymmetric long-memory variance, joint-extremes network, regime-robust market making); and two are *guards* on correlation and proportion inference (signal-correlation ≠ PnL-correlation non-identifiability, elliptically-optimal proportion-difference CI upgrading the #80 Wilson base-rate test). The week's discipline is explicit: most of these are **guards or equivalence-class replacements, not gains**.

#### §13.16.1 Regimes in the Order Flow (arXiv:2609.07989)
- **论文**：Regimes in the Order Flow（q-fin.TR；交叉 q-fin.CP/q-fin.MF/q-fin.ST，2026-09-07）。
- **核心发现**：市场在相对稳定与不稳定之间交替，结构断点标记这些 regime 的转换；**实时识别此类断点是任何高频交易或风控系统的核心要求**。报告研究**贝叶斯在线变点检测（BOCPD）**及文献中的两个扩展，并将其应用于 NASDAQ 上市股票的**有符号订单流**（59 页 / 48 图，ENSTA 于 Scuola Normale Superiore 的暑期研究项目）。
- **Framework mapping**：升级 **§13.15.4 订单流长记忆指数** 与 **§13.13.4 跨资产粗糙波动率标尺**——为 §13.12.1 regime 路由波动率集成提供**实时变点检测输入**；衔接 §13.13.3 表征拥挤（表征维持时长）与 §13.11.3 长记忆回撤预算（推断视界）。
- **信号设计**（opt-in，默认 OFF）：
  - `order_flow_changepoint(bocpd_hazard, signed_flow)` → 实时 regime 边界后验概率 → 路由进 §13.12.1 regime gate / 波动率 soft-routing 权重；
  - 准入：变点概率**只作状态读数**，须与 §13.12.1 路由权重一致，**禁止**单独驱动仓位（#58：H/regime 为描述符非方向信号）；
  - 优雅回退：无 BOCPD → 退化为滚动 z 分数变点（已实现波动率 regime）。
- **Caveat**：**报告型**（暑期项目，非同行评审）、单市场（NASDAQ）；BOCPD 对 hazard 先验敏感 → 须做先验敏感性检查；属**同步状态读数非方向信号**（#58、#31 系统非外生领先）。

#### §13.16.2 Asymmetric Long-Memory GARCH: Sign-Dependent Kernel Injection (arXiv:2609.06422)
- **论文**：Asymmetric Long-Memory GARCH: Sign-Dependent Kernel Injection in a Two-Dimensional Markov Chain（q-fin.ST，2026-09-06）。
- **核心发现**：提出 **ALM-GARCH**——正、负新息以**不同的注入幅度与核偏移**进入条件方差，这些偏离相对嵌套对称基准定义了可检验的 **level 通道**与 **memory 通道**。内点配置下，Foster-Lyapunov 条件保证**正 Harris 遍历**。在五个股指与 Bitcoin 上，**联合对称性被普遍拒绝**（主要由 level 通道驱动）；memory 通道在日经 225、KOSPI、Bitcoin 上得到支持，但**当正分支近乎不活跃时弱识别**。**样本外表现与标准基准大致可比**。
- **Framework mapping**：升级 **§13.6 波动率预测（Log-HAR）** 与 **§13.13.4 跨资产粗糙波动率标尺**——提供非对称长记忆条件方差设定（level = 杠杆效应，memory = 长记忆核）；与 §13.15.4 订单流长记忆指数（Hurst）互为波动率/流两侧的证据。
- **信号设计**（opt-in，默认 OFF）：
  - `alm_garch_variance(returns, kernel_offsets)` → 非对称长记忆条件方差预测 → 路由进 §13.6 波动率维度 / §13.8.5 尾部闸门 / §13.13.4 Hurst 标尺；
  - 准入：启用前**必须做通道可识别性检验**（正分支不活跃时 memory 通道弱识别）；
  - 优雅回退：无拟合 → 退化为 GJR-GARCH（技能已有非对称）或 Log-HAR。
- **Caveat**：**样本外与标准基准"大致可比"⇒ 等价替代而非增益**，不得因复杂度默认开启（#38 校准≠增长）；弱识别条件须显式检查。

#### §13.16.3 Expected Shortfall Factor Models: Common Tail Losses and Expected Returns (arXiv:2609.10587)
- **论文**：Expected Shortfall Factor Models: Common Tail Losses and Expected Returns（econ.EM；交叉 econ.GN/stat.ME，2026-09-06）。
- **核心发现**：提出**期望损失因子模型（ESFM）**，估计并定价大面板资产收益**下尾损失严重度**的共同变动。**均值因子模型**刻画平均收益的共同变动，**分位数因子模型**刻画尾部阈值的共同变动，而 ESFM 刻画**阈值以下平均损失严重度**的共同变动；模型结合观测风险暴露与潜在共同因子，用**正交化两步估计**（一阶段分位数估计误差对 ES 系数无一阶影响），建立非渐近误差界、有限样本高斯近似与潜在因子数的一致选择。应用于大股票面板：ESFM 因子对市场压力反应剧烈，含均值/分位数因子未捕捉的信息。按 ESFM 暴露排序的组合**平均收益递增**，高低组合**年化 8.0%–11.7%**、Fama-French 五因子 alpha **10.3%–15.0%**；分别与联合控制均值/分位数因子暴露后仍显著；tail-by-tail spanning 检验显示 ESFM 因子在控制标准交易因子与对应均值/分位数因子后**仍有显著 alpha**；加入 ESFM 提高最大可达 Sharpe ratio。**共同损失严重度是下行风险的一个独立且被定价的维度**。
- **Framework mapping**：**扩展 §2 因子库 / §13 因子集**——新增一个**独立因子维度（共同损失严重度）**；升级 **§13.8.5 尾部/CVaR 闸门** 与 **§13.15.8 IlliQaR 流动性尾部**；与 §13.14.4 广义二次风险 Markowitz（SPD 风险矩阵）在"尾部作可定价维度"上呼应；须经 §14 因子治理链后方可准入。
- **信号设计**（**本周唯一带正 alpha 证据的候选**，仍 opt-in，默认 OFF）：
  - `esfm_exposure(returns, quantile_factors)` → 共同损失严重度暴露（正交化两步估计 + 潜在因子数一致选择）；
  - 准入：**必须**过 §14 三级评估链（L1 回测 / L2 经济逻辑 / L3 多重检验）+ 走航验证 + 衰减检验 + #25 审计 + #50 deflation；须与既有 CVaR/下行 beta 因子做**正交化归因**（#43）；
  - 优雅回退：无 ESFM → 退化为 §13.8.5 CVaR 分位闸门 / 分位数因子暴露。
- **Caveat**：**强证据但须治理**——8.0%–11.7% 年化与 10.3%–15.0% FF5 alpha 是**排序组合（long-short）证据，非单资产可交易信号**，且为美股大面板；A股迁移须重做 §14 三级评估；警惕共同损失严重度与既有尾部因子的**共线**（#43），避免把重复暴露记为新增 alpha。

#### §13.16.4 Signal Correlation, IC, and PnL Dependence (arXiv:2609.09588)
- **论文**：Signal Correlation, IC, and PnL Dependence（math.ST；交叉 q-fin.PM，2026-09-09，24 页）。
- **核心发现**：信号相关性（**跨资产**、每个日期截面）与 PnL 相关性（**跨日期**、标量收益）是**不同索引集上的相关**，而实务常把前者当作后者的代理。给出**精确分解**：每个日期，归一化信号在已实现去均值收益方向上的投影即其**已实现横截面 Pearson IC**（故固定信号 PnL = 收益离散度 × IC，Qian & Hua 2004）；两信号在正交补上的归一化相似度 = **控制已实现收益后的偏相关**；残余旋转自由度是一个正交规范，其不变量是 **transverse Gram 矩阵**。于是**信号相关性 = 未中心化 IC 交叉矩 + transverse 相似度**，而 Pearson PnL 相关性**只**中心化并离散度加权 IC 序列。**主要结果是非可识别性定理**：若不对 transverse 几何施加约束，两个相关性**互不界定、也不互相排序**——把 Sørensen/Qian/Schoen/Hua (2004) 的模拟发现**强化为精确陈述**。归一化集合下 transverse Gram 经归一化分母回入；欧氏与一般协方差风险度量下的事后最优组合即经典多重相关界，且**两规则对每个纵向暴露一致，当且仅当风险度量在信号张量上各向同性**。另附各向同性下偏相关的经典精确零分布、弱 IC 尺度合成机制示例与时序依赖下的推断指引。
- **Framework mapping**：**直接强化 §13.7 方向显著性 / #14 基率诚实**，并升级 **§13.11.2 MINGLE 因子暴露相似度建图**——为"多信号合成 / 因子去冗余"提供**信号相关性 ≠ PnL 相关性的精确数学**；衔接 #43（情绪 IC 校正）与 §13.14.8（时序相关随机矩阵谱护栏：各向同性假设的检验）。
- **信号设计**（护栏 + 结构，opt-in，多信号组合推荐 ON）：
  - `signal_corr_pnl_decomposition(signals, returns)` → 分解出 (a) 未中心化 IC 交叉矩、(b) transverse Gram（控制收益后的正交补相似度）；**禁止**用横截面信号相关性直接代理 PnL 相关性；
  - `isotropy_check(signals, risk_metric)` → 检验风险度量在信号张量上的各向同性；**非各向同性时"最优组合 = 多重相关界"不成立**；
  - 准入：多信号合成 / 因子去冗余前必须报告 IC 交叉矩与 transverse 相似度两项。
- **Caveat**：**理论/方法论**（math.ST），非新 alpha；核心价值是**"信号相关性不能代理 PnL 相关性"的负结果护栏**，直接支持 §13.11.2 去冗余与 #43 正交归因；与 #71（方向信号怀疑论）、§13.14.8（谱护栏）同属**相关性推断纪律**。

#### §13.16.5 The Elliptically Optimal Confidence Interval: A Bivariate Extension of Wilson's Score Method (arXiv:2609.10865)
- **论文**：The Elliptically Optimal Confidence Interval: A Bivariate Extension of Wilson's Score Method（math.ST；交叉 q-fin.ST/stat.CO/stat.ME，2026-09-09）。
- **核心发现**：两独立二项比例之差的置信区间涉及估计量**未识别**的 nuisance 方向。单样本 Wilson 分数区间反演标量分数检验，但**没有直接隔离差值的二元类比**：反演联合正态近似在单位正方形上给出椭圆区域，而估计量 p₁−p₂ 是一维的。定义**椭圆最优（EO）置信区间**为该区域上 p₁−p₂ 的取值范围，并**闭式求解**（六个互斥且完备情形）。解有紧凑刻画：**EO 区间 = 对 nuisance 方差取最大（而非估计）所得的分数区间**；因而是投影椭圆区域所得**最短**区间并继承覆盖保证。导出精确覆盖超额 2[Φ(zR) − Φ(z)]（R = 最不利与真实标准差之比）：超额在一条显式直线上消失、以 α 为界、对样本量成比例缩放不变。精确枚举显示 **Wald 区间**（其方差估计量在均衡分配下向下偏 1−1/n）**几乎处处低于名义覆盖**；而 **EO 区间在正态近似下从不高估覆盖不足**，且总给出容许的非退化界；代价是两比例都极端时的**过度覆盖**（可精确量化）。
- **Framework mapping**：**直接升级 #80 的 Wilson CI 基率诚实** 与 **§16 signal-attribution 契约**的命中率区间方法——为 §13.11.6 / #14 的"方向命中率 vs 基率"提供**二元比例差**的正确区间（当基率本身含抽样误差时）。
- **信号设计**（护栏，opt-in，所有 A/B 命中率比较推荐 ON）：
  - `eo_proportion_diff_ci(k1, n1, k2, n2)` → 椭圆最优区间（对 nuisance 方差取最大），用于"信号命中率 vs 基率"的**差值**区间，**替代**直接相减两个 Wilson 区间；
  - 准入：§16 契约 / #80 的命中率显著性判定须改用 EO 区间；
  - 优雅回退：无 EO 求解 → 退化为两独立 Wilson 区间 + Bonferroni（保守）。
- **Caveat**：**统计方法护栏**（math.ST），非 alpha；解决的是"命中率 vs 基率**差异**"的覆盖正确性，**不改变** §16 的样本 ≥30 门槛（#33 ESS）；极端比例下的过度覆盖代价须承认。

#### §13.16.6 Market-Informed Networks for Modeling and Forecast Evaluation of Financial Extremes (arXiv:2609.11575)
- **论文**：Market-Informed Networks for Modeling and Forecast Evaluation of Financial Extremes（stat.ME；交叉 econ.EM/q-fin.RM/stat.AP，2026-09-10）。
- **核心发现**：高维金融时序极值的**联合分布**建模困难，因为极值稀疏、且**局部极端**的观测未必相对其完整边际分布极端。引入**时变网络 Hüsler-Reiss 模型**，其中**市场信息邻接矩阵**决定观测对估计的贡献强度；提出二值与加权两种设定，包括**联合极值邻接矩阵（JEAM）**——结合个体极端性与历史联合极端运动模式。预测评估（S&P 100 三个板块的一分钟股票收益）显示 JEAM 在**两个尾部方向**都取得最佳样本外 log score：**低尾提升 12.5–13.6%、高尾提升 11.4–14.9%**。结论是：在估计中纳入市场信息网络结构可改善金融极值的预测评估。
- **Framework mapping**：升级 **§13.12.5 部门间失衡监控（有符号相关网络）** 与 **§13.14.6 系统性风险多重图神经网络**——把"市场信息邻接矩阵"作为极值联合分布估计的权重；为 **§13.8.5 尾部闸门** 与 **§13.15.8 IlliQaR** 提供联合极值的预测评估升级；衔接 §13.11.2 暴露图。
- **信号设计**（opt-in，默认 OFF；风险调制/监控态）：
  - `jeam_extreme_network(returns, sector_adj)` → 联合极值邻接矩阵（个体极端性 + 历史联合极端模式）→ 时变 Hüsler-Reiss 联合极值分布 → 尾部联合概率读数 → 收紧 `risk_scale` / 敞口上限；
  - 准入：须报告样本外 log score 且相对基线的提升须**跨两个尾部方向稳定**；
  - 优雅回退：无网络 → 退化为逐资产一元 EVT 或 §13.8.5 CVaR 分位闸门。
- **Caveat**：评估指标是 **log score（概率校准）而非收益**；数据为一分钟 S&P 100，A股须重验；提升幅度（11–15%）须经 #25 审计与 #50 deflation，**禁止**把"预测评估改善"读作"可交易增益"；属**同步风险读数非方向信号**（#58、#31）。

#### §13.16.7 Deep Learning of Robust Market Making under Regime-Switching Order Flow (arXiv:2609.11614)
- **论文**：Deep Learning of Robust Market Making under Regime-Switching Order Flow（q-fin.TR，2026-09-10）。
- **核心发现**：经典做市（Avellaneda-Stoikov 及 GLFT 扩展）提供闭式报价规则，但其假设在真实微观结构时间尺度上失效——其中之一是**订单流平稳**，而实证证据指向 regime 的存在（可能与 metaorder 的算法执行相关）；此时现有方法给出**负 PnL**。本文发展深度 RL 做市商（**RLMM**）——Rainbow 风格分布式 DQN（C51），在零智能限价簿中校准与测试。发现：**平稳设定**下 RLMM 在整个观察到的风险-收益前沿上**优于 GLFT**；RLMM 对流不对称更稳健，**但与任何平稳训练的策略一样，在持续性方向失衡下仍因库存饱和而承受大回撤**。给 RLMM 状态加入两个辅助信号——**方向流偏差上的贝叶斯在线变点滤波器** + **队列调整的报价-敞口失衡**——**恢复盈利**。最后的 **scenario-bandit** 步骤（对低收益 regime 情景重新加权）在随机持续与相关方向压力下进一步提升表现。
- **Framework mapping**：升级 **§13.10.6 被动市场冲击与未成交风险** 与 **§13.15.4 订单流长记忆**——提供 (a) regime 下做市报价的稳健性证据、(b) **"平稳训练策略在 regime 切换下崩溃"的护栏**（呼应 §13.10.3 Shadow-Before-Swap 的"不静默换模"）；与 §13.16.1（订单流 regime）同源互补，其辅助信号可直接复用 BOCPD。
- **信号设计**（opt-in，默认 OFF；执行层）：
  - `regime_robust_maker_state(directional_bias, queue_imbalance)` → 两个辅助信号（BOCPD 方向流变点 + 队列调整暴露失衡）作为状态增广；
  - `scenario_bandit_reweight(regime_scenarios)` → 对低收益 regime 情景重新加权；
  - 准入：仅在执行/做市层启用；**禁止**把平稳假设下训练的策略直接部署到 regime 切换环境（论文给出负 PnL 证据）；
  - 优雅回退：无 RL → 保持 GLFT + 显式 regime 闸门（§13.12.1），而非默认 RL。
- **Caveat**：**零智能限价簿**（无真实做市竞争）；RLMM 在平稳设定优于 GLFT，但**库存饱和大回撤依旧存在**；属执行层研究，A股 T+1 与涨跌停约束下迁移性须重验；本论文最可迁移的结论是护栏——**"平稳假设是隐性地雷"**（#31、#38）。

#### §13.16.8 Entropic Value-at-Risk parity for tempered stable returns (arXiv:2609.11905)
- **论文**：Entropic Value-at-Risk parity for tempered stable returns（q-fin.PM；交叉 q-fin.RM，2026-09-10，20 页）。
- **核心发现**：为 **tempered stable 收益**发展 **EVaR parity**。用多元正态 tempered stable 模型 + 独立成分分析（tempered stable 成分）构造基于 EVaR 的**逆风险平价（IRP）**与**等风险贡献（ERC）**组合。导出资产级 EVaR 与 **EVaR-deviation 贡献**，并用后者把拟合的**位置项**与 EVaR 风险贡献分离。**高斯收益下，EVaR-deviation 的 IRP 与 ERC 退化为常规波动率 IRP/ERC 权重**。在三个投资域评估：**EVaR 类 ERC 组合相对等权取得正 Sharpe 差异**。
- **Framework mapping**：升级 **§5 仓位** / **§13.9.4 非对称波动 CVaR 配置** / **§13.13.5 CVaR 状态依赖非对称再配置**——把风险平价的风险度量从波动率推广到 **EVaR（凸、相干、含尾部）**，并给出**高斯退化一致性**；衔接 §13.8.5 尾部闸门 与 §13.15.2 熵因子模型（同一"熵"原则的另一路径）。
- **信号设计**（opt-in，默认 OFF）：
  - `evar_risk_parity(returns, ic_components)` → EVaR-deviation 贡献 + IRP/ERC 权重（含位置项分离）；
  - 准入：启用前必须验证**高斯退化一致性**（高斯下回到波动率 IRP/ERC）作为实现正确性检查；相对等权的 Sharpe 差异须过 #25/#50；
  - 优雅回退：无 tempered stable 拟合 → 退化为 §13.9.4 GJR/CVaR 配置或波动率平价（技能已有）。
- **Caveat**：**"正 Sharpe 差异"是相对等权的弱基准**，未与风险平价/最小方差等强基准比较；20 页短文、无 A股验证；EVaR 需凸优化器 + tempered stable 拟合（数值成本）；默认关闭。

> **本周集成小结**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。信号设计以「函数签名 + 准入条件 + Caveat」表述，延续 §13.6–§13.15 的文档化范式。本周主题为**推断严格性与尾部/regime 风险机器的精化（inference rigor + tail/regime risk-machinery refinement）**：§13.16.3 ESFM 是唯一带**正 alpha 证据**的候选（共同损失严重度为独立且被定价的维度，仍须过 §14 治理链），§13.16.1/2/6/7 升级 regime 与尾部/执行风险机器（订单流变点、非对称长记忆方差、联合极值网络、regime 稳健做市），§13.16.8 推广风险平价度量（EVaR + 高斯退化检查），§13.16.4/5 为**推断护栏**（信号相关性 ≠ PnL 相关性的非可识别性定理；椭圆最优二元比例差区间，升级 #80 Wilson 基率检验）。需强调：§13.16.2（样本外"大致可比"）、§13.16.4（相关性不可识别）、§13.16.5（极端比例过度覆盖）、§13.16.7（平稳训练策略 regime 下负 PnL）的核心价值是**护栏或等价替代而非增益**，§13.16.6 的 log score 改善是概率校准证据而非收益证据。新增约束 #81–#88。

# S_appendix：技能附录

> **重要提示**：本附录包含使用 multi-factor-scoring 技能时的关键约束和常见失误。使用 4 层评分框架（萌芽/量价/结构/确认）时，必须严格遵守以下规则。

## 13.17 This-Week arXiv Integration (2026-09-14 ~ 2026-09-20)

Crawled the arXiv **q-fin** `recent` listing (announcements 2026-09-15 → 2026-09-18, 50 papers across q-fin.{TR,ST,CP,PM,RM,MF,PR,GN} + cross-lists math.ST / stat.AP / cs.AI / cs.LG); scanned all titles, read 8 abstracts verbatim, and selected 8 papers (submitted 2026-09-14 → 2026-09-17; two re-announced this week but originally Jul 2026, flagged inline) with a direct, non-speculative mapping. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.16.

This week's theme is **signal-library engineering discipline + evidence-honesty guards + execution/volatility robustness**: the load-bearing addition is §13.17.4 (Separated Signal Libraries) — a mathematically precise answer to *how to grow a multi-factor library without saturating or canceling*, directly operationalizing the orthogonalization/combination step (§14 capability 6). The "beats-CSI300" elimination is codified as a 7th governance capability (§14.1) via `triple_gate_admission` in `factor_governance.py` (implements the §13.9.2 promise). Guard-rails: look-ahead/PIT (§13.17.1), heavy-tail inference (§13.17.3), "passing a gate ≠ skill" (§13.17.5).

#### §13.17.1 Look-Ahead Bias in Pretrained Forecasting Models (arXiv:2609.20554)
- **论文**：Does Training on Future Data Pay? Look-Ahead Bias in Forecasting with Pretrained Models（econ.GN，2026-09-17）。
- **核心发现**：评估 5 组金融时序基础模型（各含独立训练的年度 vintages，U.S./global/factor-augmented 训练环境），跨 14 个股票市场、4 个预测视界。关键构造：每个替代预测都配一个 **origin-aligned point-in-time (PIT) 基准**（相同数值历史与推断协议）。结果：在美国训练环境下，post-origin vintages 系统性**降低**准确率——20 个"模型-视界"组合中 18 个的滚动比较 MSE 更高；在 1 月期预测 + 受限配置下，暴露减 PIT 的年化确定性等价收益差中位数为 **−1.77pp（美国）/ −2.14pp（国际）**。结论：时间暴露构成**信息集违反（information-set violation）**，而非预测力或投资者价值的充分证据。
- **Framework mapping**：**直接强化 §14 因子治理 + §13.10.2 回测取证**。为 §13.16 的"断言性护栏"补上**最关键的 PIT 基准纪律**：任何使用预训练/基础模型的因子，其 vintages 必须严格以 forecast 的 origin 对齐，禁止用 post-origin 信息。升级 §8 Step 4 回测卫生 与 §13.9.2 triple_gate 的"暴露匹配"要求（暴露须 PIT 对齐）。
- **信号设计**（护栏，opt-in，所有基础模型因子必须 ON）：
  - `pit_alignment_check(factor_vintage, forecast_origin)` → 校验因子值是否仅用 origin 之前的信息；违例 → 标记 look-ahead，阻断准入；
  - 准入：基础模型因子必须 paired with origin-aligned PIT benchmark，且 exposed-minus-PIT 差值 CI 下界 > 0 才计入（复用 §13.17.3 的厚尾稳健推断）；
  - 优雅回退：无 PIT 基准 → 该因子**禁止**进入打分器（#89）。
- **Caveat**：实证为美股 14 市场 + 基础模型；结论对 A股迁移方向一致（信息集纪律普适）；其"post-origin 更新平均更差"是**负结果护栏**，价值在于封死 look-ahead 而非提供 alpha。

#### §13.17.2 Principal Component Error in High-Dimensional Factor Models (arXiv:2609.20550)
- **论文**：Principal component error in high-dimensional factor models（math.ST；交叉 q-fin.PM/q-fin.ST，2026-09-17；35 页）。
- **核心发现**：统计因子模型中，样本协方差的 PCA 主方向是真实**主方向（principal directions）**的估计，其误差可分解为**两项可解释成分**：(a) out-of-subspace error（估计到总体因子暴露张成子空间的距离，可由数据表达，是可估计的误差下界）；(b) in-subspace error（来自潜因子收益的固定样本量，**无法仅从数据估计**）。用美股三因子仿真展示误差随维度和样本量变化，且 **out-of-subspace error 主导**。
- **Framework mapping**：升级 **§13.8.3 去噪相关矩阵 / §13.10.1 特征驱动协方差 / §2 因子库**——为"PCA 估计的协方差/因子暴露"提供**误差下界量化**：在下游用 PCA 协方差做广度、分散度、CVaR 预算前，先报告 out-of-subspace error 作为可靠性下界；与 §13.14.8 随机矩阵谱护栏（各向同性/特征值下谱）同源。
- **信号设计**（opt-in，默认 OFF；协方差消费者）：
  - `pca_error_floor(cov_sample, n_assets, n_samples)` → 返回 out-of-subspace error 下界，作为 §13.8.3/§13.10.1 协方差的可靠性标；
  - 准入：当 out-of-subspace error 超过阈值（维度高/样本少）→ 协方差消费者降级为收缩估计或等权，禁止直接采信裸 PCA；
  - 优雅回退：无误差估计 → 退化为 Ledoit-Wolf 收缩（技能已有路径）。
- **Caveat**：理论/math.ST，非新 alpha；核心价值是**给 PCA 协方差加误差下界护栏**（高维小样本下 PCA 误差被低估是实盘常见坑）；与 #71 方向信号怀疑论同向。

#### §13.17.3 Heavy-Tailed Trade and Factor Flows: m-out-of-n Bootstrap (arXiv:2609.18750)
- **论文**：PPML and Heavy-Tailed Trade and Factor Flows: Why Standard Inference Fails and How to Fix It（econ.GN，2026-09-16）。
- **核心发现**：PPML 估计量只要求条件均值正确即一致，但**常规推断还需有限方差得分与高斯极限**——而双边流量是 **Pareto 厚尾**的，PPML 得分在数据生成过程下呈**稳定分布极限**，sandwich 置信区间**过窄**；保留 PPML 做点估计，但把 sandwich 推断替换为**对厚尾稳健的 m-out-of-n bootstrap**。在三组双边数据上修正量很大，且**推翻了常规显著的引力系数**。
- **Framework mapping**：**直接强化 §13.8.5 厚尾/CVaR 闸门 与 §14 L3 多重检验**——为因子流/收益流的推断提供**厚尾稳健 CI**（替代正态/sandwich 假设）；呼应 §13.16.5 的覆盖正确性纪律，但把对象从比例差扩展到厚尾流量；升级 #14 基率诚实的"显著性"判定在厚尾下的实现。
- **信号设计**（护栏+推断，opt-in，厚尾流推断推荐 ON）：
  - `heavy_tail_ci(flow_series, method="m_out_of_n")` → m-out-of-n bootstrap CI，替代 sandwich/正态 CI；
  - 准入：因子流/资金流类信号的显著性判定**必须**用厚尾稳健 CI；sandwich/正态 CI 在流量型数据上**禁止**作为准入依据（#90）；
  - 优雅回退：无 bootstrap → 退化为 §13.7 移动块 bootstrap（同为非 IID）。
- **Caveat**：实证为双边贸易流（引力方程），但厚尾+稳定极限的机制对**资金流/成交量流/因子暴露流**直接适用；"推翻常规显著"是**推断护栏**，警告因子流上的假阳性。

#### §13.17.4 Separated Signal Libraries: Packing, Saturation, Joint Spectral Limits (arXiv:2609.17609)
- **论文**：Separated Signal Libraries: Packing, Saturation, and Joint Spectral Limits（q-fin.PM；交叉 cs.IT，2026-09-14；28 页，含验证脚本与 ancillary 数据）。
- **核心发现**：研究横截面信号库——每期一个对 d 个资产下期收益的预测向量；去均值单位化后，信号是球面上的点，其 T 期历史是 T 个球面的积。对历史施加**成对相关性上限 = 积流形上的最小角分离**，成长库即**堆积问题（packing）**。核心结论：(a) **分离本身不保证任何事**——不固定极限分布，饱和库能覆盖球面却带偏计数；(b) 在 uniform product-volume 基准下，按**正平均 IC 筛选**得非零、与 target 对齐的均值，但二阶矩各向同性；而**正 IC 边际 β** 在每有限 T 给出**三级谱**：主导特征值 → β²，残差水平按 1/T 衰减；(c) Gilbert-Varshamov 编码显示分离允许两种结局：指数大的正 IC 库其 EWS 是 PC1，也有库其 EWS **正交于 PC1**；(d) log J = o(T) 足以从 T 个 iid 日期中对 J 个候选做一致估计。
- **Framework mapping**：**直接回答 §14 能力 6（正交化去冗余）与多信号组合的核心问题**——*如何在不饱和/不抵消的前提下成长因子库*。为 §13.11.2 MINGLE 暴露图 / §13.16.4 IC 分解 提供**库成长的理论准则**：用成对 IC 历史角分离作堆积约束，用**正 IC 边际 β** 作准入阈值（β>0 才入库），用 EWS 的谱结构（主导特征 β²、残差 1/T）判断库是否已饱和（残差谱塌缩→停止加因子）。
- **信号设计**（信号库成长准则，opt-in，多因子组合推荐 ON）：
  - `signal_library_admit(signal_hist, target, beta_min)` → 按正 IC 边际 β≥beta_min 准入，记录与已有库的角分离（≥ packing 下限）；
  - `library_saturation_spectrum(ews_hist)` → 估计 EWS 三级谱，残差水平 < 阈值 ⇒ 库饱和，停止加因子（避免 §13.16.4 的"信号相关性代理 PnL 相关性"陷阱）；
  - 优雅回退：无历史 → 退化为 §14 能力 6 成对相关性 >0.7 贪心剔除。
- **Caveat**：**理论/cs.IT，无市场数据**，但其结论对**任何横截面多信号组合普适**；这是本周**最接近"因子库工程化成长"的正面方法论**，直接可落到 §13/§14 的组合层；须搭配 §13.16.4 的 IC/PnL 非可识别性护栏，避免把"EWS=PC1"误读为已捕获 target。

#### §13.17.5 Gate Design: Passing Is Not Standalone Evidence of Skill (arXiv:2609.14859)
- **论文**：Gate Design and Stage-Dependent Incentives in Retail Proprietary-Trading Evaluations（q-fin.TR，2026-09-14；40 页，含代码）。
- **核心发现**：零售自营的两阶段产品（付费评估→ funded 账户）合约几何在不同阶段制造**不同激励**，使"通过评估"成为**糟糕的独立技能信号**：trailing drawdown 下评估奖励快速 lump 节奏，而 funded 账户惩罚它（联合闸门下差 9 倍）；评估在**零技能下可被攻破**——仅靠仓位规模 pass 概率≈0.40（实测队列率 0.168）；pass 概率随技能上升，但真实 edge + 激进度几乎同等推高它，故 pass 率**混淆技能与激进度**；在所有观测策略空间内，**无任何配置能在观测漂移下 break-even**——盈亏平衡位于净成本后 40.5%–41.5% 胜率（1:1.5），而 driftless 为 40.0%。每个账户级结果都对照零 edge 控制。
- **Framework mapping**：**直接强化 §13.8.2 基率诚实 与 §13.10 证据纪律**——把"通过回测门控"重新定性为**证据而非证明**：因子/策略过 §14 三级评估、过 §13.9.2 triple_gate，只说明"未证伪"，**不等于有 edge**；升级 #80 契约与 §16 信号归因"未过只能软确认"的哲学。
- **信号设计**（护栏，opt-in，所有门控解释必须 ON）：
  - `gate_interpretation(pass_prob_skill, pass_prob_sizing)` → 分离"技能贡献"与"仓位规模贡献"，报告两者对 pass 率的边际；
  - 准入：任何单因子/策略的"通过门控"**禁止**直接读作可交易 edge；必须配 §16 契约（样本≥30、独立维度归因、基率诚实）才升级为软确认（#91）；
  - 优雅回退：无分离 → 退化为 #80 软确认（小权重）。
- **Caveat**：**实证为零售自营评估**，但其"通过≠技能/盈亏平衡须过成本后胜率阈值"的结论对**所有量化门控（含本技能的 §14 三级链）是元级护栏**；呼应 §13.16.7（平稳训练策略 regime 下负 PnL）：过门控不保证实盘正 EV。

#### §13.17.6 Model-Free Passive Execution via Order-Level Shadowing (arXiv:2609.18019)
- **论文**：Model-Free Passive Execution via Order-Level Shadowing（q-fin.TR，2026-09-16；29 页，开源 kaspar-hft）。
- **核心发现**：自动执行算法分 schedule-based 与 liquidity-seeking 两类；前者（TWAP/VWAP/POV/IS）都**基于模型**（显式模型/预测/调度/控制）。本文提出 **Shadow-PPOV**——被动 POV，其挂单速率来自**观测到的订单流**而非成交量的模型预测：观测到第三方 add 时，在同一价格同一场所发自己的限价单，并记录观测单的交易所 ID 与自身单的关联；撤单由 ID 驱动（被跟随单撤销时跟随撤）。挂单决策因而**无模型**：价格与场所直接从观测单读取，计算为零，但**信息继承自 flow 而非模型**。在 CME ES 期货一整年确定性市场回放中评估滑点与延迟敏感性，并作为**被动挂单的 model-free 基准**提出（用以给预测型挂单模型打分）。
- **Framework mapping**：升级 **§13.2 动态交易成本 / §13.10.6 被动市场冲击与未成交风险**——把 Shadow-PPOV 作为**执行基准**：任何预测型挂单/执行算法须相对它打分（slippage 不劣于 shadow 才准入）；为 §13.8.1 成本感知配置提供**无模型执行下界**。
- **信号设计**（执行层基准，opt-in，默认 OFF）：
  - `shadow_ppov_benchmark(order_flow, venue)` → 无模型被动挂单基准滑点，作为预测型执行算法的对照；
  - 准入：预测型执行模型须相对 shadow-PPOV 不劣（slippage ≤ shadow + 容差）才准入；
  - 优雅回退：无订单流回放 → 退化为 §13.2 VWAP/POV 成本估计。
- **Caveat**：实证为 CME ES 期货 + 确定性回放；A股 T+1/涨跌停/集合竞价下迁移须重验；核心价值是**执行基准 + "信息继承而非模型"的范式**，对 §13.10.6 是补充而非 alpha。

#### §13.17.7 Beyond Rough Volatility: GLE Decoupling Memory and Scaling (arXiv:2609.20293) *[re-announced this week; originally 2026-07-31]*
- **论文**：Beyond Rough Volatility: Decoupling Memory and Scaling via a Generalized Langevin Equation（q-fin.MF，2026-07-31；44 页）。
- **核心发现**：从非平衡统计力学借入 **GLE** 作为随机波动率框架，解决 rough volatility 标准引擎 fBm 的结构缺陷——fBm 用**单一参数同时设定两个逻辑独立的性质**（波动率如何 scaling + 如何记忆）。GLE 用 **memory kernel K + 势 U + 噪声协方差 C** 分离二者：记忆成为可测对象，非对称势提供价格-方差相关够不到的 variance skew 杠杆。对公开数据集的物理测度检验**决然拒绝**两个受约束角（无记忆杠杆效应、时间反演对称），而中心 rough scaling 约束因识别受限未被驳倒。作者诚实报告这些限制。
- **Framework mapping**：升级 **§13.6 已实现波动率预测（Log-HAR+TTM）** 与 **§13.13.4 跨资产粗糙波动率标尺**——提供**记忆与 scaling 解耦**的波动率设定：用 memory kernel K 单独建模长记忆，用势 U 单独建模 skew，避免 fBm 把两者绑死；为 §13.8.5 尾部闸门 / §13.15.2 熵因子模型 提供更灵活的波动率动态。
- **信号设计**（opt-in，默认 OFF）：
  - `gle_volatility(memory_kernel, potential, noise_cov)` → 解耦记忆/scaling 的波动率路径 → 路由进 §13.6 波动率维度 / §13.13.4 Hurst 标尺；
  - 准入：启用前须验证"记忆与 scaling 解耦"在目标资产上可识别（避免重蹈 §13.16.2 ALM-GARCH 弱识别）；
  - 优雅回退：无 GLE 拟合 → 退化为 Log-HAR 或 §13.13.4 粗糙波动率。
- **Caveat**：物理测度检验**拒绝**无记忆杠杆与时间反演对称，rough scaling 约束仅"识别受限未被驳倒"；风险中性构造与 SPX-VIX 联合校准在伴生论文；属**波动率动态升级**，A股须重验，默认关闭。

#### §13.17.8 Financial Contagion Networks as Annealing-Ready Ising Systems (arXiv:2609.17415) *[re-announced this week; originally 2026-07-09]*
- **论文**：Financial Contagion Networks as Annealing-Ready Ising Systems（math.OC；交叉 q-fin.CP/MF/ST，2026-07-09）。
- **核心发现**：互联金融体系因交叉持有与非线性传染易级联失效。基于 Elliott-Golub-Jackson 网络模型，扩展均衡估值纳入阈值诱导失效，将**最大级联失效问题**表述为 QUBO，并把**最优救助分配**表述为受控 Ising 模型，转为单一联合 QUBO 同时决定均衡失效与预算约束下最优干预。引入 **bailout susceptibility（救助敏感性）** 作为基于响应的系统性重要度度量，并发展敏感性驱动的贪心干预策略。数值仿真展示均衡估值、最坏级联识别、最优救助分配与敏感性分析；Ising 表示兼容经典退火、量子启发优化与量子退火。
- **Framework mapping**：升级 **§13.10.4 系统性风险 / §13.14.6 系统性风险多重图神经网络 / §13.8.4 危机领先指标**——把"传染网络 + 救助敏感性"作为**系统性风险/危机 regime 的尾部计量**：bailout susceptibility 可作 §13.8.5 尾部闸门的额外输入（系统性重要度高的节点暴露 → 收紧 risk_scale）；呼应 §13.16.6 联合极值网络（同为系统性风险网络视角）。
- **信号设计**（opt-in，默认 OFF；系统性风险读数）：
  - `contagion_susceptibility(network, bailout_budget)` → 节点级 bailout susceptibility → 系统性重要度排序 → 收紧高暴露资产的 risk_scale / 敞口上限；
  - 准入：须与 §13.8.4 危机领先指标、§13.12.1 regime 闸门一致；只作风险读数，**禁止**作方向信号（#58、#31）；
  - 优雅回退：无网络 → 退化为 §13.8.5 CVaR 分位闸门 / 板块集中度。
- **Caveat**：数值仿真为主、无实盘市场数据；QUBO/量子退火是**优化框架**非预测；属**同步系统性风险读数非方向信号**（#58、#31）；与 §13.16.6 同属"网络视角系统性风险"，二选一即可避免重复。

> **本周集成小结**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码（仅 §14 因子治理补 `triple_gate_admission` 实现 §13.9.2 承诺的"跑赢基准淘汰门控"）。主题为**信号库工程化纪律 + 证据诚实护栏 + 执行/波动率鲁棒性**：§13.17.4（Separated Signal Libraries）是本周**正面方法论核心**——用正 IC 边际 β 作因子库准入、用 EWS 三级谱判饱和，直接落地 §14 能力 6 的正交化/组合；§13.17.1/3/5 为**证据护栏**（PIT 基准封死 look-ahead、厚尾流量用 m-out-of-n bootstrap 替代 sandwich、过门控≠有 edge）；§13.17.2 给 PCA 协方差加误差下界；§13.17.6/7/8 升级执行基准与波动率/系统性风险机器。唯一可被读为"候选增益"的是 §13.17.4 的库成长准则（须过 §14 治理链 + §13.17.1 PIT 对齐后才准入）；其余多为护栏或等价替代。§14 新增第 7 项能力「跑赢基准淘汰门控」（`triple_gate_admission`，已自测：跑赢因子准入、跑输因子淘汰）。新增约束 #89–#91。

## 13.18 This-Week arXiv Integration (2026-09-21 ~ 2026-09-27)

Crawled the arXiv **q-fin** `pastweek` listing (announcements 2026-09-21 → 2026-09-25, 74 papers across q-fin.{TR,ST,CP,PM,RM,MF,PR,GN} + cross-lists from cs.LG/cs.AI/cs.CL/econ.EM/math.OC/math.PR/stat.ME/stat.ML); scanned all titles, read 8 abstracts verbatim, and selected 8 papers (submitted 2026-09-20 → 2026-09-24; one re-announced this week but originally Aug 2026, flagged inline) with a direct, non-speculative mapping. This week's task additionally carries **real weekly attribution data** (`factor_attribution_latest.json`, generated 2026-09-27 10:16, benchmark sh000300): only `size` passes the triple_gate; 11 factors retired; `capitalflow` excluded (data gap). The integration therefore **prioritizes the capitalflow gap** (§13.18.4) by designing a proxy pipeline from liquidity-aware signals. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.17.

This week's theme is **evidence-discipline upgrades (validation trilemma, LLM-factor referee) + signal-library engineering (shared-target dilution) + capitalflow-gap remediation (liquidity-aware proxy) + risk-machinery refinement (drawdown invariance, OT tail risk, cost-aware window, concentrated-market PM)**.

#### §13.18.1 The Impossible Trinity of Time-Series Validation (arXiv:2609.29530)
- **论文**：The Impossible Trinity of Time-Series Validation: A Conservation Law among Training Sufficiency, Test Coverage, and Temporal Causality（cs.LG；交叉 q-fin.ST/stat.ML，2026-09-02 提交，本周 pastweek 重现）。
- **核心发现**：时间序列验证同时要求三件事——训练充分(α=最小训练占比)、测试覆盖(β=测试覆盖占比)、因果(训练在测试之前)。证明三者不可兼得，给出守恒律 α+β≤1+Λ（Λ=测试点未来被用作训练的比例）与 α+min{β,δ/T}≤1（δ=测试点到其未来最近训练点的距离）。纯噪声下，shuffled 5-fold 报 IC +0.32，而 contiguous 5-fold（同等未来数据量）仅 +0.004——k-fold 的"未来数据"是假发现来源。结论：expanding walk-forward 是因果验证的 Pareto 前沿；k-fold CV 买的是未来数据（泄漏）；purged k-fold + embargo 用距离换因果，过程遗忘快时便宜但无法修复非平稳要求的因果。
- **Framework mapping**：直接强化 **#25 `audit_checklist()`** 与 **#33 ESS**——把"验证方案须报告 (α, β, Λ, δ)"列为审计强制字段；k-fold（非 purge）在时间序列上**禁止**作为因子/策略准入依据（其 IC 在纯噪声上可达 +0.32，纯属泄漏）。expanding walk-forward 是推荐默认，purged k-fold 仅在过程遗忘快时择优。
- **信号设计**（护栏，opt-in，所有时间序列验证推荐 ON）：
  - `validation_conservation_report(scheme)` → 输出 (α, β, Λ, δ) 四元组；Λ>0 或 δ 异常小 ⇒ 标记泄漏，阻断准入；
  - 准入：任何回测/门控必须用 expanding walk-forward 或 purge+embargo k-fold；shuffled/non-purged k-fold 结果**直接判 UNRELIABLE**（#25）。
- **Caveat**：守恒律是**元级护栏**（证明 k-fold 不可信），非新 alpha；与 #71（方向信号怀疑论）、#50（搜索 deflation）同向。本周真实归因（§14.4）即基于 walk-forward 式 triple_gate，契合此律。

#### §13.18.2 Propose-Don't-Judge: A Frozen Referee for LLM Factor Miners (arXiv:2609.27051)
- **论文**：Propose, Don't Judge: An Anytime-Valid Referee for LLM Agents That Mine Investment Factors（cs.AI；交叉 q-fin.PM/q-fin.ST，2026-09-22）。
- **核心发现**：LLM agent 已能跑完整个因子研究（提议→回测→选幸存→淘汰）。本文主张**受控自演化**：agent 可"提议"，但"评判"必须由**冻结的统计裁判**（agent 不可触碰）执行——裁判只用提交后揭示的市场结果、经 betting 打分，假发现保证对任意停止时刻、任意提议策略成立。三 proposer（脚本/bandit/LLM）× 冻结裁判 vs 三泄漏裁判：冻结裁判在 scripted proposer 下准入**少 5–11 倍**亚阈值因子，且无 proposer 能弥合该差距；LLM 提议优于脚本、匹敌 bandit，并补上 bandit 缺的能力（自写诊断探针）。代价是时间：一个真因子约等 **500 交易日**才被准入，认证组合 Sharpe 因而落后于未门控者。
- **Framework mapping**：直接强化 **#78（结构化无前视+搜索 deflation）** 与 **#15.3 在线学习护栏 / §15.2 自动重校准**——把"LLM agent 挖因子 + 自判"拆成"提议(agent) / 评判(冻结裁判)"分离架构；裁判的 anytime-valid 假发现保证正是 #78 要的"无前视 + 搜索 deflation"的统计量实现。衔接 #91（过门控≠有 edge）：裁判只判"未证伪"，准入仍需时。
- **信号设计**（护栏，opt-in，LLM 因子挖掘推荐 ON）：
  - `frozen_referee(admitted_factor, horizon)` → 裁判仅在提交后 ≥ 某滞后窗口（论文 ~500 交易日）用市场结果 betting 打分；agent 不得读取/改写裁判；
  - 准入：LLM 提议的因子须进 frozen referee 流水线（提交→等待→betting 打分），**禁止** agent 自行回测即准入（#78 精神）；
  - 优雅回退：无 LLM agent → 退化为 §13.9.2 triple_gate 人工评判链。
- **Caveat**：实证为合成世界 + CSI500 十年 walk-forward；"500 交易日等待"是**诚实代价**非缺陷——与 #38（校准≠增长）、#91 一致；LLM 提议虽好但**不能缩短验证等待**，禁止为快而跳过裁判。

#### §13.18.3 Target Alignment, Dilution and Forecast Selection (arXiv:2609.26303)
- **论文**：Target alignment, dilution and forecast selection when cross-sectional forecasts share a common target（econ.EM；交叉 cs.LG/q-fin.ST/stat.ME，2026-09-22）。
- **核心发现**：预测者对同批单元、同一标准化已实现结果打分。证明每个标准化预测**精确分解为**(a) 与共同目标对齐的分量 + (b) 与目标不相关的分量。三推论：① 预测误差相关性主要镜像预测相关性，故是**多样性的差度量**；② 等权组合仅在平均对齐 >> 组合离散度时才优于无信息预测；③ 新增预测者的增益可拆为 genuine improvement vs mere dilution，等权准入会**误奖 dilution**。提出谨慎选择规则：选掉大部分 dilution 损失，但**无组合能击败无信息预测**。
- **Framework mapping**：直接升级 **§13.16.4（信号相关性 ≠ PnL 相关性非可识别性）** 与 **§13.17.4（分离信号库堆积/饱和）**——给出"等权准入稀释"的精确机制：多信号组合须用 §13.17.4 的**正 IC 边际 β** 准入（β>0 才入库），而非等权；呼应 **#84**（禁止用信号相关性代理 PnL 相关性）。衔接 #43（正交归因）。
- **信号设计**（opt-in，多信号组合推荐 ON）：
  - `forecast_dilution_decompose(forecasts, target)` → 分解为对齐分量 + 正交分量；报告平均对齐 vs 离散度；
  - `cautious_forecast_select(forecasts, target)` → 谨慎选择（去掉 dilution），替代等权；入门须过 §13.17.4 正 IC 边际 β；
  - 优雅回退：无历史 → 退化为 §13.17.4 成对相关性 >0.7 贪心剔除。
- **Caveat**：理论/econ.EM，无市场数据但结论普适；**"等权多信号"在弱对齐下会劣于无信息预测**——直接警告本技能"堆因子等权"的反模式，须用边际 β 准入。

#### §13.18.4 Liquidity-Aware Signals → capitalflow 口径缺口补数 (arXiv:2609.25617)  ★优先
- **论文**：Hierarchical Multi-Task Learning with Liquidity-Aware Signals for Stock Forecasting（LiMT；cs.CE，交叉 q-fin.CP，2026-09-22）。CSI300/CSI500 基准，APO 机制把多任务预测转为可部署组合权重（含交易成本+流动性约束）； realistic CSI300 回测年化 3.99%→10.01%、Sharpe 1.22→1.86。
- **核心发现**：LiMT 用 Market Regime Encoder 抽同期跨股依赖 + 个股时序动态，得统一潜态；Liquidity-Driven Learning（MoE，跨任务门控）**联合预测价格运动/波动率/成交量**；Adaptive Portfolio Optimization 在交易成本+流动性约束下转组合权重。关键：**流动性感知信号（换手/turnover、成交量、Amihud 类非流动性）与价格/波动联合建模**可提升可部署收益。
- **Framework mapping**：**直接针对本周 excluded 的 `capitalflow` 口径缺口**（东财 fflow 服务端硬截断 120 交易日，无法覆盖 600 日归因窗口）。设计**替代口径管道**：用流动性感知信号构造**合成资金流代理**——(1) 换手率 turnover（高频可得、长历史）；(2) Amihud 非流动性（本技能已有 `amihud` 候选因子，§13.17 窗口）；(3) 日内 order-flow imbalance（从 intraday 棒重建，§13.15.4/§13.16.1 同侧）。三者在"资金参与度"维度互补，合成长历史的资金流代理，绕开 120 日硬截断。该代理作为**新候选因子**重新进 §14 治理链。
- **信号设计**（opt-in，默认 OFF；**capitalflow 替代口径**）：
  - `synthetic_fundflow_proxy(turnover, amihud, orderflow_imbalance)` → 标准化合成资金流代理（流动性感知，非负权重混合）；
  - 准入：代理须过 **#90 厚尾稳健推断**（flow 为 Pareto 厚尾，禁止 sandwich/正态 CI）+ §13.9.2 triple_gate（#27）；**禁止**直接填回 excluded 缺口冒充"已解决"——须以新候选身份重新走门控；
  - 优雅回退：无 intraday → 退化为 turnover + amihud 两因子代理；
  - 与既有 `amihud` 因子关系：amihud 已 retired（CI lo≤0），合成代理须证明**增量**（正交归因 #43）才独立准入，避免与 retired amihud 重复计数。
- **Caveat**：LiMT 为 CSI300/500 深度学习实证（强于神经/树基线），但其**流动性感知是方法启示非现成因子**；本技能只取其"流动性信号代理资金流"的口径思路，落地为 §2 资金流因子的补数管道。代理仍须过 #90/#27，且**不得粉饰**——若代理仍无法跑赢 CSI300（triple_gate 失败），capitalflow 维持 EXCLUDED。

#### §13.18.5 Robust Invariance and Optimality of Drawdown Control (arXiv:2609.23272)
- **论文**：On Control of Drawdown: Robust Invariance and Optimality（math.OC；交叉 q-fin.MF/q-fin.RM，2026-09-20）。
- **核心发现**：有限视界控制框架，在多资产随机系统强制预设最大回撤下限。第一结果：**鲁棒不变性定理**——刻画所有在与所有支持收益对抗下保住回撤下限的控制动作；每个鲁棒安全控制具**回撤调制形式** = 当前回撤 cushion × 可行归一化方向，给出鲁棒安全策略的**完整参数化**。stagewise-independent 收益下，最优鲁棒安全状态反馈策略化为一维 Bellman 递归；LTI 增益满足回撤下限，且**最优回撤调制在同一下限不降低期望收益**（视界≥2 阶段且 LTI 单阶段净收益为正时期望收益严格改善）。
- **Framework mapping**：升级 **§13.11.3 长记忆回撤预算（T^(H−1/2) 标度）** 与 **#40（四项度量分别报告）**——把回撤预算从"蒙特卡洛标定阈值"升级为**路径依赖的鲁棒安全控制**（cushion × direction 参数化），与 **#21 CircuitBreaker** 协同：CircuitBreaker 触发即进入回撤调制降险。衔接 #31（尾部防线常备）。
- **信号设计**（opt-in，默认 OFF；风控层）：
  - `drawdown_modulated_control(cushion, direction, dd_limit)` → 鲁棒安全控制动作（cushion × normalized direction）；
  - 准入：启用前须验证"同一下限不降期望收益"的实现正确性；与 #21 CircuitBreaker 串联（熔断→调制降险）；
  - 优雅回退：无控制框架 → 退化为 §13.11.3 回撤预算阈值 + 对称 vol-target。
- **Caveat**：理论/math.OC，有限视界；与 #40 四项度量一致（回撤深度/恢复时间须分别处理）；默认关闭，避免把理论控制直接当实盘指令。

#### §13.18.6 Financial Tail Risk Beyond Lipschitz via Semi-Discrete Optimal Transport (arXiv:2609.27785)  *[re-announced this week; originally 2026-08-17]*
- **论文**：Financial Tail Risk Beyond Lipschitz Continuity via Semi-Discrete Optimal Transport（q-fin.RM；交叉 cs.CE/q-fin.CP/stat.ML，2026-08-17，本周 pastweek 重现）。
- **核心发现**：金融收益厚尾，尾部风险估计是组合风控核心。现代神经生成器（normalizing flow/GAN/diffusion）经 Lipschitz 组件映射，而 **Lipschitz 映射的高斯必为次高斯**——更重尾目标在任何有限 Lipschitz 常数下无精确匹配（Monge-Ampère：目标密度越深谷需越高增益映射、方差越大）。Semi-Discrete Optimal Transport（SDOT）放宽映射正则而非源尾类：power diagram 给每训练点一 cell 恰含 1/N 源测度，尾部点靠**跨 cell 边界**抵达而非拉伸。主实验扫 Merton jump-diffusion kurtosis 94→1679：SDOT 尾部比 0.85–0.94（跨种子 std<0.025），而所有学习生成器要么压缩要么膨胀尾部且方差随动增长；21 年回测 SDOT 在 CVaR 优化下给最佳风险调整市场中性策略（Sharpe 0.70、最大回撤 −2.60% vs 次优 0.40）。
- **Framework mapping**：升级 **§13.8.5 厚尾/CVaR 闸门** 与 **§13.15.2 熵因子模型**——为"生成模型尾部不可信"提供**机制解释**（Lipschitz 约束→推不出重尾）与**修复路径**（SDOT 等放宽正则的尾部分层方法）；衔接 #17（禁止 IID/高斯假设）。
- **信号设计**（护栏，opt-in，尾部风险读数）：
  - `sdot_tail_estimate(returns)` → SDOT 尾部分层估计（替代 Lipschitz 生成器）；
  - 准入：任何用神经网络生成器估尾部的模块须**显式报告尾部压缩/膨胀**（论文证明 Lipschitz 必偏），或改用 SDOT；与 §13.8.5 CVaR 闸门串联；
  - 优雅回退：无 SDOT → 退化为 §13.7 移动块 bootstrap / §13.8.5 分位 CVaR。
- **Caveat**：8 页短文、S&P500 实证；**"生成模型尾部不可信"是负面结果护栏**，非新 alpha；与 #17/#31 尾部防线常备一致。

#### §13.18.7 Cost-Sensitive Online Window Size Selection (arXiv:2609.29887)
- **论文**：Cost-Sensitive Online Window Size Selection for Portfolio Management（math.OC；交叉 cs.LG/q-fin.PM，2026-09-24）。
- **核心发现**：变化市况下成本敏感的在线窗口选择。两层级框架：用候选窗口尺寸构建组合，经在线学习**动态聚合**（把候选窗口当"专家"）。用**含换手损失**更新聚合权重；推导有限视界**成本敏感 tracking-regret 界**（含聚合组合换手），static regret 为特例。有界损失+成本率下，适当调参的 Fixed Share 对次线性切换预算达**渐近零 tracking-regret**，Hedge 覆盖 static 情形。
- **Framework mapping**：升级 **§13.2 动态交易成本** 与 **§13.12.1 regime 路由波动率集成**——窗口尺寸选择须**成本感知**（含换手），而非固定窗口或纯 IC 最优；把"候选窗口=专家"的在线聚合直接落到 §13.12.1 的 regime 路由与 §13.6 波动率预测的窗口管理。衔接 #35（冲击建模）。
- **信号设计**（opt-in，默认 OFF）：
  - `cost_sensitive_window_aggregate(candidate_windows, turnover_loss)` → 含换手损失的在线聚合权重（Fixed Share / Hedge）；
  - 准入：启用前须验证 tracking-regret 界（有界损失+成本率）；与 §13.12.1 regime 路由串联（窗口随 regime 切换）；
  - 优雅回退：无在线学习 → 退化为 §13.9.1 成本最优 span / 固定窗口。
- **Caveat**：理论/math.OC，无市场数据；"窗口=专家"在线聚合是方法启示，须过 #25/#33 再实盘；默认关闭。

#### §13.18.8 Active Portfolio Management in Concentrated Equity Markets (arXiv:2609.27113)
- **论文**：Active Portfolio Management in Concentrated Equity Markets（q-fin.PM；交叉 math.OC/q-fin.MF，2026-09-22）。S&P500 历史 1995–2024 OOS，15bp 比例成本从财富直接扣。
- **核心发现**：等权组合长期难被战胜，但**相对表现 regime 依赖**——市场集中度上升+高相关（尤其泡沫期）等权跑输。据此建随机控制问题：投资者在等权与市值加权间按**随机多样性-离散度（SDD）模型**预测主动配置；二次代理刻画摩擦，线性 FBSDE 给最优配置，显式"aiming in front of a moving target"交易率（Gârleanu-Pedersen 风）。OOS 1995–2024：策略累积净收益高于等权与市值加权，信息比高于等权（扣 15bp 后）。
- **Framework mapping**：升级 **§5 仓位** 与 **#30 单标的/行业上限**——提供"集中度上升期主动超配小市值/等权"的配置层解释，与**本周真实归因 admitted 的 `size` 因子（小市值跑赢 CSI300）形成互补**：size 因子在集中度上升期更易跑赢，SDD 模型给出"何时加大小市值暴露"的 regime 信号。衔接 #31（regime 读数）。
- **信号设计**（opt-in，默认 OFF；配置层）：
  - `concentration_aware_alloc(sdd_forecast, ew_port, cap_port)` → 按 SDD 在等权/市值加权间主动配置；
  - 准入：须过 #25（OOS 扣成本）/ #33（ESS）；与 size 因子正交（size 已 admitted，SDD 作其 regime 调制而非重复）；
  - 优雅回退：无 SDD 模型 → 退化为等权/市值加权静态混合。
- **Caveat**：S&P500 实证（1995–2024，15bp 成本），A股须重验（小市值溢价结构不同）；"集中度上升期等权跑输"正解释 size 因子为何本周跑赢——**证据互证而非独立 alpha**。

> **本周集成小结**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。信号设计以「函数签名 + 准入条件 + Caveat」表述，延续 §13.6–§13.17 的文档化范式。本周主题为**证据纪律升级（验证不可能三角、LLM 因子冻结裁判）+ 信号库工程化（共享目标稀释）+ capitalflow 缺口补数（流动性感知代理）★ + 风险机器精化（回撤不变性、OT 尾部、成本敏感窗口、集中市场 PM）**：§13.18.1 把"k-fold 在时间序列上不可信"证明为守恒律（expanding walk-forward 是 Pareto 前沿）；§13.18.2 把 LLM 因子挖掘拆为"提议/冻结裁判"分离（anytime-valid 假发现保证）；§13.18.3 揭示"等权多信号会误奖 dilution"（须用正 IC 边际 β 准入）；§13.18.4 **优先针对 excluded capitalflow 设计流动性感知合成代理管道**（须过 #90/#27，不得冒充已解决）；§13.18.5/6/7/8 升级回撤控制/尾部 OT/成本敏感窗口/集中市场 PM。须强调：§13.18.1（验证守恒律）、§13.18.2（冻结裁判等待 500 日）、§13.18.6（生成模型尾部不可信）的核心价值是**护栏**（证据纪律），非新 alpha；§13.18.4 的合成代理仍须过 triple_gate 才准入。新增约束 #92–#99。

#### §13.19.1 Shared Models, Selective Trading, and Order Flow (arXiv:2610.01897) ★优先（针对 excluded capitalflow 缺口）
- **关键发现**：在合成市场中，新闻**表述方式**改变各 LM 家族在提交订单中的占比——融资事件 Qwen 订单份额变动 48pp、裁员事件 Mistral 变动 40pp，而净订单数几乎不变；同质群体在其活跃决策同向时会**移除反向流**。作者给出解析分解，说明选择可改善或恶化价格精度，即使总需求敏感度不变。证据限于表述束与提交流，预留了清洗复现与已知价值验证。
- **Framework mapping**：直接补强 **§13.18.4 流动性感知代理** 与 **#44（知情流持续性）/ #43（跨股资金流）**——该文证明"净订单数稳定 ≠ 信息流稳定"：资金流代理若只看净 signed flow，会漏掉**流构成（哪些策略/模型提交）**的微观结构信息。呼应 #95（合成代理不得冒充已解决）：capitalflow 缺口的代理必须区分**反向流被移除**效应，而非简单 net signed flow。
- **信号设计**（opt-in，默认 OFF；capitalflow 补数路线）：`flow_composition_read(proxy)`——在 #95 的 `synthetic_fundflow_proxy`（turnover/|Δprice| 或 amount/|ret|）之上，**叠加流构成异质性读数**（如各流源方向份额的方差），作为流质量而非净流向信号；代理仍须过 #90 厚尾稳健推断 + §13.9.2 triple_gate，失败则 capitalflow **维持 EXCLUDED**。
- **Caveat**：实证在**合成 LM 市场**（非 A股），"48pp 份额变动而净数不变"是选择假象非可交易 alpha；本文明示——**净流 ≠ 信息流**，强化 #95 的纪律而非提供现成因子。

#### §13.19.2 Certified Alpha Capacity: Statistical Evidence, Economic Lifetime, and Arbitrage under Decay (arXiv:2610.01115) ★
- **关键发现**：在统一 KL 信息尺度上同时度量**统计证据**与**剩余机会**，给出典型高斯模型的精确可行性阈值与普适信息下界；有限信息预算产生**生存前沿、搜索惩罚**，并形成"套利活动缩短可认证机会寿命"的市场均衡（附 funding-rate 回顾研究）。
- **Framework mapping**：直接强化 **#33 ESS（信息预算=ESS）/ #91（过门控≠edge）/ §13.9.2 衰减检验 / #83（ESFM 经济寿命）**——任何通过 triple_gate 或 §16 归因的因子都拥有**可认证的经济寿命**，套利会缩短之；呼应 #36（羊群/CVaR）将拥挤读作寿命缩短信号。
- **信号设计**：新增 `alpha_capacity_lifetime(factor)`——以 KL 证据→衰减阈值作为"可部署时钟"，仅当剩余 KL 机会 > 0 时因子可放量；按 ESS(#33) + triple_gate 周期重验，拥挤(#36/#83) 升高即缩短寿命。
- **Caveat**：高斯规范模型；funding-rate 研究为示意非 A股；定理给的是可行性阈值**非配方**，强化 #91（pass≠edge，edge 有寿命）。

#### §13.19.3 Admissible Portfolio Optimization: Information Constraints, Conditional Efficient Frontiers (arXiv:2610.00147) *[originally 2026-09-10, appeared in this week's announcement batch]*
- **关键发现**：将**条件信息本身设为决策变量**，受硬可接纳约束（可用性 / 无套利 filtration 扩张 / 统计分离 / 干预不变性）；证明"按决策损失选择"在存在前瞻信息时**必引入 look-ahead**；127 个候选驱动下，可分散风险仅在干预可接纳下跨干预稳定，而对预分散组合几乎不变（残差依赖即共同因子本身）。
- **Framework mapping**：强化 **#89（PIT 对齐，look-ahead=信息集违反）/ §13.10.7 / §13.14.4 广义二次风险 / §5 组合**——任何因子的条件信息若用了决策后数据即**不可接纳**；预分散组合（我们的等权 HS300 构造）不应假设特质可接纳。
- **信号设计**：`admissible_information_class(factor)`——优化前声明信息可接纳性，拒绝任何用 post-decision info 的特征；二阶遗憾一致估计器给出搜索→缺陷的可测率。
- **Caveat**：127 驱动市场研究限于个股；预分散组合近乎不变 → 等权 HS300 构造**不得依赖特质可接纳**；look-ahead 定理是硬警告（呼应 #89）。

#### §13.19.4 Collusive Behaviour in Deep RL for Optimal Execution Games (arXiv:2610.00619)
- **关键发现**：两玩家有限期 Almgren-Chriss 清算博弈中，独立 PPO 智能体学到**惩罚机制**（对偏离者加速清算、自损不显著），使成本低于 Nash 基准——提供"习得超竞争结果是共谋"的行为/经济证据。
- **Framework mapping**：强化 **#35（被动冲击/执行成本）/ #61（微观结构仿真）/ #87（RL 部署警示）**——用 RL 或 agent 仿真建模执行成本/市场冲击时，须加**共谋稳健性检查**。
- **信号设计**：`collusion_robust_cost_check(schedule)`——以 **Nash 基准为地板**校准 `simulated_broker` 冲击，而非用习得调度；习得调度若优于 Nash 即标记**警示**（非成本估计）。
- **Caveat**：2 玩家有限期**合成**；A股执行有 T+1/涨跌停改变博弈；该发现是对"信任 RL 习得执行成本"的**警示**非新 alpha。

#### §13.19.5 PPO-HRAP: Hybrid Regime-Aware Policy for Risk-Controlled Trading (arXiv:2610.01325)
- **关键发现**：将 PPO actor 与**波动率感知 regime 先验**混合（VIX 条件回撤惩罚 + 目标暴露偏离 + 换手成本），SPY 2020–22 样本最大回撤 34.10%→18.47%，Sharpe 0.6447；但换手高、跨资产仅单次证据。
- **Framework mapping**：强化 **§13.12.1 regime 路由 / §13.3 regime 检测 / #59（状态依赖去风险）/ #38（校准≠增长）/ #31（regime 作描述符）**——blend 习得动作与 regime 目标暴露。
- **信号设计**：`regime_aware_execution(policy, vix_regime)`——波动率条件 regime 先验调制执行动作（非方向信号）；与 #31 一致（regime 描述符非方向）。
- **Caveat**：单 SPY 窗口(2020–22, 牛+COVID regime)、高换手、跨资产仅单次 → **禁止部署**；27.62% 总收益是研究值（呼应 #38/#91）；默认 OFF。

#### §13.19.6 Verify Claims, Not Scores: Evidence-Based Verification of Modular Agents (arXiv:2610.01348)
- **关键发现**：对模块化 agent 的每次结论记**证据**（supported/unsupported/unresolved/not-evaluated + 成立边界）；oracle 策略度量可达改进、单组件置换定位价值损失、检验校验者分数是否真约束所声称量——应用于组合配置 agent 揭示"完美 regime 信息价值依赖动作集""运行时校验者可被绕过而无可见变化"。
- **Framework mapping**：强化 **§16 signal-attribution / #80（观点源）/ #25（审计）/ #50（deflation）/ #78（LLM 因子挖掘）**——审计审的是**证据**而非 agent 分数。
- **信号设计**：扩展 `signal_attribution` 增加 `claim_verdict`（supported/unsupported/unresolved）+ 成立边界；任何新因子晋升前跑 **oracle 可达改进检查**。
- **Caveat**：发现限于所研究 agent/环境；贡献是**协议**而非实证结论（呼应 #25/#78 搜索 deflation）。

#### §13.19.7 Social welfare and price discovery in double auction markets (arXiv:2610.01562)
- **关键发现**：纯交换经济中，重复双向拍卖的**不动点 = Walras 均衡**，价格序列聚点收敛到带转移的 Walras 均衡——首次给出实验室现象的理论解释。
- **Framework mapping**：强化 **§13.18.4 流动性感知 / 微观结构**——价格发现即均衡收敛，为 #95 合成代理提供**微观结构基桩**（订单簿 → 均衡价）。
- **信号设计**：以双向拍卖收敛作 `synthetic_fundflow_proxy`(#95/#100) 的**微观结构健全性校验**——代理隐含价持续偏离收敛均衡即标数据质量告警。
- **Caveat**：纯交换经济、**理论**（无实证）；是微观结构基桩**非信号**。

#### §13.19.8 Portfolio Choice under General Utility with Transaction Costs and Search Frictions (arXiv:2610.00998)
- **关键发现**：有限期组合优化含比例交易成本 + Cox 过程跳时到达的交易机会；效用可非凹/非增/不可微；HJB 半线性非局部，给出唯一有界解与最优马氏反馈；数值显示同一交易动作对应**多个区间**、背离常规买-不交易-卖序、最优风险权重突变。
- **Framework mapping**：强化 **§13.10.6 被动冲击 / #35（交易成本）/ §5 配置 / #98（成本敏感窗口）**——再平衡建模为**搜索摩擦**问题。
- **信号设计**：`friction_aware_rebalance(cost, search_arrival)`——仅当"搜索机会"跳达时才交易，相较连续再平衡降换手；与 #98 一致。
- **Caveat**：HJB 非局部、非凹 → 数值非闭式；理论；A股 T+1/涨跌停改变跳达假设。

> **本周集成小结（§13.19）**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。主题为**资金流微观结构与证据纪律升级**：§13.19.1★ 把 excluded capitalflow 缺口从"净流"推进到"流构成异质性"（呼应 #95，仍须过 triple_gate 才准入）；§13.19.2 把"过门控≠edge"量化为**alpha 经济寿命**（KL 证据→衰减时钟，强化 #91/#33/#83）；§13.19.3 把条件信息设为可接纳决策变量并给出 **look-ahead 硬定理**（强化 #89）；§13.19.4/5 升级 RL 执行与 regime 交易（共谋稳健性检查 / 波动率先验混合，呼应 #35/#87/#59）；§13.19.6 把 §16 证据审计推进到 claim-level verdict（强化 #25/#50/#78）；§13.19.7/8 补微观结构基桩（双向拍卖收敛 / 搜索摩擦再平衡）。须强调：§13.19.2/3/4/6 核心价值是**证据纪律与护栏**（alpha 有寿命、条件信息须可接纳、RL 执行须共谋校验、审计审证据），非新 alpha；§13.19.1 的流构成读数仍须过 triple_gate 才准入，capitalflow 维持 EXCLUDED。新增约束 #100–#107。

#### §13.20.1 FactorBench: A Portfolio-Aware Benchmark for Automated Factor Mining (arXiv:2610.06947)
- **关键发现**：在 5 个股票市场、9 类自动化挖掘方法（遗传编程 / RL / 生成模型 / LLM agent）上比较约 5000 个挖掘因子；经"因子有效性 → 时序泛化 → 超越风险与风格暴露的可预测性 → 跨方法池独特性（含与 Alpha101 相似度）→ 复合信号质量与 after-cost 多空/纯多组合表现"三级评估，结论是**没有任何范式持续占优**。
- **Framework mapping**：直接强化 **#78（LLM/agent 因子挖掘须结构化无前视+搜索 deflation）/ #93（propose-don't-judge 冻结裁判）/ §13.9.2 triple_gate**——因子挖掘评估必须在**组合感知**契约下进行（共享数据+评估契约，符号式与可执行 Python 因子同测），而非仅比 IC；"无范式占优"意味着技能**不得默认偏好** LLM/GP/RL 任一挖掘范式。
- **信号设计**：`factor_mining_benchmark_contract(method)`——任何自动挖掘出的因子须报告 (a) 与 Alpha101 的相似度/跨方法池独特性（避免重复挖掘）；(b) **after-cost 纯多 AND 多空**双向组合表现（不只 IC）；(c) 过 triple_gate(#27) 才准入；LLM agent 挖掘额外过 #78 搜索 deflation + #93 冻结裁判。
- **Caveat**：基准覆盖 5 市场但未含 A股；"无范式占优"是对技能**偏好任一挖掘范式**的警示，非否定挖掘——挖掘产出须统一过治理链。

#### §13.20.2 Diffusive Market Impact: A Consistent Microfoundation (arXiv:2610.11691) ★优先（针对 excluded capitalflow 缺口）
- **关键发现**：结构价格扩散性解释了市场冲击的"平方根律"及其向低交易率线性区的 crossover；信息中性策略产生**扩散型冲击态** j=U·w（U 为因果 all-pass 滤波器，w 为交易计划的 innovation）；冲击收益为白噪声，尽管单个套利者无法重建交易策略。双指数流模型下冲击衰减落在 50%–60% 窄带；真实市场长尾冲击相位被"扭曲"，允许冲击传播子完全松弛（弱长期均值回复）。
- **Framework mapping**：直接补强 **§13.18.4 / §13.19.1 / §13.19.7 流动性感知代理** 与 **#44（知情流持续性）/ #95（合成资金流代理）/ #100（流构成异质性）**——该文给出"流→价"的**因果 all-pass 传播子**微观基础：capitalflow 代理不应是 `turnover/|Δprice|` 这类瞬时静态比率，而应建模为**流 innovation 经因果传播子到价格的脉冲响应**（衰减 50–60% 带）。
- **信号设计**（capitalflow 补数路线，opt-in 默认 OFF）：`synthetic_fundflow_proxy_v2(flow, ret)`——在 #95 的 `synthetic_fundflow_proxy` 之上，以**因果 all-pass 传播子**建模流 innovation→收益冲击（脉冲响应衰减 50–60% 带，长尾相位允许传播子完全松弛）；叠加 #100 流构成异质性读数（净 signed flow 不足以代表信息流，反向流被移除时净数不变）；代理仍须过 #90 厚尾稳健推断 + §13.9.2 triple_gate，失败则 capitalflow **维持 EXCLUDED**。配套 **2610.10053（Bonart 平方根冲击律诠释）** 作冲击标定参考、**2610.08801（带宽受限横截面聚合近似设计）** 作免费源降采样下的代理聚合方法。
- **Caveat**：单作者理论模型（EU/US 微观结构）；"50–60% 衰减带"是模型预测非 A股实测；合成代理仍须过 triple_gate 才准入，未过则 capitalflow 维持 EXCLUDED（呼应 #95/#100）。

#### §13.20.3 Residual Learning in Empirical Asset Pricing (arXiv:2610.09613)
- **关键发现**：残差学习让资产定价神经网络在保留并精炼浅层基准的前提下加深——价值加权多空组合 OOS Sharpe：深层残差 2.07 > 浅层 1.92 > 深层前馈 0.89（约 2.3 倍）；证明**模型深度本身是资产定价中的额外经济价值来源**，并使原生"large asset pricing model"更可行。
- **Framework mapping**：强化 **因子建模 / #42（预测差归因）/ §14 治理链**——深化神经资产定价因子时须用残差连接**保留浅层对应物**，否则纯深度前馈 OOS Sharpe 崩至 0.89（约 54% 损失）。
- **信号设计**：`residual_deepen_asset_pricing(model)`——任何神经资产定价因子深化须以残差学习接回浅层基准；"large asset pricing model" 野心须过 #27 三闸门 + #33 ESS + §13.9.2 triple_gate（深度≠edge，#91）。
- **Caveat**：2.07/1.92/0.89 为美股本研究窗口值；A股须重验；残差学习是**结构技巧非新 alpha**，深度增益须过治理链确认。

#### §13.20.4 Diagnosing and Guiding PPO in an Analytically Solved Broker–Trader Game (arXiv:2610.03598)
- **关键发现**：将 PPO 置于解析可解的连续时间 broker–trader 博弈（与知情交易者 + 随机不知情订单流交互）；零不知情流下验证选 PPO–FFNN 逼近参考动作，但**随机不知情流下 PPO–FFNN/LSTM 仍不准确**（critic 不可靠地对邻近动作排序，potential-based reward shaping 亦无可靠改善）；部分信息下因果 certainty-equivalent 控制器贴近参考而 PPO 误差更大。冻结解析策略后让 PPO 在成本变化后微调，成本减半可复现地缩小 2.22% 的 gap。
- **Framework mapping**：强化 **#35（被动冲击/执行成本）/ #61（微观结构仿真）/ #87（RL 部署警示）/ #103（RL 执行共谋稳健）/ #104（regime RL）**——RL 执行策略**必须对照解析/数值基准诊断**，而非只看 PnL。
- **信号设计**：`rl_execution_benchmark_diagnostic(policy, analytical_ref)`——任何 RL 执行策略须报告 (a) critic 对邻近动作的排序可靠性；(b) 部分信息下因果 certainty-equivalent 控制器作**地板**的差距；(c) 解析策略作晋升前起始策略与适应基准；PPO-only 无基准诊断部署**禁止**（呼应 #87/#103/#104）。
- **Caveat**：解析博弈为合成（知情+不知情流）；A股 T+1/涨跌停改变博弈；该文是对"信任 RL 习得执行"的**诊断基准**非新 alpha。

#### §13.20.5 Latent Continuum of Regimes in Limit Order Book Dynamics (arXiv:2610.05740)
- **关键发现**：对 EURO STOXX 50 期指 LOB（987 交易日，30/45/60s 聚合），状态云用 SPD 协方差矩阵表示、有效维约 1.4；17 种方法 + 全云几何证书**一致支持连续统而非离散 regime**；主导潜坐标捕获 83.66%–85.27% 变化并跟踪 VSTOXX（无 regime 标签），OOS R² 峰值 0.7483（约 10 分钟）；细分 tier 在 OOS 失效，宏观 tier 泛化最好。
- **Framework mapping**：强化 **#81（BOCPD 变点检测）/ #31（regime 作描述符）/ #87（RL 部署 regime 闸门）**——regime 指标应是**低维连续应力坐标**而非硬 k 态；离散化连续统会导致 OOS 性能损失。
- **信号设计**：`regime_continuum_stress(lob_cov)`——#81 BOCPD 及任何 regime 指标须**暴露连续潜应力坐标**（非仅变点/离散标签）；粗宏观 tier 泛化、细 micro tier 过拟合，故 regime 路由用宏观 tier，连续细尺度信息作监控态；与 #31 一致（描述符非方向信号）。
- **Caveat**：EURO STOXX 50 期指（2022–25）；A股 L2 须重验；连续统证据强但"预测峰值约 10 分钟"→ 仅作短周期 regime 描述符非方向信号。

#### §13.20.6 Multi-period Mean-Expectile Portfolio under Wasserstein Ambiguity (arXiv:2610.11917)
- **关键发现**：expectile 是**唯一兼具 coherent 与 elicitable 的 law-invariant 风险度量**；不同于 CVaR，其无 Rockafellar–Uryasev 表示，作者用包络定理将 worst-case expectile 表征为双段仿射积分核唯一根，从而可直接套用 Wasserstein 对偶；3 层均值-expectile 问题重述为 4 个参数 LP；90 只 FTSE 成分 3341 OOS 日上，expectile 模型在 9/9 参数格**全面优于**匹配设定的 CVaR 模型（半径非平凡时显著）。
- **Framework mapping**：强化 **#41（认证型 Wasserstein DRO）/ #44 / §13.11.4 / §13.13.5（CVaR 非对称）**——Wasserstein-DRO 组合可用 **expectile** 替代 CVaR（coherence+elicitability 优势）。
- **信号设计**：`wasserstein_expectile_portfolio(ret, radius, ground_metric)`——在 #44 Wasserstein DRO 框架内以 expectile 作尾部风险度量（须过 MCS/多重检验 #44）；**显式检查 ground metric 诱导的退化**（组合塌缩为集中或过度分散）。
- **Caveat**：FTSE 90 成分实证；A股须重验；ground metric 决定极限组合集中/分散，退化须检测（呼应 #44 不可行/小标的数回退 CVaR）。

#### §13.20.7 CVaR under Reward–Penalty Mechanism for Robust Portfolio Management (arXiv:2610.09246)
- **关键发现**：在 joint loss 分布不确定（含于多元分布集）下，导出 reward–penalty 机制下 worst-case CVaR 的**显式闭式**，推广 Jagannathan(1977)/Chen(2011)/Cai(2024)；在经典与广义均值-协方差分布集下求最优配置使 worst-case CVaR 最小；实证显示该模型组合优于多个基线，且"将下行风险纳入组合损失"比单独考虑任一项**更好管理风险并获更高收益**，揭示期望收益与 worst-case CVaR 的权衡。
- **Framework mapping**：强化 **§13.13.5（CVaR 状态依赖非对称再配置）/ #59（非对称再配置）/ #17（无 IID）**——CVaR 优化须**惩罚下行风险**（reward–penalty 机制）而非仅最小化损失。
- **信号设计**：`cvar_reward_penalty_portfolio(loss, downside, ambiguity)`——在 #59 非对称再配置框架下，以 reward–penalty 项把下行风险显式计入 worst-case CVaR 目标；该不对称参数是 #59 的**非对称再配置旋钮**而非自由超参。
- **Caveat**：闭式基于均值-协方差分布集假设；A股厚尾下分布集须放宽（呼应 #17）；reward–penalty 权重须过 #25/#33 校准。

#### §13.20.8 The Noise Is the Signal: Correlated Sampling Error Is Rank-Informative (arXiv:2610.08194)
- **关键发现**：proxy 指标常按"历史实验中与 north-star 效应跟踪紧密度"选取；但 proxy 与 north-star 在同一批客户上估计，**采样误差相关**。在 262 实验、69 候选 proxy 档案中，共享误差对候选的排序与"无共享误差一致性"（disjoint 随机半样本）Spearman 相关 0.65——**共享误差本身携带 proxy 质量信息**；过度校正反而丢弃信号、留下主要排序噪声（noisy north-star + 有限实验数），held-out 真实实验（disjoint 半样本）复现预测排序 Spearman 0.93。
- **Framework mapping**：直接补强 **#78（LLM 因子挖掘 proxy）/ #95（capitalflow 合成代理选取）/ #25（审计）**——构造 capitalflow 代理（#95）或任何 proxy 指标时，**相关采样误差对排序 proxy 有信息量**，不应被完全校正掉。
- **信号设计**：`proxy_rank_by_shared_error(proxies, target)`——proxy 选取用**相关采样误差的排序信息量**（非过度校正共享误差）；在 **disjoint 随机半样本**上验证 proxy 排序（避免共享误差偏置）；映射到 capitalflow 代理 (#95/#100) 构建：synthetic_fundflow_proxy 的代理质量排序用共享误差信息，不过校正。
- **Caveat**：实验平台档案（262 实验）非金融因子库；结论"过度校正丢弃信号"是对 #95 代理构建的**方法论护栏**非新 alpha；须配 #25 审计与 #90 厚尾推断。

> **本周集成小结（§13.20）**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。主题为**因子挖掘基准纪律 + 市场冲击微观基础补 capitalflow 缺口 + 证据纪律延续**：§13.20.1 把自动因子挖掘置于**组合感知基准契约**下（无范式占优 ⇒ 技能不偏好任一挖掘范式，须过 triple_gate+#78/#93）；§13.20.2★ 把 excluded capitalflow 缺口从"净流/流构成"推进到"**流→价因果 all-pass 传播子**"微观基础（衰减 50–60% 带，呼应 #95/#100，须过 triple_gate 才准入）；§13.20.3 把神经资产定价深化锚定**残差学习**（避免纯深度 OOS 崩塌）；§13.20.4 把 RL 执行锚定**解析基准诊断**（critic 排序可靠性 + 因果地板，呼应 #87/#103/#104）；§13.20.5 把 regime 指标重构为**低维连续应力坐标**（离散化连续统损失 OOS，呼应 #81/#31）；§13.20.6/7 升级尾部风险组合（expectile 替 CVaR / reward-penalty CVaR，呼应 #44/#59）；§13.20.8 把 proxy 选取的方法论护栏落到**相关采样误差排序信息量**（呼应 #78/#95/#25）。须强调：§13.20.4/5/8 核心价值是**证据纪律与护栏**（RL 须基准诊断、regime 须连续、proxy 须防过度校正），非新 alpha；§13.20.2 的因果传播子代理仍须过 triple_gate 才准入，capitalflow 维持 EXCLUDED。新增约束 #108–#115。

#### §13.21.1 Market Impact Estimation via Causal Foundation Models (arXiv:2610.12537) ★优先（针对 excluded capitalflow 缺口）
- **关键发现**：市场冲击本质是**因果量**（"若我没交易，价格会是多少？"），但经典模型（Almgren–Chriss、propagator）把价格对 flow 做回归，当**知情流经信息渠道也推动价格**时估计有偏。作者构建 Causal Market Simulator（连续时间因果 PFN，训练于含隐藏信息流的合成市场先验，混淆强度为每 episode 精确旋钮）：朴素估计器偏差有闭式解、实证达 **最高 68% 高估**；PFN 在高混淆下追踪无偏 oracle；其 **do-ablated 孪生**（去掉干预输入）塌缩到窗口前均值。零样本下对 ABIDES LOB 中 metaorder 以真值尺度响应（+0.38 前兆标准差 vs 反事实），并在 BTC/ETH/SOL 永续 ~2,300 个、Nasdaq ~3,800 个流突增上复现（"与因果迁移一致但非证明"）。迁移关键在于**把 metaorder 编码为新增 flow 而非钳制价格水平**；循环状态空间变体使冲击沿执行时长累积（与 transformer 的平坦响应相反），与实测 metaorder 冲击相关从 +0.68 升至 +0.92~+0.96。
- **Framework mapping**：直接补强 **§13.20.2 / §13.19.1 / §13.18.4 流动性感知代理** 与 **#44（知情流持续性）/ #95（合成资金流代理）/ #100（流构成异质性）/ #109（因果 all-pass 传播子）**——把 capitalflow 缺口从"因果传播子"再推进到"**因果基础模型 + do-intervention 去混淆**"：朴素 price-on-flow 回归因知情流混淆而高估达 68%，代理必须以 do-ablated 反事实价（去混淆冲击）为口径，而非净流回归。
- **信号设计**（capitalflow 补数路线，opt-in 默认 OFF）：`causal_market_impact_proxy(metaorder, lob)`——metaorder 编码为新增 flow，用 do-ablated 因果模型估反事实价（去混淆冲击，呼应 #109）；代理仍须过 #90 厚尾稳健推断 + §13.9.2 triple_gate，失败则 capitalflow **维持 EXCLUDED**；循环状态空间变体优先（冲击沿执行时长累积，相关 +0.92~+0.96）。
- **Caveat**：合成先验 + crypto/Nasdaq 概念验证；"与因果迁移一致但非证明"；朴素 flow→price 回归高估 68% ⇒ capitalflow 朴素代理须 do-ablation 去混淆（呼应 #95/#109）；A股须重验。

#### §13.21.2 Common Signals, Spurious Cross-Excitation, and Identification in Multivariate Hawkes Processes (arXiv:2610.19428)
- **关键发现**：多元 Hawkes 广泛用于测度事件数据的内生交互，但**潜在共同信号**可凭空制造表观激励（apparent excitation）而无结构交互——作者刻画该线性投影，构造与 common-signal 模型**共享均值强度与 Bartlett 谱**却激励机制不同的稳定非负 Hawkes，确立**二阶不可辨识**的具体形式；导出 Cox 移民 Hawkes 的**三阶累积量**，在 2/3 维系统建立归一化结构参数的局部辨识；三阶信息可区分二阶结构相同的机制（弱信号下有限样本局限显著）；受限参数族用分箱计数 Whittle 估计，建一致性+渐近正态+可行三明治标准误；crypto 应用显示推断激励对模型设定极敏感、仅凭谱拟合作结构解释不足。
- **Framework mapping**：直接补强 **#78（LLM 因子挖掘 proxy）/ #95（capitalflow 合成代理选取）/ #44（知情流持续性）/ #25（审计）/ #90（厚尾推断）**——capitalflow 代理（#95）或任何 proxy 若把"共同信号制造的表观流激励"误读为真实结构流，即落入二阶不可辨识；须用三阶累积量 / 分箱 Whittle 结构辨识 + 三明治 SE，拒绝"激励≈common-signal 替代"的伪流信号。
- **信号设计**：`hawkes_structural_identification(events)`——要求三阶累积量 / 分箱 Whittle 结构辨识 + 三明治 SE；若 proxy 激励可被 common-signal 替代 Hawkes 复现则判伪流信号；映射到 capitalflow 代理 (#95)：synthetic_fundflow_proxy 须过三阶结构辨识，否则维持 EXCLUDED。
- **Caveat**：仅 2/3 维局部辨识；弱信号下有限样本局限显著（crypto 实证）；A股须重验；谱拟合 alone 不足以结构解释（呼应 #25 审计）。

#### §13.21.3 Neural Estimation of Irreversibility in Real and Simulated LOB Paths (arXiv:2610.16151)
- **关键发现**：路径不可与其逆区分则无时间箭头，故**时间不可逆性是"从轨迹 alone 读出有向机制"的必要条件**；作者定义粗粒度 LOB 路径的**不可逆率 = 每事件前向/反向 log-密度比**，用 order-invariant MLP + TCN 估 3 周 Nasdaq MBO：NVDA 的 order-invariant / order-sensitive 估计为 0.036 / 0.054 nats/事件，**ordering increment = 0.018**；保留单步转移表的 surrogate 仅恢复 30% 不可逆性；increment 对 12 只标的每个 held-out 日均为正、随粗粒度尺度变化 >10 倍；queue-reactive 模拟器匹配有序率 0.052 vs 0.054，但 ordering increment 0.0006 vs 0.018（用 block 构成而非 block 顺序构建非对称）。提出以**不可逆性的 ordering & scale profile** 作 LOB 模拟器基准。
- **Framework mapping**：直接补强 **§13.20.5 regime 连续潜应力 / §13.19.1 / #44（知情流持续性）/ #95（合成资金流代理）/ #100（流构成异质性）/ #109（因果传播子）**——不可逆性的 **ordering increment**（order-sensitive − order-invariant）是**流方向性读数**（非净流），把 capitalflow 代理从"净流"再推进到"流时序不对称性"；scale profile 作鲁棒性维度（呼应 §13.20.5 连续应力坐标）。
- **信号设计**（capitalflow 补数路线，opt-in 默认 OFF）：`lob_irreversibility_profile(lob_path)`——算 ordering increment（流方向性）作流质量而非净流向信号；粗粒度 scale profile 作鲁棒性报告；代理仍须过 #90 厚尾稳健推断 + §13.9.2 triple_gate，失败则 capitalflow **维持 EXCLUDED**。
- **Caveat**：Nasdaq MBO 3 周 / 12 标的；ordering increment 随尺度 >10 倍变化 ⇒ proxy 须报粗粒度 scale profile 防单尺度过拟合；A股 L2 须重验。

#### §13.21.4 Where Backtests and Live Trading Part Ways: Six Defects from One Intraday System (arXiv:2610.21846) ★
- **关键发现**：日内策略回测会漂离实盘，且漂移**从不在汇总统计量中显现**。作者报告实盘一个美股日内系统与其回测 replay 对比发现的 **6 个缺陷**：数据类 3（默认行情仅含真实开盘量极小部分、历史价做了分红复权而实盘单从未见、实盘下载但回测从未用到的数据）、代码类 2（仓位步超过实盘账户限制、UTC 时间戳按纽约时间读）、配置类 1（开关开启但从未到达下单代码）；每例给症状/误差量级/成因/现守卫测试；收尾 10 点清单。不声称系统盈利。
- **Framework mapping**：核心**证据纪律护栏**——强化 **#91（过门控≠edge）/ #25（审计）/ #50（搜索 deflation）/ #78 / §14 治理 / §16 信号归因**：回测-实盘漂移是**静默**的（不进汇总统计），任何因子/策略准入前须有回测-实盘 parity 守卫（replay 实盘日、与回测比对、对 6 类缺陷断言相等）；呼应 §13.20.4（RL 执行须基准诊断）但推广到**所有策略**。
- **信号设计**：`backtest_live_parity_guard(strategy)`——replay 实盘日，与回测比对 (a) 行情量覆盖 (b) 分红/拆细复权 parity (c) 代码路径可达性 (d) 配置可达性 (e) 时区 (f) 仓位限制；对 6 类缺陷断言 parity；接入 #25 审计 + §16 replay（呼应 #91）。
- **Caveat**：单一美股日内系统实证；不声称盈利；10 点清单通用 ⇒ 技能须把 parity guard 设为因子/策略准入**硬前置**（呼应 #91/#25），不靠汇总统计自证。

#### §13.21.5 AlphaRLM: Literature-Grounded Symbolic Factor Discovery (arXiv:2610.14959)
- **关键发现**：公式化 alpha 挖掘用 **RL 框架训练 LLM 从金融文献构造可执行符号因子**（无需输入因子表达式）；LEGO（Literature-Guided Operator Assembly）以文献衍生思路 + 可执行算子为条件提供语义先验；用 **executable-validity + grouped-return-separation 奖励**（捕捉因子分位间非单调结构）把生成策略与市场反馈对齐。CSI300 / CSI1000 / S&P500 实验显示年化超额收益优于强因子挖掘与 LLM 基线；**8B 模型即获强跨市场表现**。
- **Framework mapping**：直接强化 **#78（LLM 因子挖掘须结构化无前视+搜索 deflation）/ #93（propose-don't-judge 冻结裁判）/ #108（组合感知基准契约）/ §13.9.2 triple_gate**——LLM 从文献+市场反馈生成因子，但须过 triple_gate + **组合感知基准（after-cost 纯多 & 多空）** + **冻结裁判**（LEGO 文献锚定、不自评）；CSI300/CSI1000 实证可直接作 A股校验。
- **信号设计**：`alpharlm_pipeline(literature, operators)`——文献引导算子装配 + grouped-return-separation 奖励；产出因子须过 #93 冻结裁判（不自评）+ #108 组合感知基准 + #27 triple_gate；8B 跨市场仅作初筛非准入证据。
- **Caveat**：文献锚定但策略与市场反馈对齐 ⇒ 仍须 #78 搜索 deflation + #93 冻结裁判；跨市场 8B 须 A股重验；"优于基线"须 after-cost 复核（呼应 #108）。

#### §13.21.6 Realized Tail-Risk Conditional Autoregressive Expectile Models (arXiv:2610.13446)
- **关键发现**：提出 **RTCARE** 模型联合预测 VaR 与 ES：把由日内高频收益构造的**实现尾部测度**（realized quantile、realized ES）纳入条件 expectile 的动态与测量方程，使下尾风险信息进入预测；MCMC 估计；美国股收益实证中 RTCARE 在多数尾部水平 **competitive 且常优于**已有替代，MC 复现与滚动预测下结果稳定。
- **Framework mapping**：升级 **#113（expectile 替 CVaR 于 Wasserstein-DRO）/ §13.11.4 / §13.13.5（CVaR 状态依赖非对称）/ §5 仓位尾部闸门**——把 #113 的 expectile 推进到**实现高频 expectile CARE 尾部风险预测**；与 §13.9.2 triple_gate / #44 MCS 共用尾部风险治理。
- **信号设计**：`rtcare_tail_risk(ret, hf_intraday)`——realized quantile/ES feed 入条件 expectile → 联合 VaR/ES；须过 #44 MCS/多重检验 + #17 厚尾；退化检查（呼应 #113 ground metric 退化）。
- **Caveat**：美国股收益实证；MCMC 重算成本；A股厚尾须放宽分布集（呼应 #17）；realized HF 须 tick/L2 数据（A股限制）。

#### §13.21.7 Regime Detection in Latent Factor Models — A Bayesian Decision-Theoretic Approach (arXiv:2610.20366)
- **关键发现**：regime-switching 多因子模型常用，但过滤本身不决定"何时该对推断的 regime 变动作出反应"；作者把**含潜因子与隐藏 regime 的在线 regime 检测**表述为**贝叶斯决策问题**（权衡 false alarm / 检测延迟 / 误分类）；后验非 Markov ⇒ 表为测度值最优停止问题，用粒子滤波 + MC 动态规划近似；单变点 Heston 作基准；潜信息程序可优于可行的 plug-in 规则。
- **Framework mapping**：强化 **#31（regime 作描述符）/ #81（BOCPD 变点）/ #112（regime 连续潜应力坐标）/ #104（regime RL 须跨 regime 验证）/ #59（非对称再配置）**——regime 检测是**决策问题**（行动阈值），非仅过滤；连续 stress 坐标驱动（呼应 §13.20.5 / #112）。
- **信号设计**：`regime_decision_threshold(latent_factor, posterior)`——贝叶斯决策（false-alarm vs delay vs misclass）设 regime 变动作出反应的阈值；粒子滤波后验；连续 stress 坐标驱动（呼应 #112）。
- **Caveat**：Heston / regime-switching Vasicek 数值；A股须重验；决策阈值须校准 false-alarm/delay 权衡（呼应 #59/#31）。

#### §13.21.8 Algorithmic Collusion Without Deterrence: Auditing the Punishment Mechanism in Q-Learning Pricing Agents (arXiv:2610.21867)
- **关键发现**：独立表格 Q-learning 在 Bertrand 双寡头中收敛到超竞争价格，经典归因归为"习得奖励-惩罚（undercut→报复）"。作者复现 Calvano(2020) 脉冲响应，但在**冻结策略（学习关闭）**下审计发现该模式**不识别机制**（回报过定而非选择性）；10 对中 9（914/1024）单吸引子盆=整个状态空间，任何扰动都返回所激者、强制提价触发与 undercut 相同报复；co-training 产生窄 dyad-specific 盆，重配对冻结智能体协调崩塌 80%；惩罚主张不自洽：1 期 undercut 不盈利（92% 对）但**对冻结伙伴 DP 最优偏离平均盈利 +17.5%**——合谋因"偏离从未被试"而非"偏离不划算"存续。
- **Framework mapping**：强化 **#103（RL 执行共谋稳健）/ #104（regime RL）/ #87（RL 部署警示）/ §13.20.4（RL 执行须基准诊断）**——RL "习得的惩罚机制"读入价格 ≠ 真实机制；审计须 **冻结策略 + DP 最优偏离测试**，而非仅脉冲响应；把 §13.20.4 的诊断基准推进到"机制审计"。
- **信号设计**：`rl_collusion_audit(policy, env)`——冻结策略，对冻结伙伴算 DP 最优偏离；若最优偏离盈利 ⇒ 惩罚机制假（合谋靠惯性非威慑）；重配对测试（协调崩塌 %）作鲁棒性；呼应 #103/#104/#87。
- **Caveat**：Bertrand 双寡头仿真（非金融 LOB）；最优偏离 +17.5%；A股须重验；脉冲响应 alone 不足以判定 RL 机制（须 DP 最优偏离）。

> **本周集成小结（§13.21）**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。主题为**因果市场冲击补 capitalflow 缺口 + 流信号结构辨识 + 证据纪律延续（回测-实盘 parity / RL 机制审计）**：§13.21.1★ 把 excluded capitalflow 缺口从"因果传播子"推进到"**因果基础模型 + do-intervention 去混淆**"（朴素 flow→price 回归高估 68%，呼应 #95/#109/#100）；§13.21.2 把流信号辨识锚定**三阶累积量结构辨识**（Hawkes 二阶不可辨识 ⇒ common-signal 伪流，强化 #78/#95/#25）；§13.21.3 把流质量从"净流"推进到**LOB 路径不可逆性 ordering increment**（流方向性读数，呼应 #44/#100/#109）；§13.21.4★ 把"过门控≠edge"落到**回测-实盘 parity 守卫**（6 类静默漂移，强化 #91/#25/#50）；§13.21.5 把 LLM 因子挖掘锚定**文献引导 + 冻结裁判 + 组合感知基准**（强化 #78/#93/#108）；§13.21.6 把尾部风险推进到**实现高频 expectile CARE**（强化 #113/#44）；§13.21.7 把 regime 检测重构为**贝叶斯决策阈值**（强化 #31/#81/#112）；§13.21.8 把 RL 执行审计推进到**机制审计（冻结策略 + DP 最优偏离）**（强化 #103/#104/#87）。须强调：§13.21.4/8 核心价值是**证据纪律与护栏**（回测须 parity、RL 机制须审计），非新 alpha；§13.21.1/2/3 的因果/结构/不可逆性代理仍须过 triple_gate 才准入，capitalflow 维持 EXCLUDED。新增约束 #116–#123。

### 13.22 This-Week arXiv Integration (2026-10-19 ~ 2026-10-23)

Crawled the arXiv **q-fin** recent listing (announcements 2026-10-19 → 2026-10-23, **77 papers** incl. cross-lists); scanned all titles, read 8 abstracts, and selected 8 subsections with a direct, non-speculative mapping. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.21. **本周优先针对 excluded capitalflow 缺口**（#95/#100/#109/#116–#118）从"真实独立数据源"与"微观结构实证"两端推进：北向资金净流（真实源）+ 订单流不平衡 OFI（微观结构实证），并校准执行冲击（影响高换手因子成本）。

#### §13.22.1 Institutional Trader Flow-Following & Liquidity Provision (arXiv:2610.31141) ★优先（针对 excluded capitalflow 缺口）

- **关键发现**：用交易所高频数据检验机构交易者的**日内预测能力**与**流动性提供**如何关联其自营日内盈利。发现交易者中存在**持续预测能力**——基于这些有技能交易者的执行流构建的"流跟随"策略，在多个交易频率下年化 Sharpe 达 **16–63**；匹配买卖执行成仓位后，预测能力每升 1 个标准差对应每匹配仓位 +1.02~1.19 货币单位 P&L；流动性提供强度（被动执行次数 0/1/2）使 P&L 分别 +1.28~1.31 / 再 +3.79~3.82——被动提供流动性有显著财务收益。
- **Framework mapping**：直接补强 **#95（capitalflow 合成代理）/ #100（流构成异质性）/ #109（因果传播子）/ #44（知情流持续性）/ #90（厚尾推断）**——capitalflow 缺口的**第一性补数应是真实独立流数据源，而非合成代理**：A股可免费、长历史、逐股取 **北向资金净流（陆股通/沪深股通）** 作为机构/smart-money 流代理；机构流证据（flow-following Sharpe 16-63、被动执行提升 P&L）同时确认"**流持续性/订单流动量本身是可交易信号**"，但 A股须用北向净流或分钟 bar 买卖拆分重建，禁止把朴素净流直接等同于 capitalflow 已解决。
- **信号设计**（capitalflow 补数路线，opt-in 默认 OFF）：`northbound_fundflow_factor(stock, window)`——北向净流（买额−卖额）滚动标准化作逐股资金流因子；`orderflow_momentum(signed_volume)`——用分钟 bar 买卖拆分重建订单流动量（无拆分数据时禁用）；两候选均须过 #90 厚尾稳健推断 + §13.9.2 triple_gate，失败则 capitalflow **维持 EXCLUDED**。
- **Caveat**：美股交易所数据；A股北向净流为真实但**聚合于互联互通通道**的流（非逐笔机构流），仍须 triple_gate 验证其 A股溢价；机构流 Sharpe 16-63 为美股实证，不可直接外推。

#### §13.22.2 Order-Flow Imbalance Decodability in LOB Foundation Model (arXiv:2610.28753) ★优先（针对 excluded capitalflow 缺口）

- **关键发现**：8.2M 参数 Mamba-3 状态空间模型自回归训练于 8 只美股大盘的 tokenized 消息流，学到市场的内部表征；其中**订单流不平衡（OFI，短 horizon 价格变动的核心驱动）可解码 R²≈0.59**，远高于控制组与基线；表征泛化到未见股票，且在交易量、波动率等度量上均成立；表征**因果可 steering**——沿某特征轴推状态，模型下一消息信念按该特征含义单调变化，呈现"世界模型" emergent 特性。
- **Framework mapping**：直接补强 **#95 / #100 / #109 / #44 / §13.22.1**——把 capitalflow 缺口从"净流/流构成/因果传播子"推进到"**OFI 作为可解码、跨股泛化、因果可 steering 的微观结构潜变量**"：OFI 是订单流信息含量的实证主干，A股可用分钟 bar 的 (close−open)/range×volume 或 L2 买卖拆分近似。
- **信号设计**：`order_flow_imbalance(minute_bars)`——逐股日内 OFI 聚合（分钟 bar 近似或 L2 精确），作 microstructure 候选因子；须过 PIT 对齐(#89) + 厚尾推断(#90) + triple_gate；在未取得可靠买卖拆分前，OFI 候选**禁止**宣称已解决 capitalflow 缺口（呼应 #95/#100/#109）。
- **Caveat**：美股大盘消息流训练；A股零售主导+涨跌停+T+1 改变 OFI 动态，须重验；OFI 是短 horizon 信号，月频因子化须谨慎聚合。

#### §13.22.3 LOB-Impact Benchmark: Calibrating Execution Cost (arXiv:2610.27100)

- **关键发现**：市场冲击在仅做 next-token 预测的神经 LOB 生成器中**自然涌现**；向 5 个自回归模型在 5 只 Nasdaq 股票的生成消息流注入执行式 metaorder，用经验冲击文献的估计量测得冲击律指数 **0.63–1.21**（略高于经典平方根律 0.5）；各模型各股均观察到涌现冲击，但**松弛阶段未观察到冲击衰减**（归因于模型上下文窗口仍短）。开源三阶段基准（free generation / metaorder injection / post-execution relaxation）。
- **Framework mapping**：补强 **§13.10.6 被动冲击 / #35 / #103（Nash 地板）/ §13.22.1**——我们的 `factor_attribution` 用 `net_cost_rate=0.02` 作统一成本；LOB-Impact 实证指数 >0.5 意味着**高参与率 metaorder 冲击高于平方根假设**，高换手因子（volume/momentum 类）的成本可能被低估，须按参与率重新校准；合成 LOB 仿真须过该三阶段基准校验。
- **信号设计**：`participation_adjusted_cost(metaorder, participation)`——对高换手因子按 metaorder 参与率重估冲击（指数 0.63–1.21 作上界参考），写回 `SimulatedBroker`；合成 LOB 须过 LOB-Impact 三阶段（free gen / injection / relaxation）校验，严禁未校准仿真评估策略。
- **Caveat**：指数 0.63–1.21 为生成器实证、非 A股实测；松弛期无衰减 ⇒ 长 horizon 冲击估计偏乐观，校准须保守。

#### §13.22.4 OrderFlowDiT: Full-Field Evaluation of Probabilistic LOB Supply (arXiv:2610.22727)

- **关键发现**：条件扩散 Transformer 预测未来 5 分钟**未归一化的买卖价位数-量场**（bid/ask volume-at-price），用非平衡最优传输（UOT）辅助损失；在 30 只美股 1950 个验证条件上，加 UOT 较纯 MSE 降低 full-field transport cost 45.8%、transport energy score 26.1%，且每只股票均改善；提出结合"价位位移+总量"的 transport cost + proper scoring + calibration 诊断的**全字段评估框架**。
- **Framework mapping**：补强 **#91（过门控≠edge）/ #25（审计）/ #86（概率校准）/ §13.8.5**——任何 LOB/OFI 概率预测须用**全字段评估**（transport cost 敏感于价位位移与总量 + proper scoring + calibration 诊断），禁止仅用聚合统计量评判；预测不确定性须作置信闸门而非方向信号。
- **信号设计**：`full_field_evaluation(forecast, truth)`——对 OFI/LOB 预测报告 transport cost + proper scoring + calibration 诊断（非仅 MSE）；预测区间不确定性驱动 `risk_scale` 收缩，不驱动方向。
- **Caveat**：美股 30 只验证；A股须重验；UOT 改善为方法启示非现成因子。

#### §13.22.5 LOBGrad: Theoretically-Guaranteed Probabilistic LOB Forecasting (arXiv:2610.25495)

- **关键发现**：条件 DDPM 框架 LOBGrad 结合自回归 RNN 编码器与扩散生成器；在指数混合与正则假设下建立**一步 DDPM 噪声预测目标的 excess-risk oracle inequality**（理论 OOS 保证）；在 BTC/USDT、GOOGL、META 上优于无编码器扩散消融，复现 LOB 微观结构典型事实，产出校准的队列预测区间。
- **Framework mapping**：补强 **#91 / #87（RL 部署警示）/ §13.7（共形/移动块校准）/ §13.22.4**——LOB 概率预测器若部署须带**理论 OOS 保证**（excess-risk oracle inequality）；仅经验性能而无理论界/校准诊断的扩散预测器禁止直接驱动仓位；队列预测区间须经验校准。
- **信号设计**：`lobgrad_forecast(lob_history)`——若部署 LOB 预测，优先 RNN 编码器 + 扩散 + oracle-inequality 支撑的置信；队列预测区间须经验校准（呼应 §13.7）。
- **Caveat**：BTC/USDT+美股实证；A股须重验；理论界依赖指数混合假设。

#### §13.22.6 Competitive Market Making Equilibria & Nash Spread Floor (arXiv:2610.30891)

- **关键发现**：N≥2 个策略做市商与单一非策略代表交易者的做市博弈中，在最小资产价值分布假设下**纯策略 Nash 均衡（PSNE）恒存在**，且均衡买卖价差随资产价值波动**严格扩大**；价格离散化后，no-internal-regret 学习者的时间平均玩法在 tick→0 时收敛到连续 Nash 价格包络；数值仿真验证。
- **Framework mapping**：补强 **#103（RL 执行共谋稳健）/ #104（regime RL）/ #87 / §13.10.6 / #31（regime 描述符）/ #112（regime 连续应力）**——做市/执行须以 **Nash 均衡价差为地板校准**；价差随波动扩大 ⇒ 可作 microstructure regime 描述符（呼应 #31/#112），但禁止单独驱动方向。
- **信号设计**：`nash_spread_floor(asset_vol)`——RL 做市策略的习得价差必须以 Nash 均衡价差为地板；若优于 Nash 即警示非成本估计（强化 #103）；波动→价差扩张读数作 regime 描述符。
- **Caveat**：连续报价空间理论；A股报价数据有限，须用可得价差代理；纯策略 Nash 存在性依赖最小分布假设。

#### §13.22.7 LineageEvo: Lineage-Aware LLM Factor Mining (arXiv:2610.29663)

- **关键发现**：公式化 alpha 因子挖掘用 LLM 作语义变异算子；传统 LLM-EA 在个体/种群级组织搜索，导致弱定向、集中于结构相似因子。LineageEvo 用 lineage（进化后裔链）作两类搜索控制：(1) lineage-conditioned LLM 变异（把 lineage 搜索经验蒸馏为算子先验，与全局先验融合）；(2) lineage-stratified 预算分配（按 lineage 集中度平衡质量与多样性）。在 **CSI500 与 S&P500** 上取得最强预测性能，LSPS 给出更平衡的 lineage 分布与结构更广的因子池。
- **Framework mapping**：直接补强 **#78（LLM 因子挖掘）/ #50（搜索 deflation）/ #93（冻结裁判）/ #120（AlphaRLM）/ §13.17.4（信号库成长）**——把 LLM 符号因子挖掘锚定 **lineage-aware 搜索控制**（防搜索收敛于结构相似因子，CSI500 实证直接相关 A股）；新因子仍须过 #93 冻结裁判 + #108 after-cost 基准 + triple_gate，跨市场 8B 仅初筛非准入。
- **信号设计**：`lineage_aware_mining(population)`——LLM-EA 因子挖掘加入 lineage-conditioned 变异 + lineage-stratified 预算；用 LSPS（lineage 与表达式级多样性）作搜索健康度指标；新因子晋升前过 #93 冻结裁判 + #108 after-cost 基准 + triple_gate。
- **Caveat**：CSI500/S&P500 公式化 alpha；A股须重验；lineage 控制是搜索方法论改进，非新 alpha。

#### §13.22.8 NoLBERT News Topics & the Cross-Section of Stock Returns (arXiv:2610.22745)

- **关键发现**：用金融新闻训练的语言模型常在测试同年语料上训练，回测奖励后视。作者用仅预训练于 1976–1995 文本的 NoLBERT 作句子编码器（对比 LDA/MiniLM/FinBERT），在 2012–2024 年 126 万篇文章上把主题转为注意力冲击与股票暴露，预测 1000 只美股收益（8 模型 × 3 再平衡频率）。**最佳验证分数模型在各频率均亏损**；注意力冲击基线用过去 **63 交易日**而非 5 日提升每家 reader 的测试 rank IC；NoLBERT 主题最稳定、预测约与 LDA 持平；所有 reader 与模型等权组合月化净 Sharpe **1.12**，对零显著但**未超过价格基准**。
- **Framework mapping**：补强 **#43（新闻情绪≠收益，须正交/前瞻 IC 校正）/ #80（观点源须 signal-attribution）/ #86 / #18（软确认）**——新闻/另类文本因子须**防后视**（主题建模语料须早于测试期）+ **用长基线**（注意力冲击基线 63 交易日而非 5 日）；实证显示文本因子弱/负（最佳模型各频率亏损、等权组合仅显著于零非价格基准），须谨慎对待。
- **信号设计**：`hindsight_free_news_factor(corpus_pre_test, articles)`——主题建模语料严格早于测试窗、注意力冲击基线 63 交易日；任何新闻主题因子须过 §16 signal-attribution（样本≥30、基率诚实、独立于动量维度）+ #43 前瞻 IC 校正，未过只能软确认(#18)。
- **Caveat**：美股 1000 只、2012–2024；文本因子弱/负实证；A股新闻生态不同须重验；等权组合 Sharpe 1.12 仅 vs 零非价格基准 ⇒ 不构成强 alpha 证据。

> **本周集成小结（§13.22）**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。主题为**真实数据源 + 微观结构实证补 capitalflow 缺口 + 执行冲击校准 + 因子挖掘/文本因子证据纪律**：§13.22.1★ 把 excluded capitalflow 缺口从"合成代理/因果传播子"推进到"**北向资金净流（真实独立源）优先于合成代理**" + 机构流证据确认流动量可交易（呼应 #95/#100/#109/#44）；§13.22.2★ 把缺口锚定"**OFI 可解码 R²≈0.59、跨股泛化、因果可 steering**"的微观结构实证主干（A股须分钟 bar/L2 近似）；§13.22.3 把执行冲击校准推进到"**参与率依赖、指数 0.63–1.21 > 平方根律**"（高换手因子 net_cost_rate=0.02 可能低估，呼应 #35/#103）；§13.22.4/5 把 LOB 概率预测锚定"**全字段评估 + 理论 OOS 保证**"（呼应 #91/#87/#25）；§13.22.6 把做市/执行锚定"**Nash 价差地板 + 波动→价差 regime 描述符**"（呼应 #103/#31）；§13.22.7 把 LLM 因子挖掘锚定"**lineage-aware 搜索控制（CSI500 实证）**"（强化 #50/#78/#93/#120）；§13.22.8 把新闻文本因子锚定"**防后视 + 63 日长基线 + 弱/负实证警示**"（强化 #43/#80/#18）。须强调：§13.22.3/4/5/6/8 核心价值是**证据纪律与护栏**（冲击校准/全字段评估/理论保证/Nash 地板/文本弱信号），非新 alpha；§13.22.1/2 的真实源/OFI 补数仍须过 triple_gate 才准入，capitalflow 维持 EXCLUDED。新增约束 #124–#131。

### 13.23 This-Week arXiv Integration (2026-10-24 ~ 2026-10-31)

Crawled the arXiv **q-fin** recent listing (announcements 2026-10-24 → 2026-10-31, **94 papers** incl. cross-lists); scanned all titles, read 8 abstracts (all submitted 2026-10-24~29), and selected 8 subsections with a direct, non-speculative mapping. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.22. **本周优先针对 excluded capitalflow 缺口**（#95/#100/#109/#116–#118/#124–#125）从"中国 A股微观结构实证"与"被动冲击 queue-sensitive 校准"两端推进：深交所毫秒级委托代理（active exact-match）+ queue-weighted OFI 被动冲击分解，均为 capitalflow 缺口的**订单流微观结构补数路线**；并强化多智能体因子生成多样性（防 collapse）/分散化诚实性/系统性风险识别谦逊/证据纪律（文本无增量、简单胜复杂）。

#### §13.23.1 Information Flow & Market Risk: Transformer Sentiment Does NOT Beat Persistence (arXiv:2610.39636) ★优先（针对文本情绪准入纪律）

- **关键发现**：用 11 只美股 + ModernFinBERT 新闻情绪预测年化波动率（horizon 1/5/22 日，Yang-Zhang，walk-forward 扩展/滚动窗 + 多重检验/HAC 校正）。结果：**naive 波动率持续性基准在所有 horizon 取得最低平均 QLIKE 损失**；加文本情绪仅在 33 个扩展窗比较中的 2 个提升 HAR 预测，且更长 HAC 带宽下均不显著；对 2700 篇新闻文本的盲审进一步刻画 ModernFinBERT 的一致性与置信模式。结论：**未发现 transformer 新闻情绪对波动率预测有普遍增量优势**。
- **Framework mapping**：直接补强 **#43（新闻情绪≠收益，须前瞻 IC 校正）/ #80（观点源须 signal-attribution）/ #86（概率校准）/ §13.22.8（NoLBERT 防后视弱信号）**——文本/情绪类预测的"强基准 + 时间对齐 + 稳健推断 + 谨慎评估"是**前置刚性**：未过 §16 signal-attribution（样本≥30、基率诚实、独立维度）+ #43 前瞻 IC 校正前，文本因子只能软确认(#18)，不得作 sizer；本论文即"强基准击败花哨文本特征"的实证范例。
- **信号设计**：`require_strong_benchmark(text_factor)`——任何新闻/LLM 情绪因子须先对 naive persistence / 等权组合等强基准做 walk-forward + HAC 校正，增量不显著即**驳回**；情绪源仍走 §16 契约 + #43 IC 校正，未过仅软确认。
- **Caveat**：美股 11 只、波动率预测（非收益预测）；A股新闻生态不同须重验；"无普遍增量"≠"永远无效"，个别标的/窗口或有效，但**不可外推为 alpha**，呼应 #38 校准≠增长。

#### §13.23.2 China HFT Order-Flow Microstructure Proxy (arXiv:2610.33400) ★优先（针对 excluded capitalflow 缺口）

- **关键发现**：基于深交所逐笔数据构建 HFT 活动代理——**active exact-match orders**（限价单精确挂在对手方最优价，毫秒级订单簿更新下 HFT 更易提交）；该代理对报价更新反应更快、撤单更快、在深度不平衡有利且价差窄时集中、且预测 100 毫秒至 10 分钟内的中间价收益；用开盘跨通道订单传播延迟的 DID 设计给出**准因果证据**：延迟降低提升 active exact-match 占比，并提高短 horizon 价格变异、扩大价差、增加逆向选择暴露，而实现价差下降、定价误差小幅下降。**A股 T+1、无 maker-taker 返佣、限价修订受限使速度优势偏向方向性流动性抽取**。
- **Framework mapping**：直接补强 **#124（capitalflow 第一性补数=真实独立流数据源）/ #125（OFI 微观结构候选）/ #44（知情流持续性）/ #95（合成代理须 triple_gate）/ #90（厚尾推断）**——把 capitalflow 缺口从"北向净流/OFI 合成"推进到"**A股本土逐笔订单流质量代理**（active exact-match 占比 = 速度优势/方向性抽取的微观结构读数）"；该代理是**逐股**可构建的 order-flow 信号，直接对应 capitalflow 缺口的"逐股资金流"本质，且 A股本土数据无北向通道聚合偏差。
- **信号设计**：`aex_orderflow_proxy(stock_minute_bars)`——用逐笔/分钟 bar 近似构建 active exact-match 占比 + 深度不平衡条件方向性抽取读数，作 capitalflow 候选因子；须过 PIT 对齐(#89) + 厚尾推断(#90) + triple_gate(#27)，且须对 #124 北向净流做并列对照（避免单一源偏差）；未过 triple_gate 前 capitalflow **维持 EXCLUDED**。
- **Caveat**：深交所样本、需逐笔/L2 数据（A股免费源缺）→ 分钟 bar 近似有偏差；T+1/涨跌停改变订单流动态，须重验；active exact-match 是 HFT 代理非直接资金流，禁止宣称已解决 capitalflow 缺口（呼应 #95/#100/#124）。

#### §13.23.3 Optimal Order Placement under State-Dependent Hawkes LOB (arXiv:2610.37324)

- **关键发现**：做市商面对 state-dependent Hawkes 订单流，用 block-based 线性需求把市订单数链接到执行量，给出连续时间离散状态 DP 所需的需求矩；在二次终端库存惩罚下刻画库存依赖报价并推导二次价值函数的逆向递归。LOBSTER 数值实验：1/3 tick 下策略终端财富高于固定价差基准，但 2 tick 基准更高——说明框架数值实现可行，且**终端财富比较 ≠ 库存惩罚目标下的评估**。
- **Framework mapping**：补强 **#117（Hawkes 二阶不可辨识，须三阶累积量/分箱 Whittle 结构辨识拒伪流信号）/ #103（RL 执行共谋稳健）/ #87（RL 部署警示）/ §13.22.6（Nash 价差地板）**——把订单放置建模为 state-dependent Hawkes + 库存惩罚 DP，提供"报价策略≠财富最大化"的评估纪律；执行/做市策略须以库存惩罚目标（非裸终端财富）评估，禁止用终端财富直接宣称策略优劣。
- **信号设计**：`hawkes_order_placement(lob, inventory_penalty)`——做市/执行策略用 state-dependent Hawkes 需求矩 + 二次价值函数逆向递归定库存依赖报价；评估以库存惩罚目标为准（呼应 #87/#103）；Nash 价差地板仍须作为下限校准。
- **Caveat**：LOBSTER 美股实证；A股须重验；2 tick 基准反超说明策略对 tick 尺度敏感，部署前须跨尺度评估。

#### §13.23.4 Queue-Sensitive Passive Market Impact Calibration (arXiv:2610.38442) ★优先（针对 excluded capitalflow 缺口 / 执行冲击）

- **关键发现**：提出**被动市场冲击**（流动性提供限价单的价格响应，区别于流动性消耗市单冲击）的校准框架，基于 Hawkes 驱动市单流 + queue-reactive 限单/撤单动力学模型；价格分解为**通用 propagator 项（由 signed order-flow imbalance 驱动）+ 状态依赖修正项（价格敏感度对最优档成交量的依赖）**，回归仅用两个可观测信号：**propagator 信号 + queue-weighted order-flow imbalance**；高频订单簿校准显示被动冲击项解释经典 propagator 之外的显著价格变异，改善拟合与冲击曲线预测精度。
- **Framework mapping**：直接补强 **#126（LOB-Impact 参与率冲击指数 0.63–1.21）/ §13.10.6（被动冲击 + 未成交风险 #35）/ #125（OFI 微观结构候选）/ #124（capitalflow 真实源）/ #90（厚尾推断）**——把 capitalflow 缺口的 OFI 补数路线与执行冲击校准**统一到 queue-sensitive propagator**：queue-weighted OFI 既是 capitalflow 候选信号（呼应 #125），又是被动冲击的可观测驱动，二者同源；高换手因子（volume/momentum）的 `net_cost_rate=0.02` 须按被动冲击修正重估。
- **信号设计**：`queue_weighted_ofi(minute_bars)` + `passive_impact_calibrator(lob)`——① 用 queue-weighted OFI 作 capitalflow 候选因子（过 #90 + triple_gate，未过则 EXCLUDED）；② 用 queue-sensitive propagator 重估被动冲击，写回 `SimulatedBroker`，修正高换手因子成本（呼应 #126/#35）。
- **Caveat**：Hawkes+queue-reactive 模型假设；被动冲击依赖最优档成交量状态，A股涨跌停/T+1 改变队列动力学须重验；OFI 候选未过 triple_gate 前禁止宣称解决 capitalflow 缺口（呼应 #95/#124/#125）。

#### §13.23.5 Det-MASO: Diversity-Regularized Multi-Agent Factor Generation (arXiv:2610.34936)

- **关键发现**：多智能体因子生成引入**可微 log-determinant 惩罚**直接作用于智能体间相关矩阵，训练期即抑制同质化（成本随资产数线性），防止同质均衡、全程保持因子多样性；context-conditioned scheduler 动态调节各 agent 权重跨 regime，Shapley 交互指数刻画合作结构。实验：IC +1.1%、年化 +6.4%、Sharpe +0.33，优于基线。
- **Framework mapping**：补强 **#78（LLM 因子挖掘须搜索 deflation）/ #130（LineageEvo lineage-aware 搜索控制）/ #93（冻结裁判不自评）/ #108（组合感知基准）/ #50（搜索 deflation）**——把多智能体因子挖掘的"多样性坍塌"问题用**可微 log-det 惩罚 + 线性成本**显式解决（比 lineage 控制更直接作用于相关矩阵），与 #130 互补；新因子仍须过 #93 冻结裁判 + #108 after-cost 基准 + triple_gate，跨市场仅初筛非准入。
- **信号设计**：`det_maso_factor_gen(population)`——多智能体因子挖掘在联合目标加 log-det 惩罚于智能体相关矩阵（线性成本），context scheduler 跨 regime 调权，Shapley 交互指数诊断合作结构；晋升前过 #93 + #108 + triple_gate。
- **Caveat**：实验为公式化 alpha 收益（非实盘）、跨资产线性成本假设；A股须重验；多样性惩罚是搜索方法论改进，非新 alpha（呼应 #38/#91）。

#### §13.23.6 Sparse Autoencoders as Implicit Diversification Regularisers (arXiv:2610.39205)

- **关键发现**：用稀疏自编码器（SAE）以少数活跃特征描述跨资产日收益，问"稀疏表征是否产生稳定因子与更好分散组合"。加密货币（股票作次要测试）时序评估：**SAE 组合波动率持续更低且源于所选资产相关性更低**；但 SAE **未跑赢简单反转策略**（风险调整收益），且因子身份跨训练运行不稳定。贡献在于证明稀疏编码支持组合分散化，同时**明确把风险效应与 alpha/稳定因子身份主张分离**。
- **Framework mapping**：补强 **#30（TDA 拓扑分散化 + 保留滞回换仓）/ #39（单标的/行业上限）/ §13.8.3（去噪相关）/ #44（板块异质性）/ #38（校准≠增长）**——SAE 稀疏表征可作**分散化正则器**（降低相关性→降波动），但**不得读作 alpha**（未胜反转、因子身份不稳定）；与 #39 单标的上限并列作风险机器，不得因"稀疏特征"放大权重。
- **信号设计**：`sae_diversification_regulariser(returns)`——用 SAE 稀疏表征作组合分散化正则（降相关性→降波动），仅作风险层；因子身份不稳定 ⇒ 禁止把 SAE 特征当稳定 alpha 因子，须过 triple_gate 方可进打分（呼应 #38）。
- **Caveat**：加密资产主测试、股票次要；因子身份不稳定 ⇒ 仅作分散化/风险用途，非 alpha；A股须重验。

#### §13.23.7 Contemporaneous Transmission Networks & Systemic Risk (arXiv:2610.37487)

- **关键发现**：对 51 家欧洲上市银行，用递归非高斯网络模型（volatility-标准化收益）构建两个市值加权测度：**SIS（系统性影响分，外生影响潜力）+ SVS（系统性脆弱分，对外部扰动的暴露）**；拟合网络区分 transmitting/receiving 角色，receiving 角色比 transmitting 更易复现，部分连接对后续观测的尾部依赖仍有信息；volatility 标准化大幅降低检出依赖，但全样本模型未满足 shock 独立支撑判据；替代递归排序给出可比方向性尾部不对称，限制了对特定排序的验证强度。
- **Framework mapping**：补强 **#68（多重图神经网络传染通道视图）/ #51（inter-sectoral 失衡）/ #56（重构速率 regime 描述符）/ §13.12.5**——把系统性风险监控从"传染通道视图"推进到"**SIS/SVS 双向（影响 vs 脆弱）量化评分**"，并强调**识别不确定性**（receiving 可复现、transmitting 难复现、shock 独立判据未满足）；作宏观/系统风险 overlay 喂 risk_scale / regime，诊断/监控非 alpha。
- **信号设计**：`sis_svs_scores(returns)`——递归非高斯网络对 volatility-标准化收益构建 SIS/SVS 双向系统性风险评分；显式报告识别不确定性（transmitting 角色复现性弱、shock 独立判据），仅作监控态非方向信号。
- **Caveat**：欧洲银行样本、volatility 标准化降低依赖但非消除；识别限制须披露（呼应 #31 regime 描述符谦逊）；A股银行间/CDS 代理须重验、季度低频。

#### §13.23.8 Simple Portfolios That Deliver Consistent Decent Returns (arXiv:2610.36491)

- **关键发现**：面向个人投资者的实证：小可投宇宙（流动美股 ETF）、月度交易带成本、无卖空无杠杆，组合构建为凸优化、输入来自公开数据、参数全可解释（"simple"）。**仅 3 只 ETF 的简单组合即交付一致 decent 收益、且无需回测期调参**；无收益预测时仅用风险（risk parity / min-vol，EM 拟合统计因子模型），有预测时结合 Markowitz + 动量 + ridge；公开框架可在笔记本上 20 年回测数百组合；组合跑赢标准 60/40。
- **Framework mapping**：补强 **#38（校准≠增长 / 简单可解释优先）/ #41（广义二次风险，目标须显式）/ #30（单标的/行业上限常备）/ #25（审计）/ §13.11.4（Wasserstein DRO 退化回退）**——实证支持技能"**简单、可解释、不调参的组合优于复杂黑箱且不过拟合**"的立场；强化 #38 的校准≠增长纪律与 #41 的显式目标，任何复杂组合须先证明相对 simple baseline 的增量（walk-forward + ESS #33），否则退回简单基准。
- **信号设计**：`simple_baseline_gate(strategy)`——任何新组合/复杂配置须先在 simple baseline（风险 parity / min-vol / 60-40）上做 walk-forward + ESS 闸门(#33)，无显著增量即拒绝复杂化（呼应 #38/#41）；复杂模型仅作风险正则用途，不得因"更复杂"默认启用。
- **Caveat**：美股 ETF/个人投资者设定，非 A股/机构；无杠杆无卖空，与技能可杠杆设定不同；"跑赢 60/40"是弱基准，须补强基准对比（呼应 #88）。

> **本周集成小结（§13.23）**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。主题：**A股订单流微观结构补 capitalflow 缺口 + 执行冲击 queue-sensitive 校准 + 多智能体因子生成多样性 + 分散化/组合诚实性 + 系统性风险识别谦逊 + 证据纪律（文本无增量/简单胜复杂）**——与本周真实归因 **admitted=[]（零因子跑赢沪深300）** 形成呼应：本周论文无新正 alpha 突破，多为**证据纪律与护栏**（文本无增量/简单胜复杂/分散化≠alpha/识别不确定性），恰好支撑"当前窗口无因子可准入、须持续重验"的治理结论（#91/#101）。★ capitalflow 缺口推进：§13.23.2 把缺口锚定"**A股本土逐笔 active exact-match 订单流代理**"（深交所实证，逐股可构建、无北向聚合偏差），§13.23.4 把 OFI 补数与执行被动冲击统一到 **queue-sensitive propagator（queue-weighted OFI 双用途）**；二者仍须过 #89/#90/triple_gate，未过则 capitalflow **维持 EXCLUDED**（呼应 #95/#100/#124/#125）。其余：§13.23.1 文本情绪强基准纪律（#43/#80/#86）、§13.23.3 Hawkes 订单放置+库存惩罚评估（#117/#87/#103）、§13.23.5 多智能体 log-det 多样性惩罚（#78/#130/#93）、§13.23.6 SAE 分散化正则≠alpha（#30/#39/#38）、§13.23.7 SIS/SVS 双向系统性风险+识别谦逊（#68/#31）、§13.23.8 简单组合 baseline 闸门（#38/#41/#33）。新增约束 #132–#139。


### 13.24 This-Week arXiv Integration (2026-11-02 ~ 2026-11-08)

Crawled the arXiv **q-fin** recent listing (announcements 2026-11-02 → 2026-11-08, **99 IDs** incl. cross-lists); scanned all titles, read 8 abstracts (all submitted 2026-11-02~06), and selected 8 subsections with a direct, non-speculative mapping. Follows the opt-in, config-driven, graceful-fallback pattern of §13.6–§13.23. **本周与真实归因 admitted=[]（连续第二周零因子跑赢沪深300）强呼应**：两篇论文（§13.24.1 anytime-valid 晋升检验、§13.24.7 时序非平稳 rank reversal 三分解）分别**为严格 triple_gate 提供理论背书**与**机理解释**；★ 优先针对 excluded capitalflow 缺口推进"身份感知订单流"（§13.24.5，on-chain 方法论验证）与"张量 LOB/OFI"（§13.24.4）两条补数路线。

#### §13.24.1 Anytime-Valid Promotion Tests for Adaptive Financial Research Agents (arXiv:2611.03384)

- **关键发现**：提出 anytime-valid 晋升检验协议——用 e-process（e-value 的时间累积）做**成本感知**的因子/策略晋升，避免自适应多次检验的 family-wise error 膨胀；在模拟"金融研究 agent 反复 backtest 直到显著"场景下，传统固定 horizon 检验的 family crossing 率 **94.5% → 经 anytime-valid 控制后 0.0%**——即反复试错直到"显著"几乎必然出现假阳性，而 e-process 控制使其归零；市重复盘成本后，几乎无因子能"晋升"。
- **Framework mapping**：补强 **§14 因子治理 / #27 三闸门 / #91（过门控≠edge）/ #101（alpha 寿命）/ §13.17.5（过门控≠技能）**——为我们的**严格 triple_gate（长块 bootstrap + 调仓周期聚合 + 双基准）提供理论背书**：自适应研究（反复换因子/参数直到显著）下固定 horizon 检验失效（family crossing 94.5%），必须用 anytime-valid 控制；这正解释为何宁可"严格到零准入"也不放松门控——放松门控会在自适应搜索下制造假阳性准入，强化 #101 的衰减时钟与 #50 搜索 deflation。
- **信号设计**：`anytime_valid_promotion(evalues, costs)`——任何因子晋升须经 e-process 累积（成本感知），而非单次固定 horizon 检验；因子挖掘/换模（#32 shadow-swap、#50 deflation）流程中，禁止用"试到显著"的 adaptive 路径宣布因子有效。
- **Caveat**：模拟/agent 场景实证；e-process 控制的是 family-wise error 而非保证 edge；其"市后零晋升"恰说明当前窗口 admitted=[] 可能部分源于搜索纪律收紧，须结合 #101 区分"真无 edge"与"搜索未过"。

#### §13.24.2 PanelGP: A Probabilistic Factor Model for Asset-Return Panels (arXiv:2611.04040)

- **关键发现**：提出 GP（高斯过程）先验的**条件因子模型**，对资产收益面板建模，学习**非线性、条件于宏观状态的因子载荷**；在 S&P500 1995-2024 上，非线性条件载荷**优于 IPCA（线性）**，组合 Sharpe 更高、min-var 波动更低，并提供不确定性量化。
- **Framework mapping**：补强 **§2 因子库 / §13.17.2（高维因子模型 PCA 误差下界）/ #38（校准≠增长）/ §13.2**——我们的因子为线性特征（close/MA60、MA5/MA60 等）；PanelGP 表明**条件于 regime/宏观状态的非线性载荷**可捕获线性因子遗漏的结构；建议把现有线性 characteristics 因子升级为条件/非线性（如 regime-conditional loadings），但须走 #93 冻结裁判 + #108 after-cost 基准 + triple_gate，跨市场仅初筛。
- **信号设计**：`panelgp_conditional_loadings(panel_returns, macro_states)`——用 GP 条件因子模型学 regime/宏观条件载荷，替代固定线性载荷；新载荷组合的因子仍须过 triple_gate，未过仅作风险正则。
- **Caveat**：S&P500 1995-2024 美股；GP 计算重、A股须重验；非线性载荷须防过拟合（呼应 #38/#50）。

#### §13.24.3 Neural Realized Measures: Forecast-Supervised Intraday Aggregation for Volatility Forecasting (arXiv:2611.07287)

- **关键发现**：提出 forecast-supervised intraday aggregation——用预测目标（而非固定采样）指导日内高频收益如何聚合为 realized volatility 估计；在加密货币（比特币等）上 **QLIKE 改善 7.23% / 8.15% / 9.22%**（不同 horizon）；即"如何聚合日内信息"本身可被学习，优于固定 RV 估计量。
- **Framework mapping**：补强 **§13.6（Log-HAR + TTM 波动率预测）/ §13.7（UQ 共形/移动块）/ #42（波动率维度）/ §13.17.7（粗糙波动率）**——我们的 volatility 因子用固定 RV 估计；Neural Realized Measures 表明**监督式日内聚合**可系统性改善 RV 预测（QLIKE -7~9%），可升级 §13.6 的 RV 输入为 forecast-supervised 聚合；改善须过 #25 审计与 #50 deflation，且加密货币实证不可直接外推。
- **信号设计**：`forecast_supervised_rv(intraday_returns, target)`——用预测目标指导日内收益聚合为 RV（替代固定采样 RV），升级 §13.6；预测区间须经验校准（呼应 §13.7）。
- **Caveat**：加密货币主测试；A股/股指须重验；监督聚合须防目标泄漏（前视），聚合权重须 PIT 对齐(#89)。

#### §13.24.4 TensorLOB: Structure-Preserving Tensor Learning for Limit Order Book Forecasting (arXiv:2611.02866)

- **关键发现**：提出 structure-preserving tensor learning 做限价订单簿（LOB）预测，把 LOB 快照建模为张量并保留其结构；在 **FI-2010 基准上四 horizon（10/20/50/100 步）的 precision/recall/F1 取得 SOTA**；张量域建模优于基于向量展平的基线。
- **Framework mapping**：补强 **§13.22.2（OFI 可解码 R²≈0.59）/ #125（OFI 微观结构候选）/ #90（厚尾推断）/ #143（张量 LOB 微观结构）**——把 capitalflow 缺口的 OFI/订单流补数路线推进到**张量域 LOB 结构建模**（FI-2010 SOTA），提供"订单簿结构本身含可预测信息"的实证主干；A股可用 L2 快照构张量近似；仍须过 #90 + triple_gate，未过则 EXCLUDED。
- **信号设计**：`tensor_lob_forecast(lob_tensor)`——用 structure-preserving 张量模型预测 LOB 演化，提取订单流/微观结构特征作 capitalflow 候选；须 PIT 对齐(#89) + 厚尾推断(#90) + triple_gate，未过禁止宣称解决 capitalflow 缺口（呼应 #95/#100/#124/#125）。
- **Caveat**：FI-2010（美股/期指）基准；A股 L2 数据有限且 T+1/涨跌停改变 LOB 动态，须重验；张量模型计算重，仅作候选非准入。

#### §13.24.5 Beyond Anonymous Order Flow: Wallet Identity as a Feature for Short-Horizon Return Prediction (arXiv:2611.05218) ★优先（针对 excluded capitalflow 缺口）

- **关键发现**：Hyperliquid L4 记录暴露**伪匿名钱包地址**（持久身份），作者重构全深度订单簿，把钱包身份作为短 horizon 收益预测特征；2026-07 数据覆盖 **171 亿条消息、147,113 个钱包的 1430 万笔 aggressive 订单、843 亿美元 taker 名义额**；**名义加权的 10 秒 markout 排名在相邻 10 日窗口持续（Spearman rho=0.52）**；协变量调整后的验证 markout 在 top ventile 达 3.11 bp；在 100ms 网格上，描述已评分 top-decile 钱包的 11 个特征把 1 秒样本外 **R² 从 10.88% 提升到 12%**。
- **Framework mapping**：直接补强 **#95 / #100 / #109 / #124（capitalflow 真实独立源）/ #125（OFI 微观结构候选）/ #90（厚尾推断）/ #44（知情流持续性）**——把 capitalflow 缺口从"北向净流/OFI 合成/active exact-match"推进到"**身份感知订单流（wallet identity 编码行为/知情结构）**"：钱包身份是比匿名 OFI 更细的 order-flow 特征，且具持续性（rho=0.52）。但须诚实：这是**加密货币 on-chain L4 数据**的方法论验证，**A股无 L4/钱包身份数据**，故本法是"身份/行为特征可编码订单流信息"的概念证明，A股补数仍须走 §13.22.1 北向净流 / §13.23.2 深交所 active exact-match / §13.23.4 queue-weighted OFI 等本土路线；capitalflow 维持 EXCLUDED。
- **信号设计**：`identity_aware_orderflow(wallet_features, markout)`——用持久身份（钱包/账户）的 order-flow 行为特征（aggressive 方向、markout 持续性）作 capitalflow 候选；A股可类比"账户/席位级委托行为"（龙虎榜席位、北向席位）近似钱包身份；须过 #90 + triple_gate，未过禁止宣称解决 capitalflow 缺口（呼应 #95/#100/#124/#125/#144）。
- **Caveat**：Hyperliquid 加密货 L4 数据、T+0 无涨跌停；A股无钱包身份、T+1/涨跌停/北向通道聚合，类比须重验；身份特征须防隐私/合规（仅聚合行为、不触个体），且持续性 rho=0.52 为加密货实证不可外推。

#### §13.24.6 Specification LASSO and a Flexible Characteristics-Based Asset Pricing Model (arXiv:2611.03391)

- **关键发现**：提出 Specification LASSO（S-LASSO），两步法（LASSO + Adaptive Group LASSO）在半参数加性模型中**同时做变量选择与模型设定**，含变量间交互；理论具 **oracle 性质（选择一致性 + 渐近正态）**；蒙特卡洛显示优于现有；实证应用于 characteristics-based 资产定价，探索资产特征对横截面收益的**线性+非线性效应及其与 firm size 的交互**。
- **Framework mapping**：补强 **§2 因子库 / #38（校准≠增长）/ #50（搜索 deflation）/ §13.2 / §13.17.2**——我们的线性 characteristics 因子（value/quality/size）可扩展为**含交互（尤其 ×size）的非线性加性规格**；S-LASSO 的 oracle 性质给出"哪些特征/交互真正有非线性效应"的选择依据，避免盲目加交互项（呼应 #50 搜索 deflation）；新规格须过 #93 冻结裁判 + #108 after-cost 基准 + triple_gate。
- **信号设计**：`specification_lasso_factors(characteristics, returns)`——用 S-LASSO 在半参数加性模型中选特征+交互（尤其 ×firm size），识别非线性效应；新因子晋升前过 #93 + #108 + triple_gate，跨市场仅初筛。
- **Caveat**：模拟+特征模型实证（非 A股实盘）；交互项须防维数爆炸与过拟合（呼应 #38/#50）；A股须重验。

#### §13.24.7 Decomposing Rank Reversals under Temporal Nonstationarity (arXiv:2611.04116) ★（直接解释本周 admitted=[] 机理）

- **关键发现**：在 temporal nonstationarity 下，模型性能排名因对记忆的异质敏感度而在训练 horizon 间反转；作者推导模型无关的**样本外 R² 分解为 target alignment / miscalibrated aggressiveness / predictive instability**；在 **14 个线性/树/神经架构的大规模金融面板**上验证——**经验 rank reversal 由 miscalibrated aggressiveness 的可预测骤升驱动**；给出 ridge 在局部漂移下的最优记忆闭式解。
- **Framework mapping**：**直接解释本周 §14.4 归因结论（admitted=[] 连续两周）的机理**——补强 **#101（alpha 经济寿命）/ #91（过门控≠edge）/ #27（三闸门）/ #50（搜索 deflation）**——因子在 temporal shift 下 OOS R² 因 miscalibrated aggressiveness 骤升而 rank reversal，正是我们 12 因子在严格门控（长块 bootstrap + 周期聚合）下集体失败的根源；本论文为"严格长块/周期聚合门控不可放松"提供理论支撑，并给出"复杂度/记忆相位边界"作为何时该因子可能重新有效的诊断（呼应 #101 衰减时钟）。另可交叉引用 **2611.06919**（2026-05 提交、本周 q-fin recent 重列；Brazilian 市场：混合策略 Jensen alpha 显著 1.11%/月 p=0.005 但 HML 不显著 p=0.544、SMB 显著 p=0.000、市场 beta≈0.58——再次印证"超额可能来自 tilt 而非 alpha"，与我们的等权溢价识别 #14 同向）。
- **信号设计**：`nonstationarity_rank_decomp(oos_r2, horizons)`——对任何因子/模型做 OOS R² 三分解（alignment/aggressiveness/instability），定位其失败来自"记忆/复杂度错配"还是真无 edge；在因子准入(#27)前先跑该分解，miscalibrated aggressiveness 骤升 ⇒ 该因子在当前相位无效，须按 #101 时钟重验而非永久淘汰。
- **Caveat**：14 架构金融面板实证；分解为诊断工具非新 alpha；最优记忆解为 ridge/局部漂移，A股须重验；#101 衰减时钟仍为主导治理动作。

#### §13.24.8 Penalize the Common Trade: A Collision-Aware Layer for Learned Portfolios (arXiv:2611.03453)

- **关键发现**：不同学习系统共享数据/目标/表征时会做出近乎相同的交易（signal collision）；线性冲击博弈显示每个配置者选了过多共同敞口（未承担对他人施加的价格效应）；overlap-dependent toll 可恢复社会最优；反馈模型给出收益响应式配置变得不稳定的精确增益。提出简单后处理层：形成组合前**减去对近期共同收益模式的 loading 惩罚**。在 **10 只跨资产 ETF、2012-01~2026-07 共 760 周、10bp 自融资成本**的冻结面板上，该层把**最大回撤 23.6% → 14.1%、波动率 12.6% → 10.7%、超额 Sharpe 0.664 → 0.667**；但配对平稳 bootstrap 95% 区间宽（回撤改善 [-3.3,18.4]pp，含零）。
- **Framework mapping**：补强 **§5 仓位 / #30（单标的/行业上限）/ #39（分散化）/ §13.23.8（simple baseline 闸门）/ #31（regime 描述符）**——我们的 top20% 等权组合存在**信号碰撞/拥挤**风险（多因子常同向选股）；该 collision-aware 层是 opt-in 后处理：减去对近期共同收益模式的暴露，降低回撤/波动；但须诚实：boot CI 含零 ⇒ 改善非确定，仅作风险正则（呼应 #38）。
- **信号设计**：`collision_aware_layer(weights, common_mode)`——组合形成前减去对近期共同收益模式的 loading 惩罚（重叠依赖 toll）；作为 opt-in 后处理层降低拥挤回撤；须与 #30/#39 上限并用，且改善须过 #25 审计 + 配对 bootstrap（区间含零则仅作风险正则）。
- **Caveat**：10 ETF 跨资产面板、2012-2026；共同模式识别依赖历史窗口、regime 切换下可能失效；回撤改善 CI 含零 ⇒ 不可读作确定增益（呼应 #38/#88）；A股须重验。

> **本周集成小结（§13.24）**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。主题：**因子治理严格性的理论背书 + 因子模型非线性/条件化升级 + 波动率/微观结构实证 + 非平稳 rank reversal 机理解释 + 组合拥挤防护**——与本周真实归因 **admitted=[] 连续第二周** 形成强呼应：§13.24.1（anytime-valid 晋升检验）为"严格 triple_gate 不可放松"提供 family-wise error 控制理论（adaptive 搜索下固定 horizon 检验 family crossing 94.5%→0%）；§13.24.7（时序非平稳 rank reversal 三分解）直接解释 12 因子集体失败的根因（miscalibrated aggressiveness 骤升），与 #101 alpha 寿命 / #91 过门控≠edge 同向，并交叉引用 2611.06919（巴西市场：超额来自 tilt 非 alpha，HML 不显著、SMB 显著，呼应 #14 等权溢价识别）；★ capitalflow 缺口推进：§13.24.5（钱包身份感知订单流，Hyperliquid L4 on-chain 实证，markout 持续性 rho=0.52、R² 10.88%→12%）把缺口锚定到"身份/行为特征编码订单流信息"的方法论验证，但 A股无 L4 数据须走本土路线（§13.22.1/§13.23.2/§13.23.4），capitalflow **维持 EXCLUDED**；§13.24.4（张量 LOB 预测 FI-2010 SOTA）把 OFI/订单流补数推进到张量域结构建模；其余：§13.24.2 PanelGP 条件因子模型（S&P500 优于 IPCA）、§13.24.3 Neural Realized Measures 监督式日内聚合改善 RV 预测（加密货 QLIKE -7~9%）、§13.24.6 Specification LASSO 含 ×size 交互的非线性特征规格（oracle 性质）、§13.24.8 collision-aware 组合层降拥挤回撤（maxDD 23.6%→14.1%，但 CI 含零仅作风险正则）。新增约束 #140–#147。


### 13.25 This-Week arXiv Integration (2026-11-09 ~ 2026-11-15)

Crawled the arXiv **q-fin** recent listing (announcements 2026-11-09 → 2026-11-15, IDs incl. cross-lists); scanned titles, read 8 abstracts (submitted 2026-11-10~12), selected 8 with direct, non-speculative mapping. Opt-in / config-driven / graceful-fallback per §13.6–§13.24. **本周与真实归因 admitted=[]（连续第三周零因子跑赢沪深300）强呼应**：★ 优先针对 excluded capitalflow 缺口推进"PIMOT 价格冲击代理"（§13.25.1）与"删失拍卖价格补数管道"（§13.25.8）两条补数路线；另新增季节异象因子类（§13.25.2）、事件驱动"意外规模"因子（§13.25.4）、个性-市场异质响应（§13.25.3）等候选，均以 triple_gate 为硬门控。

#### §13.25.1 Price-impact Martingale Optimal Transport (arXiv:2611.17247) ★优先（针对 excluded capitalflow 缺口）

- **关键发现**：在动态交易产生二次临时价格冲击下，提出 martingale optimal transport 对偶——primal 松弛严格 martingale 约束、以对特定 martingale 的偏离作惩罚，给出 superhedging 价格；单资产单期可解释为 weak optimal transport 并在 Wasserstein 投影意义下刻画；SPX 期权数据示证：价格界随 order size 单调变化。
- **Framework mapping**：补强 **#95 / #100 / #124 / #125（capitalflow 真实独立源）/ #143（张量 LOB）/ #90（厚尾推断）/ #44（知情流持续性）**——把 capitalflow 缺口从"北向净流/OFI/身份感知订单流"推进到**价格冲击代理（price-impact proxy）**：PIMOT 下 order-flow 的边际交易冲击（二次临时冲击）是可被估计的微观结构量，per-stock 冲击强度（由 volume/return 协变估计）即 order-flow 信息的价格化代理；须与 amihud（`|ret|/amount` 水平非流动性）区分轴（冲击=边际成本、amihud=水平非流动性），二者正交互补。
- **信号设计**：`price_impact_proxy(volume, returns)`——用 volume-return 协变估计 per-stock 边际交易冲击（PIMOT 二次冲击对偶），作 capitalflow 候选；须 PIT 对齐(#89) + 厚尾推断(#90) + triple_gate，未过禁止宣称解决 capitalflow 缺口（呼应 #95/#100/#124/#125/#143）。
- **Caveat**：SPX 期权实证；A股 T+1/涨跌停改变冲击动态、须重验；冲击代理须防与 amihud 共线，正交化(#145)后入打分。

#### §13.25.2 Global Seasonality Factor Investing (arXiv:2611.15657)

- **关键发现**：在 global futures 验证五类季节异象（债/商品/股指普遍）；非线性 per-market 模型拟合独特季节模式；walk-forward OOS 示证：快模式（日/月）gross 强但换手极高、net-of-cost 转负，慢模式（日-季/半年/年）net 为正（除日-季）；等权集成 Sharpe 与既有 global 时序因子组合不相关、且 +30%。
- **Framework mapping**：补强 **§2 因子库 / #38（校准≠增长）/ #108（after-cost 基准）/ #80/#88（换手上限）**——季节异象可作**新因子类**（与现有 6 因子正交），但须成本感知 walk-forward；快模式因换手转负须剔除，仅慢速模式候选。
- **信号设计**：`seasonality_factor(returns, calendar_features)`——per-market 非线性季节模型取慢速日历特征（日-季/半年/年），等权集成作候选因子；须过 #108 after-cost 基准 + triple_gate，且 turnover 受 #80/#88 上限约束。
- **Caveat**：global futures 实证、A股/股指须重验；慢模式在外样本仍可能衰减（呼应 #101），须持续重验。

#### §13.25.3 Idiosyncratic Market Effects in Global Time Series Momentum (arXiv:2611.15646)

- **关键发现**：global TSMOM 的线性因子模型在 per-market 非线性拟合下呈现**异质响应曲线**；尽管样本更小，per-market 拟合是稳健且被忽视的建模路径，可边际改善 OOS。
- **Framework mapping**：补强 **#145（含×size 交互非线性规格）/ #50（搜索 deflation）/ #38**——我们的 idio_vol（对基准回归残差）可升级为**个性-市场异质响应**建模；异质响应揭示因子 edge 随市场状态漂移，与 #101 alpha 寿命 / §13.25.7 非平稳异质同向；新模型须过 #93 冻结裁判 + triple_gate。
- **信号设计**：`idiosyncratic_response(curves, market)`——对每市场拟合非线性响应曲线、提取异质分量细化 idio_vol 与正交化；小样本 per-market 拟合须防过拟合（呼应 #50/#38），跨市场仅初筛。
- **Caveat**：global 市场实证；per-market 小样本过拟合风险高，须 double/分市场 holdout（#93）。

#### §13.25.4 Huge If True: Learning from the Size of the Surprise (arXiv:2611.15747)

- **关键发现**：盈余意外对价格的响应依赖未知乘数；大意外可能暗示小乘数、微小意外暗示大乘数；乘数不确定性越高，平均响应越低但近零处更陡——实验与真实盈余公告均印证（高估值不确定性股近零处响应更陡）。
- **Framework mapping**：补强 **#14（等权溢价识别）/ #89（PIT 对齐）/ #91（过门控≠edge）**——事件驱动"意外规模"因子（earnings surprise）可作候选，但须建模**乘数不确定性衰减**（高不确定性→平均响应降、近零处陡）；A股财报季密集，须按 PIT 对齐（呼应 #89）防前视，未过 triple_gate 不进打分。
- **信号设计**：`surprise_size_factor(earnings_surprise, valuation_unc)`——用盈余意外规模×估值不确定性（近零处更陡的响应函数）构建事件因子；须 PIT earnings 数据(#89) + triple_gate，且避免把"公告日异常收益"当稳定 alpha。
- **Caveat**：实验+美股实证；乘数不可观测须代理；A股须 PIT 财报数据，事件窗口须防幸存者/披露滞后偏差。

#### §13.25.5 Dynamic Scenario-Based Portfolio Optimization for Multi-Asset ETFs (arXiv:2611.16540)

- **关键发现**：30 只美股 ETF、946 时段、长仓/有限多空下，历史移动窗 vs ARMA-GARCH+Student-t copula 条件情景的组合，reward-risk 多数对比中历史更优但多重检验后无显著差异；条件情景未持续降低下行风险；**放松 target-adjustment 限制比改变情景数/种子更显著改变敞口、换手与收益**。
- **Framework mapping**：补强 **§5 仓位 / #30（单标的/行业上限）/ #39（分散化）/ Wasserstein DRO 配置 / conformal-Kelly sizing**——组合评估**交易限制与再平衡约束比收益输入选择更主导**；评估条件收益输入须同时考虑组合约束与再平衡成本，禁止仅比收益模型忽略约束（强化 #38 校准≠增长）。
- **信号设计**：`constraint_aware_eval(returns, scenarios, bounds)`——在给定 rebal 约束/换手上限下评估组合，分离"目标权重变化"与"市动后再平衡所需交易"；约束作为配置评估的一等输入，而非事后修正。
- **Caveat**：30 ETF 跨资产、2012-2026；结论依赖约束设定，A股须重验；条件情景未降风险须防过度依赖 copula 设定。

#### §13.25.6 Novel Esscher Concepts for Informational Risks (arXiv:2611.16129)

- **关键发现**：在 $(S,\mathbb{F},\tau)$ 设定下（$\mathbb{F}$ 为全部 agent 可获的**公开信息流**、$\tau$ 为不可经 $\mathbb{F}$ 观测的随机时限），提出带自由度的 Esscher 度量刻画信息风险，并用约束 BSDE 给出脆弱 claims 的 Esscher 价格界。
- **Framework mapping**：补强 **#95/#100/#124/#125（capitalflow 真实源）/ #153（信息流≠资金流）/ #91**——把 capitalflow 的本质厘定为**信息流（flow of information）**而非仅资金流向：$\mathbb{F}$ 形式化"公开信息流"，补数路线须区分"资金方向"与"信息含量"，避免把 co-movement 当作信息代理（呼应 §13.25.7）；纯概念框架、无直接 alpha。
- **信号设计**：（概念层，无新 `.py`）`information_flow_intensity(F, tau)`——以"公开信息流强度/突变频率"作为 capitalflow 信息侧候选维度；须与资金流代理(#124/#125/#143/#148)正交，未过 triple_gate 不进打分。
- **Caveat**：理论/数学金融框架、无实证；仅作概念锚定，资本缺口补数仍须走真实源。

#### §13.25.7 Price Co-movement and Price Information Diverge (arXiv:2611.16657)

- **关键发现**：北欧电力 zone 在能源危机后日 ahead 价格不再同向；co-movement 与信息含量**背离**——耦合度分裂（南/北相关 0.54-0.71 vs 0.25-0.30）但价格信息不随分裂（邻区价格仅降 MAE≤2.2%、风/光预测价值排序在各国发电系统间差异）；即"与大陆耦合"不预示当地预测价值。
- **Framework mapping**：补强 **#91（过门控≠edge）/ #39（分散化）/ #145（正交化）/ #154**——**高横截面相关性（co-movement/coupling）≠ 预测信息含量**：候选因子的高相关/耦合不得读作 edge；任何因子须过 triple_gate + 信息增量检验，禁止以"与市场/板块同涨同跌"宣称预测力（呼应 #39/#145）。
- **信号设计**：`comovement_vs_information(cov, info_content)`——对候选因子分离"共动性"与"信息增量"，仅信息增量进入打分；共动性仅作风险正则（呼应 #39/#145）。
- **Caveat**：北欧电力实证、非金融；结论为方法论护栏，跨市场须重验。

#### §13.25.8 Media Trading with Censored Auction Prices (arXiv:2611.16992) ★优先（针对 excluded capitalflow 缺口）

- **关键发现**：实时竞价中清算价仅成交时可见（未成交价**删失**），后续决策可用的信息依赖出价策略；提出 latent price + parallel exploratory 子样本（出价随机化、有上限），估计量一致且 MSE O(N⁻¹)（N=探索观测数）；并给 model-based（HJB + PINN）与 model-free（熵正则 actor-critic）两类解法。
- **Framework mapping**：直接补强 **#95 / #100 / #124 / #125（capitalflow 真实源）/ #148（PIMOT 冲击代理）/ #90（厚尾推断）**——把 capitalflow 缺口的"120 日已观测 + 480 日缺失"建模为**删失数据（censored）而非简单缺失**：以 120 日已观测窗口校准、对删失的 480 日尾部做一致插补，构建日累积资金流管道；与 #148 PIMOT 互补（冲击代理管"边际成本"、删失管道管"覆盖率/完整性"）。
- **信号设计**：`censored_flow_imputation(observed_120d, censored_tail)`——把缺失资金流当作删失、用 parallel exploratory 校准的一致估计插补尾部，输出完整日累积流；须 #90 厚尾推断 + triple_gate，未过禁止宣称解决 capitalflow 缺口（呼应 #95/#100/#124/#125/#148）。
- **Caveat**：营销竞价实证、非金融价量；删失一致性需 N 足够探索观测，A股须以"已观测窗口"为校准锚、跨期须重验。

> **本周集成小结（§13.25）**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。主题：**capitalflow 缺口双补数路线（PIMOT 价格冲击代理 + 删失拍卖补数管道）+ 新因子类（季节异象/事件驱动意外规模）+ 因子模型异质响应升级 + 组合约束感知评估 + 信息流本质厘定 + co-movement≠信息护栏**——与本周真实归因 **admitted=[] 连续第三周** 形成呼应：§13.25.7（共动≠信息）与 §13.25.3（个性异质响应）共同解释 12 因子在严格门控下集体失败（edge 随市场状态异质、高相关≠信息）；★ capitalflow 缺口推进：§13.25.1（PIMOT 价格冲击代理，SPX 期权实证、冲击随 order size 单调）把缺口锚定到"边际交易冲击=order-flow 价格化代理"，§13.25.8（删失拍卖价格一致估计 MSE O(N⁻¹)）给出"120 日观测校准 + 480 日删失尾部插补"的日累积管道方法论，二者均 A股须重验、未过 triple_gate 维持 EXCLUDED；其余：§13.25.2 全球季节异象（慢模式 net 正、等权集成 +30% Sharpe、成本感知 walk-forward）、§13.25.4 意外规模事件因子（乘数不确定性衰减）、§13.25.5 约束感知组合评估（再平衡约束比收益输入更主导）、§13.25.6 Esscher 信息流本质。新增约束 #148–#155。

### 13.26 This-Week arXiv Integration (2026-11-16 ~ 2026-11-22)

Crawled the arXiv **q-fin** recent listing (announcements 2026-11-16 → 2026-11-20, **84 IDs** incl. cross-lists); scanned all titles, read 12 abstracts, selected 8 (submitted 2026-11-13~11-19) with direct, non-speculative mapping. Opt-in / config-driven / graceful-fallback per §13.6–§13.25. **本周与真实归因 admitted=[]（连续第四周零因子跑赢沪深300）强呼应，且首次出现"单约束边界性淘汰"（amihud）**：故本周主线不是找新 alpha，而是**给"边界性淘汰"与"自动化因子挖掘"补治理机器**——§13.26.6（训练窗口选择可翻转结论 ⇒ 窗口稳健性检验）直接针对 amihud 的 `long_block_ci_lo = -0.0`；§13.26.8（EWMA-PC1 对等权基准仅高 0.24pp）为我方 `ew_ok` 硬门控提供反证式背书；§13.26.1/§13.26.2（Auto-Alpha 与 91 篇预注册审计）把"agentic 因子挖掘"置于 anytime-valid + 六行披露最小集之下；★ capitalflow 缺口推进一条**无需逐股资金流数据**的事件型路线（§13.26.4 承诺型重构的预期被动流）与一条强度置信带路线（§13.26.5 marked Hawkes LLN/FCLT）。

#### §13.26.1 Auto-Alpha: A Framework for Autonomous Factor Research (arXiv:2611.25732) ★优先（agentic 因子研究的准入纪律）

- **关键发现**：框架把"报告引导初始化"与"自驱动研究"用 test-driven 实施环连接——idea agent 提经济机制与信号构造、research agent 借回测反馈实现；准入由 **semantic audit + quantitative review + human admission** 三道把关，另设 Experience Library 沉淀研究经验。从 **120 篇研报**起建 **32 因子**初始库，再产出 **420 个实现**、净增 **62 因子**；以 **105 因子**固定快照评估：**1 日 Rank IC 中位数 0.0301**，周频 Top-300 组合 2020–2026 **年化 16.81%（计所述成本）vs CSI 1000 价格指数 1.71%**。作者自陈：结果为**回顾性**、记录的是研究流程与产物，须受控实验才能分离各组件贡献。
- **Framework mapping**：与 **§14 治理链 / #140（anytime-valid 晋升）/ #50（搜索 deflation）/ #91（过门控≠edge）** 同构——其"三审准入"与我方 triple_gate 的 G1/G2/G3 + 人工准入同层；**但其 16.81% 不可读作相对沪深300 的 alpha**：基准是 CSI 1000 价格指数（小盘、不含分红、**无等权对照**），我方 #14（等权溢价识别）与 §13.26.8 直接指出这类超额可能只是规模/等权倾斜；Rank IC 0.0301 亦仅勉强触及我方 `mean_ic>0.03` 门槛，属**弱预测力**而非强信号。交叉引用 **2611.18872**（AI 交易的相反信息效应：算法能力提升会把"公开数据分析"替代"私有观测"，价格含私有信息下降、升级收益降 44%）——为 #101 的 alpha 衰减提供**结构性机理**：当全行业都用 agentic 挖掘公开数据，公开数据类因子的边际价值被系统性稀释。
- **信号设计**：`agentic_factor_candidate_gate(idea, impl, audit)`——三审任一不过即拒：① semantic audit（机制须能写出经济因果链，禁止"IC 高但无机制"）；② quant review（Rank IC 中位数 ≥0.03 **且** t 显著、须过 #157 六行披露）；③ human admission（人工复核 trial count，**搜索策略数**而非随机种子数）。输出须携带 `search_trials / library_snapshot_hash` 供 #140 累积 e-process。
- **Caveat**：回顾性流程产物，非受控实验；105 因子快照无独立样本外段；A股须以沪深300（市值加权）+ 成分等权 + EWMA-PC1 三口径重跑，未过 triple_gate 不得入库。

#### §13.26.2 Short Windows, Unmodelled Costs, Unknown Cutoffs: A Pre-Registered Evidence Audit of 91 LLM Trading Papers (arXiv:2611.18934) ★优先（证据基率，量化我方纪律的必要性）

- **关键发现**：**在写第一行代码前**预注册 91 篇语料、10 字段编码表、分析脚本与 5 条方向性假设并纳入版本控制；每条编码须有**逐字引文**供脚本核对，另有盲编码者复核 20% 随机样本。75 篇含交易测试者中：**51% 完全不计交易成本、仅 9% 从数据中建模成本**；**中位测试窗口 12 个月、四分位窗口中 25% ≤6 个月**；在 51 篇"测试窗口不确定位于模型训练截止后"的论文中，**98% 既未在截止后测试、也未实盘、也未使用时间一致模型**；**仅 9% 报告多重性调整结果**；**仅 5 篇**同时具备成本扣除 + 泄漏控制 + trial 计数。5 条假设中 **2 条通过**（短窗口、无控制前视）、**3 条失败**：报告 trial 数的论文比预期多但多为**重复随机种子而非搜索策略数**；headline Sharpe 与窗口长度、与成本之间的预测关系在 13 篇明确给出 Sharpe 的论文中**不可检出**。附"六行报告最小集"。
- **Framework mapping**：为 **#50（搜索 deflation）/ #89（PIT）/ #105（核验声明）/ #91** 提供**审计级基率证据**；其"逐字引文 + 脚本核对 + 盲复核"三件套与我方 §16 证据契约同构，可直接移植为因子结论的取证格式；其"trial 数 ≠ 种子数"是**极重要的坑**——我方回测若以多种子重复冒充搜索次数，会系统性低估 deflation 强度。
- **信号设计**：`six_line_report()`——因子/策略结论披露**必填六项**：① 成本扣除方式（逐笔/统计/无）② 测试窗口起止与长度 ③ 训练截止日与泄漏控制 ④ 搜索策略数（非种子数）⑤ 多重性调整方法（BY/FDR/anytime-valid）⑥ 基准与等权对照。缺任一项 ⇒ 结论只能标 `EXPLORATORY`，**禁止进入因子库与实盘打分器**（呼应 #156）。
- **Caveat**：**3 条假设失败是反向自证**：不可把"多数论文不扣成本"当作"我方扣了成本"的功劳，Sharpe 与窗口/成本无可检出关系意味着**成本扣除是必要条件而非充分条件**；语料限于 LLM 交易研究，不外推到全 q-fin。

#### §13.26.3 NoLBERT-Calls: Reading Earnings Calls Without Hindsight (arXiv:2611.19849) ★优先（value/quality 重构序列的后视污染）

- **关键发现**：文本编码器通常与回测区间同代预训练，**"留出测试期并不能移除后视，因为后视藏在特征里"**。作者用仅在 **1976–1995** 年文本上预训练的 NoLBERT，适配业绩说明会且**不读 2023-12-31 之后的任何内容**；训练信号由电话会自身提供（每条分析师提问后的管理层回答）。测试覆盖 **2025-01~2026-10 全部 20,323 场会、254,575 个提问**，全部建模选择在 2024 年数据上完成。结果：把真实回答排第一的比例 **78.0%（95% 区间 77.8–78.2；随机 8.0%）vs 适配前 26.3%**；领先电话会适配的 ChronoBERT **1.0pt**、FinBERT **3.4pt**、最佳现成检索器/BM25 **18.7/19.8pt**。**2013–2026 逐年检验未发现后视溢价**（相对仅适配到 2012 的模型，发布模型在训练年并不优于未见年）。代价是算力：同一 150 分钟配方下 NoLBERT 适配效果最差，其领先来自约 **13 GPU 小时**的分阶段适配。
- **Framework mapping**：**直接命中我方面板缺陷**——§14.4 明确 `value`/`quality` 为"重构序列、非实测面板"，而若叠加任何文本特征（管理层语气、问答回避度），同代编码器即把后视注入特征；补强 **#89（PIT 对齐）/ #149（非线性规格）**；其"训练年 vs 未见年"对照给出**可执行的泄漏检验协议**（我方 #157 第③项的实证模板）。
- **信号设计**：`no_hindsight_text_factor()`——① 编码器预训练语料截止须早于回测起点 **≥10 年**（A股可用 1995–2010 中文财经语料）；② 适配集截止 = 回测起点前 **1 年**；③ 必做"训练年 vs 未见年"对照，**存在后视溢价即拒**；④ 报告适配算力（分阶段适配成本），避免把算力差当成方法差。
- **Caveat**：任务是"答案排序"代理而非收益预测；A股 1995–2010 中文财经文本可得性远弱于美股（公告文本可回溯，电话会转写几乎缺失）⇒ 短期只能用于公告类文本，且不得以"重构"身份进入 value/quality。

#### §13.26.4 Trading Before a Committed Rebalance (arXiv:2611.25762) ★优先（capitalflow 事件型代理，无需逐股资金流）

- **关键发现**：机构须完成一次组合调整，但为其备货的交易商可选择是否参与。作者在**贝叶斯执行博弈**（可选激活、瞬时冲击、统一价终局清算）中证明：均衡成本对**后验目标均值**的曲率决定信息价值；标量模型下信息对每个固定参与名单都有利，但**可选供给会在入场、满参与、以及 lognormal 激活成本的光滑内点处反转排序**；中心化标量目标下信息弱降成本（后验均值以正概率非零时严格降）；中心化高斯精度增益恒有利；**精确对称有限总体均衡**刻画信息分辨率与个体策略规模的交互；组合扩展给出固定名单排序的矩阵判据，且**一般交叉冲击下可失效**；即便各向同性执行，同等精度的"目标规模"信号与"目标构成"信号也可有**相反的执行价值**。实证用 ETF 日内价格刻画目标不确定性，**未识别激活与机构成本**。
- **Framework mapping**：我方月度调仓 top20% 本身就是一次 **committed rebalance**；**沪深300 半年度指数审议是公开承诺的重构**（名单与生效日提前公告）⇒ 由其衍生的被动流是 **PIT 可观测、无需逐股资金流数据库**的 capitalflow **事件型**代理，直接绕开 §14.4 的"免费源仅 120 交易日"硬截断；同时给出执行层硬结论：**知道"调多少"（magnitude）与知道"换什么"（composition）的执行价值可相反**，禁止假定"预测越准 ⇒ 成本越低"。补强 **#95 / #100 / #124 / #125 / #148 / #155 / #159**。
- **信号设计**：`rebalance_flow_proxy(index_review_announce, add_list, del_list, adv20)`——T-5~T+1 窗口预期被动成交额 = 跟踪规模 × 权重变动，标准化 `flow_z = expected_flow / ADV20`；**必须用公告日而非生效日（PIT）**；须过 #90 厚尾 + #161 窗口稳健 + triple_gate；A股跟踪规模不公开，只能用 ETF 份额变动 ÷ 净值反推，故仅作代理、不得宣称解决 capitalflow 缺口。
- **Caveat**：理论为主、实证仅用 ETF 日内价格刻画不确定性；A股 ETF 份额 T+1 披露 ⇒ 只能做 T-1~T+1 近似、存在 1 日滞后，且指数审议每年仅 2 次 ⇒ 样本密度极低（600 日窗口内约 4 个事件），统计功效不足，须以事件研究法（非日频 panel）单独评估。

#### §13.26.5 Stochastic Modelling of HF Crypto LOB with General Compound Marked Hawkes Process (arXiv:2611.20839)（订单流强度的置信带）

- **关键发现**：对**一般复合标记 Hawkes 过程（GCMHP）**给出 LLN 与 FCLT（随机中心化与常数中心化两种），并以 BTC 高频 LOB 数据做数值例；贡献在于 GCMHP 的极限定理与其在加密 LOB 的新应用。
- **Framework mapping**：补强 **#109 / #116 / #117（Hawkes 结构辨识）/ #133 / #135（OFI）**——我方估计订单流强度/OFI 时多为**点估计**，该文的 LLN/FCLT 允许给**泛函置信带**，把"强度上升"从肉眼判断变为区间判断，避免把噪声当信号（呼应 #90 厚尾推断、#154 共动≠信息）。
- **信号设计**：`flow_intensity_ci(events, marks)`——以 GCMHP 拟合到达强度并输出置信带；**仅当强度带上下界同号**才认方向（否则视为方向未知）；标记维度取成交额/方向/队列位置，输出供 capitalflow 代理作输入，不得直接作因子。
- **Caveat**：纯理论 + 加密货币 LOB 数值例，**无股票横截面 alpha**；A股逐笔委托须另建管道；capitalflow **维持 EXCLUDED**。

#### §13.26.6 Which Past Matters? Training History and Multi-Forecast Horizon in Equity Transformers (arXiv:2611.23126) ★优先（直接诊断本周 amihud 边界性淘汰）

- **关键发现**：固定横截面 Transformer 与特征集，交叉 4 种采样/验证策略 × 6/12/24 个月训练量共 **12 套配置**，月频 walk-forward **264 次重拟合**、8 个 5–120 分钟累计收益预测；评估期 2025-01~2026-10-20，指标为对未来**五因子残差收益**的横截面 Spearman IC。结果：**6 个月近端采样在 5–15 分钟领先；多近端配置在 20–30 分钟领先；均匀配置在 60–120 分钟领先**；**增加训练量并非一律改善**；**12 模型等权集成在 15/20/25 分钟超过任何单模型均值，但在其余 horizon 不成立**。作者明确：支持"历史选择须与预测 horizon 联合评估"，**未识别普适策略、亦未识别近端的因果收益**。
- **Framework mapping**：**直接解释本周 amihud 的"单约束边界性淘汰"**——其 `cap_ok=True`（周期 CI 下界 0.0032、p=0.009）、`ew_ok=True`（0.0018、p=0.011）、周期聚合双基准全过，**唯一失败项是 long-block bootstrap 的 CI 下界 = -0.0**（p=0.03）；该文证明**训练窗口/历史选择本身即可翻转结论**，故把 -0.0 读作"因子死亡"是过度解读，正确处置是**窗口稳健性检验 + 多窗口等权集成**。补强 **#101（alpha 寿命）/ #150 / §13.24.7**。
- **信号设计**：`window_robust_admission(factor_ret, bench_ret, windows=[250,600,1000])`——三窗口各跑 `triple_gate_admission`，须 **≥2/3 窗口 `long_block_ci_lo>0` 且同号**方准入；若仅单窗口贴边（|CI 下界| ≲ 1bp 量级）⇒ 标 **`WINDOW_FRAGILE`**、维持淘汰但进**观察名单**（非准入）；最终超额估计取多窗口**等权集成**，不取单窗口点值（呼应 §13.26.6 集成在部分 horizon 优于单模型）。
- **Caveat**：IC 对**五因子残差收益**而非绝对收益，属"增量信息"口径；分钟级 horizon 与我们的日/月频调仓不同层；结论不构成"近端采样更优"的普适主张。

#### §13.26.7 Explaining Realized Returns: Roll's R² 40 Years Later (arXiv:2611.22277)（解释力≠alpha；"流"变量解释力 <10%）

- **关键发现**：把 Roll(1988) 的 R² 重做为现代实证：常规**宏观、现金流、预期、以及"流"（flow）变量**对美国月度股票收益变动的**样本外解释力不足 10%（且常为负 R²）**，并且缺乏日频观测。改用生成式 AI 从 WSJ 市场摘要中提取"已陈述的原因"、并**过滤掉与价格相关的语言**后，可解释约 **30–40% 的日频与月频收益变动**；内容涵盖公司新闻、宏观、货币政策、情绪、地缘政治等可解释主题。
- **Framework mapping**：三条硬约束——① **"流"变量 OOS 解释力 <10%（甚至负）**：这是对"用资金流解释/预测收益"最直接的实证反驳，进一步否定合成 capitalflow 代理的过度承诺（呼应 **#153 信息流≠资金流 / #154 共动≠信息**，**维持 EXCLUDED**）；② **过滤价格相关语言**是文本因子的**循环性防线**：用含价格的文本解释价格等于自我指认，我方任何新闻/研报/复盘文本因子必须先去价格词；③ R² 提升是"**解释**"不是"**可交易**"，仍须 triple_gate。
- **信号设计**：`narrative_r2_audit()`——文本因子入模前强制：① 去除价格词表命中句（涨/跌/新高/新低/放量/缩量/突破等）；② 报告 OOS R² 与**负 R² 频次**；③ 同时报告对市值加权与等权基准（#14）。未过 ① 者结果作废，R² 再高不得进打分器。
- **Caveat**：美股 + WSJ 单语料；"原因"由生成式模型标注而非人工金标，存在标注噪声；A股财经媒体语言的情绪化/复述比例更高，过滤后信息留存率可能显著低于 30–40%。

#### §13.26.8 EWMA Principal Eigenportfolios: Market Representation and Beta-Hedging (arXiv:2611.20363) ★优先（双基准门控的第三基准与反证式背书）

- **关键发现**：EWMA-PC1 = 波动率标准化收益的指数加权二阶矩矩阵**首主成分**构造的组合；在历史上成分变动的 S&P 500 全域上，与 SPY、RSP 在统一 beta 对冲程序下、跨随机生成的多规模多权重组合比较，指标为方差削减与平均成对残差相关，推断用**配对 block bootstrap**。**50 股 Dirichlet 组合：PC1 平均方差削减 92.17%、SPY 79.03%、RSP 91.93%**；PC1 对 SPY 的优势在各配置下一致，**对 RSP 的优势更小且混合**（多股流动性倾斜组合上 RSP 更优）。作者强调须区分"提取市场成分"与"边际对冲有效性"，并凸显**基准加权方式与目标组合构成**的重要性；结果为**毛统计风险**、不含交易/融资/融券成本。
- **Framework mapping**：**直接服务 #14（等权溢价识别）**——我方 `ew_ok`（须同时对成分等权基准显著）用的正是 RSP 型对照；该文证明**等权基准是极硬对手**（RSP 方差削减 91.93%，仅比自适应 PC1 低 0.24pp）⇒ 我方坚持 `ew_ok` **不是过严，而是正确门控**；同时给出升级路径：增设 **EWMA-PC1 为第三基准**（beta 中性市场表征），专用于 amihud 这类**贴边案例**的复核——若对 PC1 亦不显著，则其超额更可能只是等权/流动性倾斜而非 alpha。补强 **#14 / #163**。
- **信号设计**：`pc1_benchmark_residual(factor_ret, ewma_pc1_ret, halflife=60)`——以 EWMA-PC1 为市场表征计算残差超额，作**第三诊断口径**（不作硬门控，避免三重门控把功效压到零）；若 `cap_ok ∧ ew_ok ∧ long_block_ci_lo≈0` 且 PC1 残差超额亦 ≤0 ⇒ 判定为 `TILT_ONLY`，移出观察名单。
- **Caveat**：毛口径、无成本；PC1 对成分数与估计窗口敏感；A股须以 HS300 成分滚动估计并做 ST/停牌处理；该文自身亦承认对 RSP 的优势"更小且混合"，故第三基准只作诊断。

> **本周集成小结（§13.26）**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。主题：**边界性淘汰的治理机器（窗口稳健性 + 第三基准诊断）+ agentic 因子挖掘的准入与披露纪律 + 后视污染可执行检验 + capitalflow 事件型/强度带双路线**——与本周真实归因 **admitted=[] 连续第四周**、且**首次出现单约束边界性淘汰（amihud：cap_ok/ew_ok/周期聚合全过，仅 long-block CI 下界=-0.0）** 精准对应：§13.26.6 证明窗口选择可翻转结论 ⇒ 新增 #161 窗口稳健性（`WINDOW_FRAGILE` 观察名单，非准入放宽）；§13.26.8 以 RSP vs PC1 仅差 0.24pp 反证 `ew_ok` 不可放宽，并给出 PC1 第三基准诊断；§13.26.1（Auto-Alpha 三审 + 105 因子库、Rank IC 0.0301、CSI1000 基准 16.81%）与 §13.26.2（91 篇预注册审计：51% 不计成本、仅 9% 建模成本、25% 窗口≤6 月、98% 未做截止后检验、仅 9% 多重性调整、5/91 三项齐全）把 agentic 挖掘置于 #140 + 六行披露（#157）之下，并交叉引用 2611.18872（AI 使价格私有信息下降、升级收益 -44%）为 #101 提供结构性衰减机理；§13.26.3（NoLBERT 78.0% vs 26.3%、2013–2026 无后视溢价）给出文本因子防后视协议（#158），直接对治 value/quality"重构序列"缺陷；★ capitalflow 推进两条**不需要 600 日逐股资金流**的路线：§13.26.4 承诺型重构（指数审议公告日 PIT + ADV 标准化，事件型代理，年 2 次样本稀疏）与 §13.26.5 标记 Hawkes 强度置信带（#160），均 A股须重验、**维持 EXCLUDED**；§13.26.7（常规流变量 OOS 解释力 <10%、常为负 R²）为"不伪造资金流代理"提供最强实证支撑。新增约束 #156–#163。


### 13.27 This-Week arXiv Integration (2026-11-23 ~ 2026-11-29)

Crawled the arXiv **q-fin** recent listing (announcements 2026-11-20 → 11-26, **93 IDs**; this-week submission window 11-23~11-26 = 73 papers) via `curl https://arxiv.org/list/q-fin/recent?show=250` (the `cat:` API query still returns 0 on this host). Read 20 `abs` abstracts, selected **8** (all opt-in / config-driven / graceful-fallback; **no speculative new `.py` code**). Theme: **窗口稳健性的诚实复核（本周 amihud 从 WINDOW_FRAGILE 边界回到准入）+ 图网络残差因子（正面候选须过治理链）+ 证据纪律（新闻后视分解 / 复杂指标无增量 / 可检测性界 / Hawkes 特征无贡献）+ capitalflow 强度带方法论与反向护栏**——与本周真实归因 `admitted=[amihud]`（连续四周空准入后首次回到准入、恰为上周 #161 标记的同一边界案例）精准对应。

#### §13.27.1 Graph-Informed Deep Factor Model for Statistical Arbitrage (arXiv:2611.34209) ★正面候选（须过治理链）

- **关键发现**：非线性单因子模型 GIDF，per-stock loading 依赖一个「去掉收益相关矩阵主特征模后仍残留的横截面依赖」的潜网络；用 Factor-Adjusted Dynamic EWMA（FADE）重建网络，signed-edge graph attention 融合公司特征与宏观变量，目标是让残差更有效分离「特质均值回归」与「横截面共动」。美股 2015-2024 日频，Avellaneda-Lee 规则下 OOS Sharpe 1.78，优于经典因子模型与 SOTA 深度方法。
- **Framework mapping**：残差因子正交化（#145）/ 共动≠信息（#154）/ 网络型资产定价（§13.27.6 MaxVar 外部信息）。
- **信号设计**：`graph_residual_factor(P, X, macro)`——先对收益相关矩阵去主模，FADE 重建动态网络，signed-edge attention 产出残差因子；A股可用行业/供应链/板块分组作外生先验。
- **Caveat**：美股实证、回顾性 Sharpe，非 A股实盘；网络重建须 PIT（避免用全样本相关矩阵，呼应 #89）；须过沪深300 市值加权 + 成分等权 + triple_gate（#140/#14/#91），**过门控前不得称 alpha**。

#### §13.27.2 The Information Content of News Embeddings (arXiv:2611.33458) ★优先（直接对治 value/quality 重构序列后视）

- **关键发现**：把新闻 embedding 按内容分解为「事件类别 / 公司身份 / 特质」、按时间分解为「历史水平 / 当前偏离」。短周期预测力主要来自事件类别，且「各事件类别新闻后的历史平均收益」简单预测反而更强；长周期预测力主要来自更早新闻中已有的公司信息。Llama-2 用三年前新闻仍预测收益，但优势集中于公司身份与历史水平，且其优势在预训练截止附近基本消失——**预训练记忆构成前视偏差**（calendar 校准证实）。
- **Framework mapping**：文本后视 #158 / 六行披露 #157 / 强基准纪律 #140。
- **信号设计**：`news_factor_component_audit(emb)`——须分解事件/身份/特质三类成分 + 做「训练年 vs 未见年」对照；编码器预训练截止须早于回测起点。
- **Caveat**：「更充分描述新闻」≠「度量新闻意外」；持续预测力不等于 alpha，须过 triple_gate；直接对治 value/quality 的「重构序列」身份缺陷（呼应 #158）。

#### §13.27.3 Do Candlestick Charts Suffice? (arXiv:2611.30584) （A股本土证据：复杂指标不增量）

- **关键发现**：A股 1707 只 2013-2025、约 336 万 stock-window 样本，编码为含 K 线 / 成交量 / 7 类手工技术指标的 multi-channel 图像。2D CNN 主分析 + logistic/1D CNN/LSTM 补充。两类核心结论：① OHLC / 成交量 / 各技术指标组单独均能产生显著高减低收益与因子调整 alpha，且 **OHLC-only 在非线性模型下通常最佳**；② **把技术指标组叠加到 OHLC 并不系统改善任何绩效指标**。
- **Framework mapping**：强基准纪律 #140 / 简单胜复杂 #88 / 方向信号怀疑论 #71。
- **信号设计**：`ohlc_baseline_gate()`——任何新增技术指标因子须先证明在 OHLC 强基线上有增量，否则拒。
- **Caveat**：为 trend/momentum 等「复杂技术指标」被淘汰提供 A股本土实证背书（本周 trend/momentum 均 `ew_tilt_only` 淘汰）；是护栏非新 alpha。

#### §13.27.4 Per-Prediction Uncertainty Is Not a Regime Detector (arXiv:2611.27992) ★优先（对治 marketbreadth 宽度择时）

- **关键发现**：证明一个**可检测性界**——在严格 concept shift 下，逐预测误差预测子的纯 score 聚合不可能优于机会（CIFAR-10-C 验证 covariate vs concept 二分 AUROC 0.955 vs 0.500；股票横截面聚合 bad-day AUROC 仅 ~0.55，尽管逐股信号有效）。建设性出路是 **Y-conditioning**：partial-horizon RankIC CUSUM（k=5，AUROC 0.796）+ matured-RankIC regime-trust 指数；rank-geometry 耦合（rho=0.616）强制离散 tail-cap 与 strategy gate。
- **Framework mapping**：方向信号怀疑论 #71 / anytime-valid #140 / 基率诚实 #14。
- **信号设计**：`regime_trust_index(rank_ic, horizon)`——须用「已实现结果条件化」的 RankIC CUSUM，禁止用逐预测不确定性直接聚合当 regime 信号；falsification + universe-readiness stop verdict 约束 allocator 声明。
- **Caveat**：验证对象是**可靠性架构非可搬运 alpha**；单一主题宇宙 N≤100、历史 walk-forward；对治 marketbreadth 宽度择时（本周 Gate1+Gate2 双失败）。

#### §13.27.5 Do Econophysics-Inspired Inputs Improve Neural Covariance Forecasting? (arXiv:2611.27616) （反向护栏：Hawkes/RMT 特征无贡献）

- **关键发现**：PINC 框架用 1 分钟 DJIA 29 成分 545 日数据做一日协方差预测，纳入 RMT 清洗相关、Tsallis尾部指数、Hawkes 强度，并可选 Fokker-Planck 风格正则。嵌套 walk-forward 11 折 + 231 OOS 日 + 多种子 + 显式泄漏控制：神经模型优于静态协方差估计（sample/Ledoit-Wolf/RMT/EVT），但**相对 HAR-RV / LSTM 基准无统计显著改善**；验证一致拒绝物理正则；**ablation 显示 RMT/Tsallis/Hawkes 特征无可测贡献**；扣成本后 Sharpe 无显著改善。
- **Framework mapping**：谱护栏 #70 / 证据纪律 #91/#140 / capitalflow 反向护栏 #162。
- **信号设计**：`feature_increment_gate(feat, baseline)`——Hawkes/RMT 等物理特征须经 ablation 证明在强基线上有增量方可入模型，默认 OFF。
- **Caveat**：对 §13.27.1 GIDF 网络先验、§13.27.7 Hawkes 强度带构成诚实约束——**不得默认这类特征有增量**；为 #162「flow 变量解释力<10%」再添一条 leak-free 实证。

#### §13.27.6 Cleaning Correlation Matrices with External Information: the Maximum Variance estimator (arXiv:2611.30843) （协方差清洗诊断）

- **关键发现**：MaxVar 估计用外部分组信息（资产类别/地区）修正相关矩阵特征向量——把leading特征向量限制为各组最大方差组合的线性组合、其余谱以单一特征值替代；是约 n 参数（非 n²/2）的因子模型，样本数小于资产数时仍 PD。47 期货 1993-2018：风险平价 Sharpe MaxVar 1.28 vs 旋转不变 1.24 vs 经验 1.17，估计窗越短优势越大。
- **Framework mapping**：谱护栏 #70 / 等权基准 #163 / 协方差收缩（§13.10/§13.11.2）。
- **信号设计**：`maxvar_cov_clean(C, groups)`——A股可用申万行业/板块分组作外部信息清洗协方差，喂风险平价/最小方差作诊断。
- **Caveat**：作风险配置诊断非 alpha；须过 #70 时序相关校准（纯理论相关矩阵迁移需谨慎）。

#### §13.27.7 Marked INAR model and the rough Hawkes–Heston limit (arXiv:2611.29565) ★capitalflow 强度带方法论（维持 EXCLUDED）

- **关键发现**：为 rough Hawkes-Heston 模型构造离散时间 Monte Carlo——基于近临界 marked INAR 过程，block FFT 在 O(N log²N) 评估激发卷积；证明即期方差/对数价格/common marked point measure 联合收敛到 rough Hawkes-Heston 极限，欧式与 Asian/障碍期权价格收敛。
- **Framework mapping**：OFI 强度置信带 #160 / 厚尾推断 #90 / marked Hawkes（§13.26.5）。
- **信号设计**：`marked_hawkes_intensity_band(events)`——强化 #160：仅当到达强度带上下界同号方可认定资金流方向，点估计不得直接读作显著。
- **Caveat**：期权定价 Monte Carlo 算法、A股逐股逐笔数据不可得、仅方法论验证；**未过 triple_gate 前 capitalflow 维持 EXCLUDED**（呼应 #95/#100/#160/#162）。

#### §13.27.8 Wasserstein Penalisation as an Endogenous Breadth Constraint (arXiv:2611.30046) （配置纪律：健壮性≠alpha）

- **关键发现**：长只做多组合中，Wasserstein 健壮均值方差的标量化的健壮化项只依赖权重向量——在单纯形上「半径只为有效广度定价」。该等价性限于该标量化（return-floored 形式与精确 robust risk-min 不成立）。推论：协方差正定**不蕴含**广度（无均值离散界/正谱下界时长只做多最优会塌缩到单资产），最小方差基准广度是不可约输入；14 个 A股面板 ex post 比较按构造精确。
- **Framework mapping**：等权广度 #163 / Wasserstein DRO 配置 / 组合约束评估 #152。
- **信号设计**：`effective_breadth_report(w)`——Wasserstein 半径只按有效持仓数解读，不得用健壮性冒充 alpha；须报最小方差基准广度。
- **Caveat**：呼应 #163「等权是硬对手」：配置层健壮化不构成收益 edge，护栏非 alpha。

> **本周集成小结（§13.27）**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。核心是**证据纪律而非新 alpha**：§13.27.1 GIDF（图网络残差、OOS Sharpe 1.78）是本周唯一正面候选，但须过三基准 + triple_gate 方可称 alpha（#140/#14/#91）；§13.27.5（RMT/Tsallis/Hawkes ablation 无贡献、物理正则被拒）/ §13.27.3（A股 OHLC-only 最佳、加指标无增量）/ §13.27.8（Wasserstein 半径只定价广度、健壮性≠alpha）共同构成「复杂≠增益」护栏；§13.27.2（新闻预测力分解 + 预训练记忆=前视）/ §13.27.4（可检测性界：纯 score 聚合不过机会、须 Y-conditioning RankIC CUSUM）直接对治本周淘汰的 value/quality 重构序列与 marketbreadth 宽度择时；★ capitalflow 维持 EXCLUDED——§13.27.7 marked INAR + Hawkes 强度带强化 #160「带同号才定方向」（仅方法论、A股逐笔不可得），§13.27.5 反向护栏禁止默认合成资金流代理有增量（呼应 #162）。与真实归因精准对应：`admitted=[amihud]`（四周空准入后首次回到准入，恰为上周 #161 标记的同一边界案例），但 #161 三窗口复核仅 1/3 确认（250 日样本不足 8 周期、600 日通过、1000 日受数据面板长度限制无法独立检验）⇒ 如实记录准入、严禁写入实盘库、门控不放宽。新增约束 #164–#171。

### 13.28 This-Week arXiv Integration (2026-11-29 ~ 2026-12-06)

#### §13.28.1 When the Benchmark Is the Decision: A Construction Audit (arXiv:2611.40781) ★本周核心护栏：等权倾斜
- **扫描**：若匹配基准用与目标规则相同的目标函数、可行集与输入，且匹配测度取该规则自身实现值，则基准即规则本身，超额收益**构造性为零**；证明只用最优性与正惩罚系数，覆盖任意匹配测度与非凸惩罚。实践逃逸靠「仅用过去信息的可实施规则」，但匹配约束常松弛；残差集中在约束绑定处，且多为风险补偿而非风险调整后增益。给出决策式审计协议：基准是否机械空洞、是否真达到宣称测度、残差哪一部分可解释。
- **Framework mapping**：**精准解释本周 trend/volume/momentum 的 `ew_tilt_only` 淘汰**——我方「沪深300 市值加权（主）+ 成分等权（对照）」正是论文所说「仅用过去信息的可实施基准」逃逸路径，但仍须报告**等权暴露约束是否绑定**：若不绑定，超额仍不可归因。强化 #14 / #163，不改 `ew_ok` 硬门控。
- **信号设计**：`benchmark_vacuity_audit(admitted_candidate)`——输出三元组 {比较是否构造性空洞, 对照基准是否达到宣称测度, 残差是否为风险补偿}；仅诊断，不产 alpha。
- **Caveat**：论文的股票面板是「可复现数值实例」而非项目实践证据；不得据此放宽任何门控（呼应 #91）。

#### §13.28.2 Settlement Observability under CFTC Section 16.03 (arXiv:2612.01108) ★capitalflow 可识别性门
- **扫描**：新增结算披露只命名事件时间/日期（条件于发生）与决定来源，**不提供**来源发布、判定、结算状态三个时间戳；识别依赖额外记录与语义绑定。以经典差分约束计算兼容区间，输出区分点、有限区间、单侧界、无界与「尚不可评估」；观测等价历史说明公开记录不必然识别账户现金可用性；并列举陈旧负观测、共享时钟误差、时间戳精度下降、证据不一致四类陷阱。
- **Framework mapping**：直击 `capitalflow` 口径缺口——任何从公开披露/事件记录构造的资金流代理，先要问「该记录是否识别了意图中的流量方向与时点」。免费源 120 交易日硬截断是样本上限；即使事件型记录 PIT 可得，方向仍可能因观测等价而不可识别。
- **信号设计**：事件型代理（指数审议生效日 / 龙虎榜席位 / 大宗交易 / ETF 申赎）须绑定 `公告/执行/结算` 三时间戳并给**区间而非点**；不可识别判 `UNEVALUABLE`，不得进入因子库。
- **Caveat**：CFTC 是美国事件合约场景，A 股须做本土映射；仅方法论门槛，未过 triple_gate 前 capitalflow 维持 EXCLUDED（#173）。

#### §13.28.3 Options Flow in Spot Crypto ETFs Does Not Predict the Weekend (arXiv:2612.02319) ★capitalflow 预指定门
- **扫描**：12 个周五信号 × 7 个周末目标、60 个周末的预指定网格中最低 p=0.011（Bonferroni 线 0.0006），方向判断 50% 正确，最低原始 p 竟属两个朴素基准；第二个事后网格呈广泛反转但去趋势后相关系数由 -0.26 缩至 -0.11；唯一亮点（20 日 bull share vs 两周 ETH 收益，Spearman -0.42）不过网格门槛（调整后 p≈0.3），被冻结为规则、自 2026-10-09 起 25 个非重叠周五后一次性判定（约两年）。
- **Framework mapping**：对 §13.18.4 / §13.19.1 / §13.21.1 等「合成/印刷资金流代理」路线施加实证约束——零售可见的打印流没有预测力，表面反转多来自趋势/regime 伪影；这正是 #162「flow 变量 OOS 解释力<10%」的微观证据。
- **信号设计**：任何 `flow_print_bull_share` 类代理须预指定网格 + Bonferroni + 双向去趋势；样本内单资产亮点只算**假设生成**，冻结判据后方可评估。
- **Caveat**：加密 ETF 与 A 股微观结构不同；不得把「无预测力」外推为所有资金流数据无价值，只否定该口径与设计（呼应 #174）。

#### §13.28.4 Testing the Premises Behind Popular Technical-Analysis Scripts under Pre-Registration (arXiv:2612.02302) ★对治 new_high 样本不足
- **扫描**：不测作者而测脚本共享的可证伪前提：全部预注册、冻结规则、无参数搜索，九道门 + 会话加权均值 vs 简单做多；8 个振荡器主张、波动压缩、5 个枢轴通道主张、232 单元单条件网格、HMM regime 系统——**无一成立**。一个上升回归通道下轨买入前提通过全部九道发现门，验证期却每会话亏 22bps；0.618 斐波那契分位被两侧邻居双向打败；压缩后行情只有普通会话一半；通道突破两侧同时回归。
- **Framework mapping**：**精准命中本周 `new_high` 形态**——基线通过、严格口径 `cap_ok/ew_ok/long_block_ci_lo` 全过，唯一失败项 `n_periods=16<20`。发现期过门不等于验证期成立；16 期不足以做验证性判定，既不能称「跑赢」也不能称「已证伪」。
- **信号设计**：`new_high` 标 `SAMPLE_INSUFFICIENT` 进观察名单；累计 ≥20 独立调仓期后重跑 `triple_gate_admission`，并强制单一冻结规则（250 日最高价比，不搜参数）+ 留出验证期方可晋升。
- **Caveat**：护栏非 alpha；不得因基线读数亮眼（net_edge=0.3012）破格准入（#175 / #91）。

#### §13.28.5 FinRegimeBench: Evaluation Protocols Change Conclusions (arXiv:2611.39172) ★对治 amihud 边界翻转
- **扫描**：在共享评估规则下比较自监督 regime 表征相对简单相关/波动特征的跨资产增益，并检验协议与市场时段敏感性：平均增益温和，但跨期不持续 ⇒ 不足以支持「普遍优于简单特征」。
- **Framework mapping**：**为 #161/#171 提供直接实证**——上周 amihud 以 `long_block_ci_lo=0.0` 边界准入但仅 1/3 窗口确认，本周 `cap_lo=-0.0004 / ew_lo=-0.0004 / long_block_ci_lo=-0.0001` 全数转负回到淘汰。协议/时段敏感性正是边界结论不稳定的根源，"数据如实采纳 + 证据纪律不放宽"双轨处理被验证正确。
- **信号设计**：`WINDOW_FRAGILE` 观察对象须**次周强制复核**；一旦符号翻转即撤销观察资格并回到淘汰，须重新累计 ≥2/3 窗口同号方可重议。
- **Caveat**：不是新因子，是观察名单的退出规则（#176）。

#### §13.28.6 QuantCortex: Auditing Financial ML Backtests (arXiv:2611.39297) ★归因会计审计
- **扫描**：把组合构造与执行/估值分离；把新配置计入执行前收益会**双向**改变表观绩效并反转策略排序；现金收益、交易成本与模型种子均影响比较；对连续日期块重采样给逐点区间。
- **Framework mapping**：我方 `net_edge = ann_gross_excess - 0.02` 是平成本近似，须核对因子组合收益自调仓**执行之后**起算、现金收益是否计入、以及种子敏感性；本周大量 `ci_lo≈-0.0000` 边界读数尤其需要审计。
- **信号设计**：`attribution_accounting_audit()` 清单——执行时点对齐 / 现金收益 / 成本模型 / 多种子块重采样区间；仅审计，不改准入结论。
- **Caveat**：论文研究的是会计假设如何塑造比较，不是新 alpha（#177）。

#### §13.28.7 Do Large Language Models Chase Trends? (arXiv:2612.04972) ★trend/momentum 机理
- **扫描**：5 个测试期前发布的 LLM 对纳斯达克100 做 32,527 次前瞻点预测与 80% 区间，scramble 检验证明无前视：41/45 单元一日预测对最新收益正载荷，而实际系数为 -0.083；34 单元误差可由该收益预测；权重半衰期中位 1.8 日且不随提示历史长度增长；80% 区间实测覆盖仅 67/60/57%；无一配置在平方误差上击败 no-change、方向准确率近随机、多空规则无风险调整后优势。
- **Framework mapping**：为 trend/momentum 的 `ew_tilt_only` 淘汰提供机理——对最新收益的外推与已实现收益反向，历史长度只稀释不延记忆；强化 #166（OHLC 强基线）与 #71（方向信号怀疑论）。
- **信号设计**：禁止 LLM 方向 overlay 在未过前瞻 no-change 基线 + 校准覆盖检验前接入；校准区间不得按教科书 ±1.28σ 直接采信。
- **Caveat**：美股指数与 A 股横截面不同，作为机理证据不作直接移植（#178）。

#### §13.28.8 Factor Loadings Are Linear in the Rank (arXiv:2612.04009) ★秩线性诊断
- **扫描**：因子组合常按特征秩线性加权（抗离群惯例）；以无形状假设的约束 PCA 测美国大盘股载荷，14 个特征中 9 个（除一个外全部最强者）对秩线性；解释为投资者排序无偏好分位。
- **Framework mapping**：支持我方 top20% 等权秩构造的稳健性；但**秩线性是横截面形状命题，不解决基准选择问题**——本周 trend/volume/momentum 正因等权倾斜失败。美股结论不可直接移植 A 股 PIT 面板。
- **信号设计**：`rank_linearity_diagnostic(factor, panel)`——对 HS300 PIT 面板做约束 PCA 估载荷形状，强非线性者拒；对 `new_high`（250 日高价比）与 `size`（-ln 流通市值）优先执行。仅诊断，非 alpha。
- **Caveat**：`size` 的历史市值本身为重构近似（见 §14.4 口径声明），在该面板上做形状诊断须标注置信度受限（#179）。

> **本周集成小结（§13.28）**：8 篇中 7 篇为护栏/审计/门槛而非新 alpha，1 篇（§13.28.8 秩线性）为结构性诊断。**与真实归因的高度对应是本周特征**：§13.28.1 基准构造审计解释 trend/volume/momentum 的 `ew_tilt_only`；§13.28.4 预注册与冻结规则解释 `new_high` 全门通过却样本不足；§13.28.5 协议/时段敏感性解释 amihud 边界准入一周后翻转（#171 实证兑现）；§13.28.7 外推-实现反向为 trend/momentum 提供机理。★ capitalflow 维持 EXCLUDED：§13.28.2 可识别性门 + §13.28.3 预指定门收敛为**准入前门槛**（不是新代理），延续 #162/#168 反向护栏，未过 triple_gate 不得称 alpha。新增约束 #172–#179。

### 13.29 This-Week arXiv Integration (2026-12-06 ~ 2026-12-13)

> **来源**：arXiv q-fin `recent`（公告 Fri 12-11 22 篇 / Thu 12-10 16 篇 / Wed 12-09 13 篇 / Tue 12-08 37 篇 / Mon 12-07 10 篇，共 98 篇）。本周归因 admitted=[]（连续第二周空准入），amihud/size 呈"基线通过但严格失败"、volume 延续等权倾斜、new_high 样本不足——据此精选 8 篇，主攻**倾斜治理 / 回测路径稳健性 / edge 与校准甄别 / capitalflow 两条新补数 / PIT 护栏 / A股会计因子**。

#### §13.29.1 GovE2E: Learning Tilt Intensity and Direction with Dual-Space Governance (arXiv:2612.12578) ★★ 本周核心：对治 ew_tilt_only
- **扫描**：端到端组合优化以决策损失训练，理应同时决定组合的"倾斜强度"（离参考权重的距离）与"倾斜方向"（超配哪些股票）；但若网络只输出收益信号、由配置层以固定缩放跨股标准化，则训练**无法直接设定二者**——封顶前倾斜强度近乎恒定、方向由信号决定。放开二者须在信号之外调权重，引出两问题：① 调整可抵消信号变化致信号尺度漂移；② 组合承担更大风格暴露（部分来自追逐训练期奖励的风格）。提出 GovE2E：方向门 + 配置残差逐股调倾斜、误差预算约束信号预测误差、罚项约束相对等权的风格暴露与主动风险。CSI300 与 S&P500 上 OOS Sharpe 显著超等权及 4 种方法（跨种子）；同强度下学习方向在 4 个市场期均优于两阶段模型（3 个显著）；误差预算把信号尺度从数倍拉回与实现收益可比；风格/主动风险罚项削弱风格追逐、在风格暴露亏钱时显著提升 Sharpe。
- **Framework mapping**：**直接命中本周 `volume`/`trend`/`momentum` 的 `ew_tilt_only`**——其"超额"来自等权倾斜而非因子 alpha（§13.28.1 已作基准构造审计，本篇给出**正向**解法：合法倾斜须显式化强度/方向并受风格罚项约束）。升级 §2 因子库（因子→组合映射层）/§5 仓位/§13.28.1。
- **信号设计**：`tilt_direction_gate(signal, ref_weights)` 把"信号标准化"与"主动倾斜"解耦；`signal_error_budget(pred, realized)` 约束信号尺度漂移；`style_active_risk_penalty(w, ew_w)` 对相对等权的风格暴露/主动风险加罚。组合层输出须同时报告 tilt 强度与方向，而非仅信号值。
- **Caveat**：CSI300 增益依赖深度端到端训练、样本外期有限；本篇解决"如何**正当**倾斜"，**不**构成"倾斜即可准入"——因子仍须过 §14 triple_gate 严格双基准门（#163 等权基准不放宽）。

#### §13.29.2 Performance as a Path: FoSR/SoFR Backtest-Path Comparison (arXiv:2612.13072) ★ 回测路径稳健性
- **扫描**：标准（或概率化）策略评估把整条回测压缩为少数标量统计，丢弃策略自身表现轨迹、以及两策略路径在给定标量/路径回归量下的协变。提出基于函数型数据分析的路径式评估：FoSR 把每窗整条相对表现曲线回归到参考自身窗内最大回撤；SoFR 把窗末表现回归到参考窗内累计收益曲线。5 年 SPY/S&P500 holdout 切 62 非重叠窗；无信息单种子随机策略对参考路径条件的反应性比模型驱动策略高 **2.4–3.0 倍**（两种回归 × 两种路径汇总统计），**端点统计完全不可见**。作者声明为方法演示，非已验证交易技巧。
- **Framework mapping**：对治 `amihud` 边界翻转与协议/时段敏感性（§13.28.5）；把"路径依赖反应性"升为 §14.2 回测审计维度，与 #177 归因会计审计并列。
- **信号设计**：`path_reactivity_test(strategy, reference, windows)`——估策略对参考回撤/累计收益路径的 FoSR/SoFR 反应系数，与无信息随机基线对比；策略反应性不高于随机基线者，其端点"超额"可能仅路径共动，不得作为技能证据。**仅审计，非 alpha**。
- **Caveat**：单市场（SPY）、62 窗、演示性质；2.4–3.0x 为示例量级，不可外推为交易结论。

#### §13.29.3 Model Edge or Model Miscalibration? Prospective Test (arXiv:2612.08019) ★★ 对治"校准≠edge"
- **扫描**：ML"打败"博彩市场的主张通常混淆"模型 edge"（与价格的分歧）与"模型自身校准误差"。Polymarket 网球、结算前实时记录 ensemble（2026-04~06，5498 观测）：市场赛前校准、ensemble 不校准；干净重建恢复校准（缺陷在 pipeline），但对 486 共享比赛排名仍劣于市场；**重校准只修尺度、不修排名**。控制当前价格后，模型仅提前一天在"订单簿未成形"市场有预测，六小时外几乎无增量。朴素回归的负 edge 系数是遗漏变量偏误；**无任何 taker 策略取得显著正 gross 收益**。核心命题：「对市场价格有 edge」不等于「价格错了」。
- **Framework mapping**：为本周 `amihud`/`size` 的 `BASELINE_PASS_STRICT_FAIL` 提供**机理**——基线门（样本内日频）通过可能只是"尺度/校准"层面的假象，严格门（长块 + 周期聚合 + 双基准排名）才检验真实 edge。升级 §14.2 归因会计、强化 #91（过门控≠edge）。
- **信号设计**：`edge_vs_miscalibration_decomp(model_signal, price, outcome)`——把与价格的分歧分解为"信息增量(edge)"与"校准误差"；控制现价后测增量预测；先确认**排名（判别力）**优于基准，否则重校准不构成 edge。
- **Caveat**：单市场/单资产类（网球 Polymarket），作方法论与护栏移植 A股须重验；"重校准不修排名"为核心警示。

#### §13.29.4 Forecasting Index Rebalancing with Private Inventories (arXiv:2612.11507) ★★ capitalflow 新补数：可预测再平衡流
- **扫描**：指数再平衡改变成分/权重，跟踪基金在公告后交易，交易者可抢跑。两交易者各知自身初始持仓、从对手订单推断其持仓；公开成分预测引导收益预期；构造两个完美贝叶斯均衡。用 MSCI 流量估计与股票收益在 15 个美国审议周期检验公告后收益预测（校准固定在训练数据），**日频预测随时间累加紧密追踪累计收益**。当价格冲击延续比例接近成本设定阈值时，当前收益预测的小误差可引起大交易调整。
- **Framework mapping**：capitalflow 缺口的**新路线——"可观测/可预测的指数再平衡流"**。相比逐股 fflow（仅回溯 120 日），再平衡流有**公开审议日历 + 可估流量**，可回溯十余年，覆盖 600 日归因窗口。补 §13.18.4/§13.19.1 等 capitalflow 序列；须过 #90 厚尾 + #27 triple_gate。
- **信号设计**：`rebalance_flow_proxy(index, review_dates, flow_est)`——按公开审议日历构造公告后预期再平衡流方向/强度，作为 capitalflow 候选；A股对应沪深300/中证500 半年度调样（6/12 月）。
- **Caveat**：MSCI 美国样本；A股调样规则与跟踪资金规模不同，须本地化标定；仍为候选，未过 triple_gate 维持 **EXCLUDED**（#183）。

#### §13.29.5 Asymmetric Information: Information Transmission Framework (arXiv:2612.16128) ★ capitalflow 微观结构代理
- **扫描**：PIN 量化"基于私有信息的交易比例"，但不给每日信息事件细节。提出信息传导框架：输入=交易日信息事件潜在状态，输出=买/卖订单数；定义两参数——各信息事件类型正确估计概率、从买卖订单数可推断的事件类型信息量。17 年 500+ 美股实证，探索趋势及与 PIN 关系；证明该法补充并扩展现有信息不对称刻画。
- **Framework mapping**：capitalflow 的**微观结构代理**——用买卖订单数（可观测价量）反推知情交易强度与信息事件类型，替代缺失的逐股资金流。衔接 §13.21.2 Hawkes 拒伪流、§13.23.2 A股 HFT 订单流代理、§13.19.1 订单流成分异质性。
- **信号设计**：`informed_trading_transmission(buy_orders, sell_orders)`——由买卖单数估"信息事件正确识别概率"与"订单→事件类型互信息"，作知情交易强度代理；须先在 A股逐笔/分钟买卖单数据验证可识别性（#173）方能作资金流代理。
- **Caveat**：美股 17 年样本；A股 T+1、涨跌停、散户型结构不同，订单数代理须本地验证；信息事件状态不可直接观测（#184，维持 EXCLUDED）。

#### §13.29.6 Look-Ahead Bias and Point-in-Time Modeling in LLM Financial Forecasting: A Survey (arXiv:2612.13003) ★ PIT 三层泄漏审计
- **扫描**：首篇系统梳理 LLM 金融应用中 look-ahead bias 检测与缓解的综述。三条研究线：PIT 语言模型、对既有非 PIT 模型的缓解、检测/度量前视效应的方法。关键贡献是**区分三类证据——信息可得性证据 / 预测使用证据 / 性能影响证据**，并综合任务相关发现、权衡时间有效性/模型能力/信息保留/算力成本。
- **Framework mapping**：直接对治 `value`/`quality`/`size` 的"重构序列、非实测面板"后视风险（§14.4 口径声明）；补强 #89（PIT 对齐）/ §13.27.2 后视审计 / §13.28.2 结算可识别性。为"重构序列"给结构化泄漏检验清单。
- **信号设计**：`pit_leakage_audit(feature, decision_time)`——按"可得性/使用/性能影响"三层核查每个特征在 decision_time 是否真实可得；静态快照型重构（如 size 用当前股本 × 价格比）须标置信度受限、**禁入实盘库**。
- **Caveat**：LLM 语境，但三层证据框架可移植到任意 PIT 面板；不提供 A股具体数据修正（#185）。

#### §13.29.7 Profitability Persistence and Accounting Information in Chinese Firms (arXiv:2612.08059) ★ 对治 quality/value（A股本土）
- **扫描**：研究中国上市公司次年 ROE 持续性。主面板 2015–2019 共 15,258 观测：LAD 下**正 ROE 显著比负 ROE 更持续**；按符号区分持续性使平均绝对预测误差降 0.517 ROE 百分点（相对线性持续）；8 个资产缩放会计比率再降 0.051（0.49%），该增量来自非负 ROE 观测、在负 ROE 观测中反转、2020 年不显著异于零。重叠公共面板亦显示"符号不对称"增益大于"额外会计信息"；一公司年近零权益分母贡献 11–15% 池化绝对误差。
- **Framework mapping**：**对治 `quality`（ROE 分位）/`value`（EP）在 A股被淘汰**——会计比率的增量预测力"适度且不均衡"、正/负盈利不对称，提示 quality 应按盈利符号分层构造，而非全局分位混算；也为 value 的 EP 亏损剔除口径提供依据。
- **信号设计**：`roe_persistence_asym(roe_panel)`——按 ROE 符号分支估持续性，负 ROE 组单独处理；`quality_sign_split` 把 quality 因子按正/负 ROE 分层，避免负 ROE 样本污染。
- **Caveat**：样本 2015–2019（+2020 检验），面板较旧；近零权益分母异常值须剔除；会计增量弱（0.49%），不构成强 alpha（#186）。

#### §13.29.8 Risk Budget Allocation: Does the Risk Metric Matter? (arXiv:2612.08778) ★ 对治 volatility/idio_vol
- **扫描**：在 STD/VaR95/99/ES95/99/EXP 下研究风险预算组合，判断关键性质依赖风险度量还是配置范式内禀。结论：① 配置稳定性是范式内禀、不依赖风险度量；② 组合构成仅边际依赖风险度量；③ 样本外，风险度量选择导致的配置差异（样本内看似显著）传导到 OOS 业绩**统计上不可区分**。
- **Framework mapping**：对治 `volatility`/`idio_vol` 被淘汰——换风险度量不改变配置层结论；提示不要指望"换风险度量"救活低波动因子；升级 §5 仓位 / §13.10 尾部闸门 / §13.16.3 ESFM（风险度量对尾部**定价**的独立价值仍成立，但那是定价维度、非配置 alpha）。
- **信号设计**：`risk_metric_invariance_test(weights_fn)`——对同一风险预算规则换 STD/VaR/ES/EXP 重算，检验 OOS 业绩是否统计可区分；不可区分则风险度量选择不构成 alpha 来源。
- **Caveat**：风险预算范式（给定风险贡献）特定；不否定风险度量对尾部事件定价的独立价值（#187）。

> **本周集成小结（§13.29）**：8 篇中 5 篇为护栏/审计/门槛（§13.29.2 路径反应性、§13.29.3 edge vs miscalibration、§13.29.6 PIT 三层审计、§13.29.8 风险度量不变性、§13.29.7 会计符号不对称），2 篇为 capitalflow 补数候选（§13.29.4 再平衡流、§13.29.5 买卖单信息传导），1 篇为正向方法（§13.29.1 GovE2E 倾斜治理）。**与本周归因高度对应**：§13.29.1 解释 `volume` 的 `ew_tilt_only` 并给正当倾斜解法；§13.29.3 为 `amihud`/`size` 的 `BASELINE_PASS_STRICT_FAIL` 提供"基线通过=尺度/校准假象、严格门才验真实 edge"机理；§13.29.2 解释协议敏感下的边界翻转；§13.29.6/§13.29.7 分别对治 value/quality/size 的重构序列与 A股符号不对称；§13.29.8 支撑 volatility/idio_vol 淘汰。★ capitalflow 维持 EXCLUDED：§13.29.4/§13.29.5 为两条新候选（均未过 triple_gate，仅门槛非 alpha）。新增约束 #180–#187。


### §13.30 This-Week arXiv Integration (2026-12-14 ~ 2026-12-20)

> **来源**：arXiv q-fin `recent`（公告 Fri 12-18 15 篇 / Thu 12-17 16 篇 / Wed 12-16 26 篇 / Tue 12-15 36 篇 / Mon 12-14 22 篇，共 115 篇）。本周归因 admitted=[volume]（volume 从 `ew_tilt_only` 回到严格双基准全过的真实准入），amihud/size 由「基线通过严格失败」进一步转为基线也不显著，new_high 维持 16 期样本不足——据此精选 8 篇，主攻**评价选择制造的假 edge / 预测排名≠税后表现 / 可解释因子与基准前视 / capitalflow 订单流补数 / A股尖峰持续性**。

#### §13.30.1 Evaluation Choices Account for the Reported Edge of an LLM Trading Pipeline (arXiv:2612.17389) ★★ 本周核心护栏：基线通过≠edge
- **扫描**：重实现 Trading-R1 于美股大盘 2015–2026，固定 predictor 逐项改动三种评价选择（label / 聚合协议 / 股票池）。平滑 label 为动量基线 IC 贡献 +0.202（配对 95% 区间 [+0.165,+0.238]）；剩余部分 pooled 区间 [-0.007,+0.134] 宽到含 9 个重打分臂中除 2 个以外全部；point-in-time 横截面使 Sharpe 降 0.99（在 97.8% 成分有价的子期降 0.66，非缺名造成）；三项校正 + 尊重财报公开时点的执行处理下，无可重打分信号双边显著，最强 post-earnings drift 单边 bootstrap p=0.029。
- **Framework mapping**：直接命中本周 §14.4 的「基线门通过≠准入」——我方 triple_gate 的严格门（长块 bootstrap + 周期聚合 + 双基准）正是对治「平滑 label / 非 PIT 横截面 / 聚合选择」制造假 edge 的工程化。支撑 volume 严格双基准全过才准入、amihud/size 基线 ci_lo≈0 转负即淘汰；补强 #89（PIT 对齐）/ #182（edge vs miscalibration）/ #91（过门控≠edge）。
- **Caveat**：护栏（评价审计），非新 alpha；我方因子收益已是模拟组合日收益、已扣成本，仍须报 label/聚合/池三选择敏感性。

#### §13.30.2 PEG-Bench: Auditing Predictive Rankings Against Post-Cost Performance (arXiv:2612.23048) ★ 预测排名≠税后表现
- **扫描**：预测排行榜按预测表现排序，但成本决策的模型选择还取决于预测如何变行动。协议固定预测、比较排名与 post-cost 代理表现并评估 action mapping。90 天加密 LOB 两资产两场所，60/15/15 时序切分、3 预测 horizon、2 采样视图。LightGBM 六种设置全领先预测比较；3bps 下四种设置最优 active 方法改变（两视图各二），两个不变设置分数为负；三个正领先估计的日级 95% 区间跨零；验证选择的阈值+平滑大幅降 LightGBM 换手但 post-cost 代理分仍负。
- **Framework mapping**：支撑 `net_cost_rate=0.02` 的必要性——预测排名（IC/RankIC）与 post-cost 表现可脱钩，3bps 即可翻转最优方法；正估计区间跨零对应我方「ci_lo≤0 即淘汰」。补强 #27（三闸门 Gate2）/ #182 / #91。
- **Caveat**：护栏；分数是暴露前视收益标签的代理、非组合收益序列，我方仍以模拟组合净超额为准。

#### §13.30.3 LEXICON: Making Factors Talk with Language-Grounded Anchors in Stock Return Prediction (arXiv:2612.23417) ★★ 正面候选：可解释因子
- **扫描**：可解释因子模型，预测与解释共享一条计算路径：(i) 冻结的原子金融概念锚字典（自然语言命题绑定预测时可得的市场状态，冻结 LM 嵌入）；(ii) 由观测状态 grounding 的时序-横截面编码器；(iii) balanced Optimal Transport 组合锚成因子。每个因子组合定义其金融含义并给出个股权重；系统分精确分解为因子/锚级贡献，另报有界特质 alpha。CSI300 / S&P500 上 RankIC 0.0773 / 0.0128（11 基线最高），gross 年化收益与 Sharpe 双市场最高。
- **Framework mapping**：正面候选——为 value/quality「重构序列、非实测面板」提供**可解释 + PIT 锚定**升级路径（锚绑定「预测时可得状态」，天然满足 #89）；系统分可精确分解支撑归因会计审计 #177。CSI300 实证与我方基准一致，须过 #27/#14 双基准 + triple_gate 方可称 alpha（#91）。
- **Caveat**：CSI300 RankIC 0.0773 为预测排名指标、非净超额；锚字典 + balanced OT 为新增可配置组件，默认关闭、须本地化重验。

#### §13.30.4 RRST: Recurrent Relational Stock Transformer for Cross-Sectional Stock Ranking (arXiv:2612.17441) ★★ 正面候选 + 基准前视护栏
- **扫描**：横截面选股排序，公共基准以两法评判（全池分数-收益相关 + 顶部少数股票收益）。单一循环 cell 逐日步进，每股两状态：stock state（per-channel retention 跨时间尺度，近日记占优同时保留长记忆）+ relation state（潜因子载荷，辅助损失解释次日横截面，供打分层作 risk exposure）。一个 score 同时服务两类指标。NASDAQ/NYSE 上 24 方法中累计收益与 Sharpe 最高（SR 4.48/7.02 vs 已发表最佳 2.32/2.35），超参数全由验证规则选；ablation 定位顶部增益来自 relation state 作 exposure。并**证明基准按全序列最大值归一化编码了未来**。
- **Framework mapping**：正面候选 + 关键护栏——「基准价格归一化编码未来」直接印证 #89 PIT 对齐，须审计我方等权对照基准构造是否有同类前视（呼应 #172 构造空洞审计）；relation state 作 risk exposure 支撑「倾斜强度/方向显式化」#180。CSI300 未直接验证，须本地化 + 治理链。
- **Caveat**：NASDAQ/NYSE 结果，A股须重验；SR 4.48/7.02 依赖其特定基准与归一化，暴露前视后不可直接比较（#91/#165）。

#### §13.30.5 RelaLOB: Probabilistic mid-price forecasting with relative order book representations (arXiv:2612.21695) ★ capitalflow 补数：A股相对订单簿
- **扫描**：概率中价预测指导流动性提供，但价格尺度/深度/静态报价率差异致跨股校准困难；既有流程或泄漏单位失配、或自适应缩放塌缩价差，模型把坐标与双边历史纠缠。RelaLOB 以相对坐标配窗口注意力 + 买卖分支分离二者。上海六面板上对照消融与分数分解显示 RelaLOB 主要靠校准 movement activity 胜过 z-score 与单基准；depth shares 在静态报价仍有信息，branch 增益偏向训练股与安静时段（33 天）。NASDAQ 两 regime 对照：静态一 tick 簿利线性 logit，宽价差慢时钟下 RelaLOB 只校准 activity。结论：预测器须匹配复杂度到报价动态、分离 movement 与 direction、相对输入用于风险监控。
- **Framework mapping**：capitalflow 补数候选（A股本土）——上海六面板的相对订单簿表示给出**无需逐股资金流数据库**的流动性与方向代理，且明确「movement vs direction 分离」；可作 §13.18.4 流动性感知合成资金流代理的订单簿化升级。须过 #89 PIT / #90 厚尾推断 / #27 triple_gate，未过维持 EXCLUDED。
- **Caveat**：方法论 + 面板实证，非现成 alpha；33 天样本、branch 增益偏训练股，须本土化长样本重验。

#### §13.30.6 The Missing Response Rule: How AI Informed Traders Misjudge Their Own Price Impact (arXiv:2612.19340) ★ capitalflow 机制：价格冲击反身性
- **扫描**：知情交易者须理解自身订单如何移价才赚信息租金。Kyle(1985) 中冲击因做市商把订单流当信号而存在。把推理 LM 置入 insider 角色，拆分三步：识别做市商从订单推断、计算隐含价格冲击、据此选最优订单。给定冲击系数，模型精确解四轮问题或打精确 myopic 规则；只告知「贝叶斯做市商按订单流定价」，模型预测自身订单不移价、1/5~1/3 订单超其优势 5 倍。五个预注册实验中，一句描述「做市商预期知情订单如何随价值变化」即恢复预测冲击并消除多数极端订单；声明定价规则固定无效；给定数值信念模型算精确冲击并 best-response。失败在第一步。
- **Framework mapping**：capitalflow 机制护栏 + 补数启示——订单流→价格冲击的传导依赖「做市商是否从订单推断」，naive 资金流代理（把成交额/量直接当方向信号）会像 LLM 一样误判自身冲击。支撑 §13.18.4/§13.25.1 合成资金流代理须显式建模冲击反身性；预注册实验设计为 #173 可识别性门提供模板。须本土化 + 治理链，维持 EXCLUDED。
- **Caveat**：实验在推理 LM + Kyle 市场，非 A股因子；机理护栏非新 alpha。

#### §13.30.7 PAR-FM: Passive-Action Residual Flow Matching for Agent-Responsive Limit Order Book Simulation (arXiv:2612.19711) ★ capitalflow 补数：被动/动作分解
- **扫描**：LOB 模拟器在 no-action 动力学标定后须支持新订单规模。PAR-FM 从同一市场历史与初始噪声生成随机 no-action 轨迹 + 依赖动作的偏差；action gate 允许只更新响应模型而被动生成器固定。ABIDES 中适配预训练模型到四个未见市价单规模，128 适配上下文下仅更新 PAR-FM adapter 得新动作 MAE 0.4788 且 no-action drift=0；联合条件流全更新误差更低 0.4707 但 drift=0.3236。三适配预算下 PAR-FM 自降误差 10.7–13.7%。
- **Framework mapping**：capitalflow 补数方法论——「被动流/动作响应分解 + action gate 保持 no-action 基线不变」为从量价序列合成资金流提供**可识别性结构**：先固定 passive 基线（市场固有成交），再叠加动作依赖偏差（主动流），与 #173 可识别性门同向。须 A股 LOB 数据本土化 + 过 #90/#27，未过维持 EXCLUDED。
- **Caveat**：ABIDES 模拟 + FI-2010 诊断，公开数据诊断仅在规定约束下的行为、非实盘 alpha；adapter 更新非免费，须报 drift。

#### §13.30.8 Are Extreme Price Spikes Recurrent? Raw Persistence and Characteristic-Based Explanations in Low-Priced Chinese A-Shares (arXiv:2612.19063) ★ 对治 new_high
- **扫描**：检验低价 A股已完成 spike-and-reversal 者是否更易再 spike。2010-01~2026-08、5485 代码、22,192,310 日观测，构造 1,667,645 合格股票日的 PIT 面板。spike=20 日调价涨≥30%；完成的 Spike-Revert 另需 60 日内回撤 70%。原始面板中未来 60 日再 spike 概率从 0 次历史 17.79% 升至 1/2/≥3 次的 19.61%/20.97%/22.49%；预指定 at-least-one vs zero 差 2.81pp（股票聚类 bootstrap 95% [1.86,3.78]）；原始梯度在替代事件定义与 20 日周期面板下存活，但在 PIT 价格/市值/流通市值/换手控制后消失、加入价格基准与日历/行业效应后转负；时序判别 modest（AUC≈0.55）。
- **Framework mapping**：直接对治 `new_high`（本周仍 16 期样本不足、基线 ci_lo≈0）——A股新高/尖峰动量的「原始持续性」经 PIT 与规模/流动性/行业控制后消失甚至转负，说明其表面梯度是风格暴露而非因子 alpha；支撑 #175 SAMPLE_INSUFFICIENT 维持、不因原始 gradient 破格准入，并呼应 #14 等权倾斜识别 / #180 风格罚项。
- **Caveat**：护栏（A股实证）——非新 alpha；结论是「边界条件性」而非「永久证伪」，new_high 累计 ≥20 期后仍须冻结规则重跑。

> **本周集成小结（§13.30）**：8 篇中 3 篇为护栏/审计（§13.30.1 评价选择造 edge、§13.30.2 预测排名≠税后、§13.30.8 A股尖峰持续性经控制消失），2 篇为正面候选（§13.30.3 LEXICON 可解释因子、§13.30.4 RRST 关系状态+基准前视），3 篇为 capitalflow 补数/机制（§13.30.5 RelaLOB A股 LOB、§13.30.6 价格冲击反身性、§13.30.7 PAR-FM 被动/动作分解）。**与本周归因高度对应**：★ 本周头条是 `volume` 从 `ew_tilt_only` 回到**严格双基准全过 + 长块 CI 下界 0.0003>0 的真实准入**（cap_lo=0.005/p=0.004、ew_lo=0.0026/p=0.007、`ew_tilt_only=false`），§13.30.1/§13.30.2 恰好给出「为何须严格门、为何基线读数为假」的机理；§13.30.8 直接支撑 new_high 维持 SAMPLE_INSUFFICIENT、amihud/size 本周基线 ci_lo 转负即淘汰；§13.30.4「基准归一化编码未来」提示审计我方等权对照的前视。★ capitalflow 维持 EXCLUDED：§13.30.5/§13.30.6/§13.30.7 为三条新候选/方法论（均未过 triple_gate，非 alpha）。新增约束 #188–#195。


### §13.31 This-Week arXiv Integration (2026-12-21 ~ 2026-12-25)

> **来源**：arXiv q-fin `recent?show=250`（公告 Mon 12-21 22 篇 / Tue 12-22 39 篇 / Wed 12-23 23 篇 / Thu 12-24 15 篇 / Fri 12-25 19 篇，共 118 篇）。本周真实归因 **admitted=[amihud]、retired=12（含 capitalflow）、excluded={}（口径缺口清零）**；`capitalflow` 已由新浪 MoneyFlow 逐股历史补齐 600 日窗口，淘汰原因不再是数据缺口而是 `ew_tilt_only`（等权基准不显著）；`volume` 一周内从准入翻回淘汰；`amihud` 600 日严格通过但 250 日窗口失败 ⇒ 仅 1/3 确认、`WINDOW_FRAGILE` 延续。据此精选 8 篇，主攻**真实流数据的口径分离 / 等权倾斜识别 / 规格范围与窗口稳健性 / 非平稳自适应判据 / PIT 结构性时间锁**。

#### §13.31.1 APS: Multi-Resolution Neural and Linear Price-Path Signals Beyond Momentum (arXiv:2612.31420) ★★ 正面候选
- **扫描**：仅用历史价量构造横截面排序信号——APS-Linear（69 个月频价格路径特征、正则线性）与 APS-MRCR（60 日序列 + 股票-市场共动双编码器 + 月频分支，不确定性感知门控）。501 只美股大盘 2017-01~2026-06，预指定 APS-MRCR 对次月收益 rank IC 0.032 vs 线性 0.014（翻倍以上）；控制 APS-Linear/动量/短期反转/size 后，Fama-MacBeth 系数在全部 6 个评估窗、市值加权与等权下均正且显著（t=2.0~3.6）；48 个组合类别中固定权重组合优于线性与动量。作者自陈「**等权组合效应更强与更小市值暴露一致**」。
- **Framework mapping**：§2 因子库 / #166 OHLC 强基线 / #14 双基准 / #180 倾斜显式化 / #172 基准构造空洞审计。
- **信号设计**（opt-in 默认 OFF）：`multi_resolution_path_signal(price_path, volume, co_mov)` 日频分辨率分支 + 月频线性分支 + 不确定性门控；**准入须在沪深300 市值加权 + 成分等权双基准下同时过 `triple_gate_admission`，并报告 size/等权暴露约束是否绑定**；先过 OHLC-only 强基线增量门（#166）。
- **Caveat**：美股大盘、预测性非因果、rank IC 0.032 属弱预测力；v1 日期 2026-11-01、本周公告；未过治理链不得称 alpha（#91）。

#### §13.31.2 Periodic Performance Evaluation, Rebalancing Costs, and Fund Risk Taking (arXiv:2612.39081) ★ 窗口与继承权重机理
- **扫描**：无限期组合选择含非凹周期奖励、组合边界、超线性再平衡成本、业绩触发清算与自愿退出；期末权重被下一评价期继承 ⇒ 延续值是继承权重函数而非标量。相同业绩的经理可因继承权重不同而作相反决策；再平衡成本在跑输时抑制风险转移，权重继承在跑赢时把目标暴露拉向下一期起始权重，甚至逆转更高业绩门槛的效应。
- **Framework mapping**：#161 窗口稳健性 / #98 成本敏感窗口 / #177 归因会计审计 / §14.4 边界解读。
- **信号设计**（护栏，opt-in 推荐 ON）：`evaluation_horizon_audit(window, rebal, inherited_weight)`——因子在 250/600/1000 日窗口结论翻转时，显式报告「窗口边界继承权重 + 再平衡成本」两个混淆源，不得把单窗口边界读数解读为因子死亡或新生。
- **Caveat**：理论（约束 viscosity 特征），非 A股实证；只作审计，不改准入结论。

#### §13.31.3 Replications and Specification Range Analyses with Selectively Blinded AI Agents (arXiv:2612.38654) ★★ 规格范围护栏
- **扫描**：166 项社科研究用 AI agent 盲法复现，5% 水平下已发表 92% 显著、Neutral 68%、Pro 96%；Contra 推翻几乎所有已发表显著性，约 1/5 产生反向显著；Pro–Contra 规格范围随样本量增大；提供原文会把估计拉向已发表值；独立盲评将 Neutral 排在已发表之上。
- **Framework mapping**：#50 搜索 deflation / #157 六行披露最小集 / #140 anytime-valid / #91 过门控≠edge / #93 冻结裁判。
- **信号设计**（护栏，强制）：`specification_range_report(factor, search_trials)`——因子准入须报告 **Neutral / Pro / Contra 三向规格范围**（合理窗口、基准、成本），只报最优单规格判 `EXPLORATORY`；搜索策略数（非种子数）入账；读过历史结论的 agent 不得独立评判该因子。
- **Caveat**：社科语料，非金融资产；披露锚定 + 规格范围机制对量化研究普适。

#### §13.31.4 Kernel Conditional Factor Models (arXiv:2612.39817) ★ 非线性条件载荷
- **扫描**：将 IPCA 的线性载荷推广为 RKHS 核函数，联合学习载荷、因子与因子数，凸问题 + trace norm 罚 + representer theorem；非线性模拟中拟合收益距无噪收益的均方距离比 IPCA 近最多 4.4 倍，并给出 ≤ O(n^(-1/2)) 的收敛界。
- **Framework mapping**：#141 PanelGP 条件载荷 / #145 S-LASSO 非线性交互 / §2 因子库。
- **信号设计**（opt-in 默认 OFF）：`kernel_conditional_loadings(characteristics, returns)`——对 value/quality/size 重构序列用核条件载荷替代固定线性载荷，因子数由 trace norm 自动选择；产出须过 #93 冻结裁判 + #108 after-cost 基准 + triple_gate，且用 #89/#185 PIT 审计防重构成分泄漏。
- **Caveat**：理论+模拟为主，拟合距离非组合净超额；A股须重验。

#### §13.31.5 Online Queue-Position Estimation from Level-2 Order Books Using Level-3 Supervision (arXiv:2612.36065) ★ capitalflow 口径分离
- **扫描**：用 L3 真值监督 L2 在线估计（DAgger，O(1)/事件、亚微秒），**单一 L2 可观测信号——撤单量与近期同档挂单量匹配以识别瞬时单（fleeting orders）**——贡献主要精度增益；按队列位置影响 `d/(Q-s)` 加权损失后，71 只美股 + ES 期货中位队列位置误差由 6.57%（最佳固定规则）降至 2.98%，内部撤单 Brier 0.0550；L10 固定深度截断在日内振幅超可见深度时制造伪非 FIFO 成交，快照合并（1–100ms）削弱量匹配精度。
- **Framework mapping**：**本周 capitalflow 口径重点**——真实逐股资金流已就位（新浪全单 netamount），淘汰原因是 `ew_tilt_only` 而非「无流数据」；故补数/替代口径目标从「造合成流」升级为「**流的微观结构质量过滤与等权倾斜剥离**」；补强 #95/#100/#109/#116–#118/#124–#125/#133/#135/#173/#180/#193/#194。
- **信号设计**（opt-in 默认 OFF）：`flow_quality_filter(netamount, l2_queue, trades)`——① 撤单量↔近期挂单量匹配识别 fleeting orders，剔除伪流动性净额噪声；② `d/(Q-s)` 影响加权估计真实队列位置，替代固定队列比例启发式；③ 与原始 `netamount` 做正交化归因（#43），绑定「市值加权 vs 成分等权」双基准（#14/#180）确认剔除后是否仍 `ew_tilt_only`；④ L10 截断/快照合并须报灵敏度。
- **Caveat**：美股 L2/L3 + CME，A股 L2 逐笔撤单标签不可得，须分钟 bar 近似并本地验证可识别性（#173）；过滤后仍须过 #90 厚尾推断 + triple_gate，**不得宣称已解决 capitalflow 准入**，当前真实结论为 RETIRED（ew_tilt_only）。

#### §13.31.6 Building AI Agents for Nonstationary Environments in Finance and Beyond (arXiv:2612.30728) ★ #101/#146 机理
- **扫描**：非平稳下「是否快速更新」取决于变化是**只改变各行动收益**还是**改变最优行动本身**。随机性漂移但最优路线不变的迷宫中，长历史平均者犯错最少；标普500 跟踪基金 8.5 年日频中最佳决策确实变化，谨慎学习者亏钱、仅持续适应者正收益；紧凑矩阵分解 + 跨日一致性 + 偏离度方法约 +22% 且回撤最小，但**仍低于简单买入持有**。
- **Framework mapping**：#101 alpha 经济寿命 / #146 非平稳 rank reversal 三分解 / #161/#176 窗口稳健性 / #32 shadow-before-swap。
- **信号设计**（护栏）：`action_reversal_test(factor, windows)`——窗口读数翻转时先判「变化是否逆转最优行动」：仅 payoff 漂移 ⇒ 长窗/等权集成、勿频繁换因子；最优行动逆转 ⇒ 按 #101 衰减时钟重验并过 #32 配对前瞻门才换模。**必须对比买入持有/live 强基准**。
- **Caveat**：模拟迷宫 + 单一美股基金；自适应治理判据非新 alpha。

#### §13.31.7 Point-in-Time Financial Signals from Satellite, Drone and Wearable Imagery: The EARTH Framework (arXiv:2612.37019) ★ PIT 结构性时间锁
- **扫描**：① 覆盖偏差不跨城市迁移（Street View 年龄与人口密度相关 Atlanta vs Detroit 符号相反，z=-7.38、I²=97%）；② **前视泄漏难以检出**：检出与已发表日频 OOS R²=0.0529% 同量级泄漏，单指数需约 46 年、33 个独立指数需约 1.4 年；复现基准中标准语言模型交易 agent 比 PIT 模型多损失 **18.9pp** alpha（Welch t=-9.69）；③ 双重稳健估计消除 0.08σ 选择偏差，隐私预算 ε=1 仅增 6% 估计误差（ε=0.1 增 265%）。五步 EARTH 协议：端侧提取 → 匿名聚合 → 概率样本再加权 → 仅准入预测日前训练模型的时间锁 → 哈希链日志。
- **Framework mapping**：#89 PIT 对齐 / #158 文本后视藏在特征里 / #165 预训练截止审计 / #185 三层泄漏审计 / §14.4 口径声明。
- **信号设计**（护栏，强制）：`pit_release_protocol(feature, decision_time)`——另类数据/重构序列须绑定「时间锁 + 哈希链留痕 + 覆盖偏差再加权」；**短样本无法统计检出小幅泄漏 ⇒ 以结构性时间锁替代事后检验**；`value`/`quality`/`size` 重构序列及新浪 `netamount` 全单分类口径须标注置信度边界，禁入实盘库。
- **Caveat**：卫星/无人机/可穿戴图像场景；统计功效结论对全 PIT 数据纪律普适。

#### §13.31.8 Beyond Sentiment: Common Risk Factors from Language-Model Representations (arXiv:2612.33508) ★ 正交/去伪护栏
- **扫描**：不使用历史收益，仅对上一年 LM 表征做最优传输并从重心同行图抽取 10 个 Spectral Peer Factors（100 只美股 2018–2026）：**相对标准因子无显著无条件 alpha**，但对应可识别经济轴（金融 vs 科技跟踪 HML、能源跟踪原油）；仅用 2017 年新闻固定的因子到 2025 年把留出调整 R² 提升 +5.65pp（高于随机组合地板 +2.26pp），胜过逐年更新主题与均值嵌入 PCA；滚动收益训练的情绪探针被公司身份与自身动量混淆（重叠半样本 0.248，无重叠公司纯跨公司漂移仅 0.062 且对价格复述过滤敏感），减去上一年公司身份后全面板漂移归零。
- **Framework mapping**：#43 情绪 IC 校正 / #162 解释力≠alpha / #165 文本成分分解 / #132 强基准 / #14 双基准。
- **信号设计**（护栏，opt-in 默认 OFF）：`peer_graph_factor_audit(Emb_t-1, returns)`——文本/LM 因子须先剥离「公司身份 + 自身动量」成分（前一年冻结表征作对照），并报告相对标准因子的**无条件 alpha 是否显著**；无显著 alpha 者仅作风险解释轴，不得进打分器或 sizer；价格复述句过滤按 #162 执行。
- **Caveat**：100 只美股、2018–2026；「无无条件 alpha」是对文本因子过度承诺的实证护栏，非否定全部另类表征。

> **本周集成小结（§13.31）**：8 篇全部 opt-in / config 驱动 / graceful-fallback 落位，无投机性新 `.py` 代码。主题为**真实流口径分离 + 规格范围与窗口稳健性 + 非平稳自适应判据 + PIT 结构性时间锁**，与本周真实归因精准对应：★ `capitalflow` 首次不再是 excluded 缺口（新浪 MoneyFlow 300/300 覆盖），淘汰原因是 `ew_tilt_only`，故 §13.31.5 把补数路线从「合成净流」升级为「瞬态单过滤 + 队列位置加权 + 双基准剥离等权倾斜」；★ `amihud` 600 日准入但 250 日失败（1/3 窗口），§13.31.2/§13.31.3/§13.31.6 为「窗口继承权重 + 规格范围 + 行动是否逆转」提供治理判据，维持 `WINDOW_FRAGILE`、不写入实盘库；`volume` 一周翻转由 #101/#146 解释；§13.31.1 APS 为 trend/momentum/new_high 提供日频多分辨率候选但自带「等权效应=小市值暴露」警示；§13.31.4/§13.31.7/§13.31.8 分别升级条件载荷、PIT 时间锁与文本因子去伪。新增约束 #196–#203。


## 【必须执行】关键步骤

### 选择评分框架时
- [ ] 明确告知用户两种框架的差异：6-Category（股票因子选股）vs 4-Layer（趋势萌芽/期货/衍生品）
- [ ] 当用户提到 OI、ATR 百分位、OBV、CMF、Supertrend、HMA、Donchian、否决项时，切换为 4-Layer Framework
- [ ] 当用户仅提到动量、技术指标、成交量、基本面、宏观、行业时，使用 6-Category Framework

### 实现 4 层评分框架时
- [ ] 在 `scoring_engine.py` 中实现 `calculate_4layer_score()` 方法，返回 L1-L4 各层子分数和否决项明细
- [ ] 每个 L1-L4 因子必须标准化到 0-100 后再按层权重加权
- [ ] 检查否决项条件，并从原始分中扣除（最终分 ≥ 0）
- [ ] 如果 OI 数据不可用，将 L1 的 `oi_change_rate` 替换为成交量 5 日增长率或换手率变化
- [ ] 生成信号前验证总分分布：买入/卖出阈值可基于最终得分分布或固定 70/30

### 构建文件时
- [ ] 创建 `scoring_engine.py` 并包含 `MultiFactorScorer` 类（支持 `framework="4-layer"`）
- [ ] 创建 `signal_generator.py` 并处理 4-Layer 框架的 70/30 阈值和否决项
- [ ] 创建 `config.py` 并提供 `LAYER_WEIGHTS`、`SPROUT_FACTORS`、`VETO_RULES` 配置
- [ ] 创建 `backtest.py` 并正确应用否决项扣分后的最终分数

## 【常见失误】执行失误警示

### ❌ 失误1：在股票上直接使用 OI 变化率
**后果**：A 股股票没有 OI 数据，导致计算失败或 NaN 分数
**修正**：无 OI 数据时自动回退到成交量增长率或换手率变化
**验证**：在 `config.py` 中设置 `OI_PROXY = "volume_5d_growth"` 并记录回退

### ❌ 失误2：忽略否决项的叠加
**后果**：多个否决项同时触发时可能将分数扣到负数，影响买入/卖出信号判断
**修正**：确保最终分数 `max(0, raw_score - total_penalty)`，并在输出中显示否决项明细
**验证**：打印 `score_breakdown` 包含 `veto_deductions`

### ❌ 失误3：混淆 6-Category 和 4-Layer 的权重
**后果**：6 大类的权重（25/20/15/20/10/10）与 4 层权重（55/15/15/15）混用，总分不等于 100
**修正**：在 `scoring_engine.py` 中根据 `framework` 参数选择不同的权重字典，不要同时加载两套权重
**验证**：`assert abs(sum(weights.values()) - 1.0) < 1e-6`

### ❌ 失误4：在 ADX<15 时仍给出买入信号
**后果**：趋势强度太弱，假突破频繁，回测收益差
**修正**：将 ADX<15 作为否决项，扣 20 分；最终分数通常低于买入阈值
**验证**：ADX  extreme 时，即使 L1-L4 原始分高，也应被否决

### ❌ 失误5：前高突破只看收盘价
**后果**：忽略盘中上影线，把冲高回落误判为突破
**修正**：前高突破要求收盘价 > 过去 20 日最高价 × 0.995，且当日振幅不宜过大
**验证**：结合 ATR 百分位排除异常波动

### ❌ 失误6：高费率场景下不做调整
**后果**：期货高频交易手续费侵蚀利润，回测过于乐观
**修正**：将手续费率纳入 `VETO_RULES`，并在 `simulated_broker.py` 中使用真实费率
**验证**：手续费 > 0.05% 时扣 10 分，回测中按实际费率扣除

## 【强调标记】关键约束

> ⚠️ **警告**：以下约束必须严格遵守，否则可能导致策略失效或回测失真

1. **禁止**在 4-Layer 框架中同时使用 6-Category 的权重（必须二选一）
2. **禁止**无 OI 数据时仍硬编码 OI 因子计算（必须有 proxy 回退）
3. **禁止**否决项扣分后最终分数为负数（必须 clamp 到 0）
4. **禁止**忽略 `ADX<15` 的否决项（这是框架的核心风控）
5. **禁止**将 4-Layer 框架用于无成交量或流动性的标的（如小市值 ST 股）
6. **禁止**在回测中不体现手续费、滑点、市场冲击（尤其期货）
7. **推荐**：首次使用 4-Layer 框架时，先在指数期货（如 IF、IC）上验证
8. **推荐**：将 L1-L4 各层分数和否决项明细输出到 `scores_4layer.csv`，便于调试
9. **禁止**：在波动率(波动率)维度盲目上大模型 TSFM（Moirai / TimesFM / TimeGPT 等）。arXiv:2607.05291 证明它们对 HAR 无全面碾压；应使用 Log-HAR + TTM(<1M 参数) **等权集成**，进入 Model Confidence Set 的比例（98–100%）高于任一单模型
10. **强制**：TTM 依赖 `granite-tsfm` 包，必须懒加载且仅在 `VOL_USE_TTM=True` 时启用；包缺失或加载失败时 `EnsembleVolForecaster` 必须自动回退到 Log-HAR（设置 `ttm_available=False`），不得报错中断整个评分流程
11. **禁止**：对存在序列相关的信号（收益率/波动率等）用 **IID 自助法**做不确定性量化。arXiv:2607.06690 证明 IID 自助法在依赖数据下会**严重低覆盖**（区间过窄→过度加仓）；必须使用**依赖感知**的移动块（或 sieve）自助法，`uncertainty_quantification.py` 已默认移动块
12. **强制**：`uncertainty_quantification.py` 主路径依赖 `tsbootstrap` 包，必须优雅回退——包缺失时自动切换纯 numpy 移动块实现（`backend="numpy-fallback"`），不得中断评分
13. **推荐**：将 `confidence`/`risk_scale` 作为仓位乘子（精确信号满仓、噪声信号缩仓）；用 `edge_significant`（CI 排除零）作为"信号非噪声"的风控闸门，与 4-Layer 否决项叠加使用
14. **强制**：任何"方向性准确率/涨跌预测"类 ML 信号（含 TSFM、TimesFM、LoRA 适配模型）必须通过**基率诚实显著性检验**（arXiv:2607.12248）：其命中率 CI 下界须高于市场上涨基率，否则 `risk_scale` 降至 floor；不得将"高方向准确率"直接当作可加仓信号
15. **强制**：相关性/广度类因子（市场广度、板块协同）必须使用**去噪相关矩阵**（arXiv:2607.10297）；禁止在短窗口原始相关矩阵上做板块聚类/危机判定（窗口 < 60 观察值会导致聚类不稳定）
16. **推荐**（⚠️ **已被 #31 修订，须与 #31 合并阅读**）：危机/regime 判定应加入**领先指标**——协方差矩阵特征向量旋转率（arXiv:2607.11935），在波动率爆发前提前收紧否决项与 `risk_scale`；默认用"顶层主成分载荷周度变化"代理，TVP-Kalman 为可选
17. **强制**：尾部风险/CVaR 估计必须采用**时间感知（block/diachronic）采样**（arXiv:2607.10810），与 §13.7 的"禁止 IID 自助法"规则一致；禁止用 i.i.d. 历史样本直接估计 VaR/CVaR
18. **推荐**：新闻情绪作为**低频另类数据叠加**，权重宜小（如 fundamental 桶 5%），仅作确认层/软否决，不与动量因子重复计数；加密标的可叠加 on-chain 情绪（arXiv:2607.15258）
19. **强制**：因子治理（正交化/走航/衰减/熔断/三级评估链）默认全部关闭，必须由 `config.py` 的 `ENABLE_GOVERNANCE` / `GOV_*` 显式开启；禁止为"顺手启用"将默认值改为 `True`
20. **强制**：因子分值相关性 > `GOV_CORR_THRESHOLD`(0.7) 的冗余因子必须剔除并重新归一化权重（`govern_scores`）；禁止在高冗余下直接叠加权重导致因子重复计数
21. **强制**：`CircuitBreaker` 一旦 `tripped()`，`SignalGenerator.generate_signals` **必须**返回空信号帧；禁止在信号路径中静默绕过熔断（try/except 吞掉、强制回退历史信号均属违规）
22. **强制**：评估结果落盘必须走 `atomic_write`（临时文件 + `os.replace`），模块间通信统一使用 `FactorEvaluation` 契约；禁止无契约持久化（裸写结构漂移的 dict）
23. **推荐**：因子准入/淘汰优先走三级评估链（`evaluate_factor_3level`）与走航验证（`walk_forward_validate`）；L2 经济逻辑需 `≥ 3/4` 维通过，L3 必须做 Bonferroni + BH-FDR 多重检验校正
24. **推荐**：走航验证（`GOV_WALK_FORWARD`）与衰减检验（`GOV_DECAY_TEST`）开启时，IC 一致性/衰减率不达标应触发因子剔除或降级，而非仅打印告警
25. **强制**：任何回测在被采信前必须通过 `audit_checklist()`（arXiv:2607.19453/2607.20168）：标签视界 purge + embargo、次日开盘价入场（禁止 same-close 入场）、时点宇宙（禁止全样本筛选后再切分）、预算对齐 + 族错校正后再比模型；任一项不过 → 结果标记 UNRELIABLE，禁止进入因子准入
26. **强制**：不平衡标签（极值/顶底/涨停等）分类器**禁止**只报 ROC-AUC；必须同时给出 average precision 与净费后 P&L（arXiv:2607.19453 实证 AUC 0.87–0.90 仍净亏 44%）
27. **强制**：因子准入采用三闸门合取（arXiv:2607.20093）：统计闸（多重校正后显著）× 经济闸（费后为正）× 生存闸（杠杆下破产概率达标）；三者同时通过才可全权重进入，"未显著"只可判 INCONCLUSIVE 降权，禁止当作"已验证"
28. **推荐**：概率/区间型信号源接入 Brier + Winkler 校准评分（arXiv:2607.16229，严格时间门控），以校准技能分作为 `risk_scale` 的乘子——过度自信的信号源结构性缩仓；不足 60 个已计分预测前不得启用该乘子
29. **推荐**：趋势/动量因子的回看窗口按**成本最优 span**（arXiv:2607.19497）选取而非固定 20/60/120；标的是否适合趋势跟随以低频谱质量（excess spectral mass）诊断为准，样本 < 250 时回退固定窗口
30. **推荐**：组合分散化用 TDA 拓扑距离聚类 + 保留机制滞回换仓（arXiv:2607.21170，得分差 > 10 分才换仓以控制换手），regime/广度判定仍用 §13.8.3 去噪相关——两者用途不得混用；CVaR 优化权重天然集中（arXiv:2607.16450），必须叠加单标的/单行业上限，且回测同时报告 Sharpe 型与 Rachev 型指标并在两者排名冲突时显式标记
31. **强制**（修订 #16）：危机/regime 早期预警（临界慢化族：方差、AC(1)、特征值、§13.8.4 特征向量旋转）**只对内生累积型崩塌有效**，对外生冲击型（政策/关税/突发新闻）结构性失灵（arXiv:2607.27070：7 次事件中 2 次外生冲击完全无信号）。因此：早期预警输出必须是**群体层面先验**（带类型标注的字典，非裸布尔告警），对 `risk_scale` 的影响须设上限（建议 ≤ 30%）；**禁止**把早期预警当作唯一尾部防线——`tail_risk_gate`、单标的上限、非对称波动 CVaR 必须**全时段常备**。任何临界慢化类结论必须报告扫描的分析配置数并通过 placebo/onset 检验，单一调参配置不构成证据
32. **强制**：因子/模型**替换**（非首次准入）必须走前瞻门控 `shadow_before_swap`（arXiv:2607.28577）：挑战者在服务路径外热重训，与在位者在**同一段前瞻延迟标签**上做**配对**比较，净优势超过固定 margin 才晋升；**禁止**按日历定期换模型、**禁止**凭回测 IC 更高就替换在位因子。晋升率过高说明 margin 过松（论文中 528 个挑战者仅晋升 114 个，部署变更减少 78.4%）。点预测因子用配对正当评分（方向用 Brier、分位数用 pinball）代替配对 NLL
33. **强制**：三闸门准入（#27）之前必须先过**有效样本量闸门** `effective_sample_gate`（arXiv:2607.27544）：用自相关修正 `ESS ≈ n/(1+2Σρ_k)` 计算有效独立观测数（重叠窗口与序列相关会严重虚增原始 n）。落入"信号不足区"时判定 `INSUFFICIENT_EVIDENCE`（区别于 INCONCLUSIVE：后者是"测过但未解决"，前者是"根本不可测"），此时**成绩记录不可采信**，只能退回**过程准则**——即 §14.2 的 L2 经济逻辑四维 rubric（需 ≥ 3/4）并施加硬权重上限。同理，低 ESS 的实盘业绩不得用于加杠杆或宣称能力
34. **强制**：区间型输出（`ci_low`/`ci_high`、波动率预测区间、分位数预测）在进入仓位乘子之前必须做**相干性投影** `project_coherent_intervals`（arXiv:2607.26792，KQSP：免训练、免参数、模型无关）：分位数单调、OHLC 序关系、`ci_low ≤ point ≤ ci_high`、RV 区间非负。投影**只保证相干、不保证覆盖**，必须在共形校准**之后**执行，不得替代校准；投影修正幅度须记录，幅度大说明上游预测器失准，应喂给 §13.9.3 校准乘子而非静默修复
35. **强制**：回测**禁止**假设限价单零成本成交（arXiv:2607.28323）。被动成交必须建模：成交概率随报价距中价按指数衰减 `p_fill ≈ exp(−δ/κ)`、被动冲击随距离指数衰减且非零、以概率 `1−p_fill` 的**未成交风险**必须显式入账（错过交易或事后穿价二选一，静默假设成交属前视偏差）。该项加入 `audit_checklist()`，未勾选 ⇒ 结果标记 UNRELIABLE；4-Layer 的高费率否决项须把预期被动冲击与未成交成本计入费率估计
36. **推荐**：A 股拥挤度用羊群效应指标 `herding_indicator`（arXiv:2607.27063：CSAD / LSV / Johnson SU 变换后的滚动尾部指标，三者应同向，背离视为数据质量告警）。定位为**同步压力读数**（在重大扰动期上升），**不得**宣称为领先指标；羊群高位 + 斜率衰减 + 价格相对信号隐含值过度延展 ⇒ 动量衰竭/反转风险，作为新开动量仓的**软否决**（缩 `risk_scale`），**不得**据此做空。羊群走强预示超额峰度上升，应同步抬高 `tail_risk_gate` 的 CVaR 损失预算要求
37. **推荐**：新闻情绪评分器可升级为**市场对齐**范式（arXiv:2607.28127：以已实现前瞻收益 + 非对称奖励做 RL 训练，替代静态人工标注），但——(a) 直接在目标上训练**过拟合面显著扩大**，其回测宣称（如 +220%）必须先过 `audit_checklist()`（§13.9.6）；(b) 重训后的情绪模型只能经 `shadow_before_swap`（#32）晋升；(c) 权重仍受 #18 约束（低频叠加、fundamental 桶约 5%），不得因"RL 版更强"而放大
38. **推荐**：共形 Kelly 仓位（arXiv:2608.01494）——用共形区间**宽度**（§13.7）映射分数 Kelly 乘子（宽→缩、窄→放），`kelly_fraction ≤ 0.5`，区间必须用**慢速、不加权、按标的滚动分位**（宽度稳定优于局部锐利，任何加速自适应会掉 0.7–5.3pt 年化），先过 #34 相干投影 + §13.9.3 校准再入仓；下侧覆盖被突破超历史率时**降杠杆**（非方向信号）。⚠️ 该论文自身为反面教材：200 配置 agentic 搜索开发窗 28.5% CAGR，封存 2022+ 数据并预注册后跌至 8.5%/7.0%（低于被动）——**校准成立 ≠ 增长成立**；任何配置必须封存/预注册并过 `audit_checklist()`(#25) + ESS 闸(#33) 方可采信
39. **推荐**：相关/广度/聚类**结构**优先按**因子暴露相似度**建图（MINGLE，arXiv:2608.06618）而非观测共动——暴露图更贴合经济板块、跨波动率/成本更稳；接入 §13.8.3 广度、§13.9.5 分散聚类、§13.10.1 协方差。缺因子载荷（IPO/短史）**优雅回退**去噪相关图 / CD-DFM 零样本协方差；暴露图与相关图**分歧视为数据质量告警**，#30 单标的/行业上限全时段常备
40. **强制**：回撤预算必须**区分四项度量**（最大回撤 / 最大亏损 / 最长负收益时间 / 最长恢复时间，arXiv:2608.00127），**禁止**用单一高斯回撤表（会误警）；须按策略自身偏度/峰度/波动聚集做蒙特卡洛标定。长记忆（H≠0.5）下最大回撤**深度**按 **T^(H−1/2)** 而非 √T 标度——这是**时间标度校准问题，不得当作内生新风险**（与 #11/#17 无 IID/高斯规则一致，精化 §13.10.2）；四项须分别报告，不得塌缩为单一回撤数
41. **推荐**：组合配置可用**认证型 Wasserstein 分布鲁棒**求解（arXiv:2608.07032）：一范数地度量 + 多面体约束下退化为**多项式规模 LP**，近似误差**同时**界定鲁棒值误差与近优间隙——须把该误差界作为**配置证书**记录。歧义半径由估计不确定性设定（接 ESS #33：有效样本越小半径越大）；半径过大 → 过度保守近等权，须按 `audit_checklist()` 下 OOS 调参，#30 上限常备；LP 不可行或标的数小时回退 CVaR/均值方差
42. **推荐**：模型/预测**换代或跨 run 变化**须做**预测差归因**（合作博弈，arXiv:2608.04547）：把总变化**可加、可对账**地分解到各输入（组合/宏观/模型/假设/人工调整），默认**嵌套 Shapley**（层级输入），不可行时回退 Kernel SHAP 并记录估计器。接入 `shadow_before_swap`(#32)——晋升挑战者前须报告其优势归因，优势若**全由单一波动输入驱动**则为降级标记。归因只解释变化、**不验证优劣**，仍须过三闸门(#27) + ESS 闸(#33)
43. **强制**：新闻情绪因子**禁止**以分类准确率/F1 定权或采信（arXiv:2608.04200：Mistral-7B acc 0.884，但 28 个 model-horizon 前瞻 IC 经 Newey-West + FDR 校正后**无一显著**，最大仅 0.0143）；准入须以**多重校正后仍显著的前瞻收益秩 IC** 为准（接 #27 三闸门、#25 审计）。QLoRA 仅用于**编码器适配**，未过 IC 校正前情绪权重保持 #18 小上限（fundamental 桶约 5%），只作软确认、**绝不作 sizer**；与 #37 市场对齐 RL 过拟合告警一致
44. **推荐**：横截面评分应显式建模**板块异质性**（arXiv:2608.05755：LSTM + 可学习板块嵌入 + 宏观协变量优于池化模型，信号 = 短期反转 + 行业动量）——允许**按板块条件归一化/嵌入**而非全体池化，可新增短期反转子因子（与行业动量并列，均过 #27/#33）。资金流可加**知情流持续性**读数（arXiv:2608.04373：知情度是持续的个体属性）——A 股类比为**龙虎榜席位知情度持续性**（按席位事后前瞻收益排序），仅作**小幅资金流确认**；因 T+1 延迟、席位级粗粒度、可被操纵，须经 ESS 闸(#33)，定位为**同步/短周期确认而非领先**（与 #31 一致）
45. **强制**：L4 实盘反馈必须接入**自动重校准审计**——`auto_recalibrate_watch` 触发的 challenger 只能经 `shadow_before_swap`（#32）晋升，**禁止**自动直接替换在位模型；重训触发须受 `CircuitBreaker`（#21）兜底防止抖动式反复换模（§15.2）。自动重校准产出的是候选 challenger，不是上线动作
46. **强制**：任何**在线学习 / 权重热替换**禁止**静默绕过**——必须先走 `shadow_before_swap`（#32）配对比较，净优势超 margin 才晋升，且同样过 ESS 闸（#33）与三闸门（#27）；低 ESS 下在线更新只能作流程准则降级处理（§15.3）。本条旨在防"热权重漂移"型静默绕过（SkillEvolver 关键失败模式之一），而非禁止学习

47. **推荐**：波动率集成应采用 **regime 路由门控**（arXiv:2608.12251）——regime 状态**仅**用于专家路由，禁止作为预测特征直接拼接；soft routing 优于 hard routing；无 regime 状态则退化为容量匹配 MLP，不报错。
48. **强制**：量化/低精度部署的激活校准窗口须覆盖当前市场离散度 regime（arXiv:2608.12259）——4-bit 下 abs-max 静态校准抹掉可达 62% IC，须用 percentile 校准且监控测试期离散度 vs 校准历史；超出则降级至 8-bit / weight-only 4-bit，禁止在覆盖不足时强行 4-bit 部署。
49. **推荐**：信号触发应**解耦 alpha/beta 腿并取 OR 而非 AND**（arXiv:2608.12283）——pure-alpha 与 pure-beta 独立触发通常优于两者交集；epistemic 不确定性须注入协方差收缩（呼应 §13.7），情绪编码器仅作软确认、受 #18 上限；与 #43 情绪 IC 校正一致。
50. **强制**：经大组件空间搜索得到的策略，其 in-sample 满足率须做 **deflation**（arXiv:2608.10410）——对搜索宽度、时间留痕、随机装配零模型校正；`null_p` 不显著方可采信；结果须接入 `audit_checklist()`（#25），禁止以表观信息比冒充规范满足。
51. **推荐**：系统性风险监控应分离 **inter-sectoral 失衡**（arXiv:2608.12023）——结构失衡主要源于行业间交互；新增 `intersectoral_imbalance_index`，`inter` 分量上升收紧否决项/降 `risk_scale`；无板块标签退化为全局极化，仅作监控。
52. **推荐**：市场同步/分散度除上谱 PCA 外，应补 **下谱（最小特征值）同步因子**（arXiv:2608.09641）——相关矩阵最小特征值含有效结构信息（描述+预测双验证）；标的过少退化为上谱主导因子，下谱仅辅助确认。
53. **推荐**：波动率预测应叠加 **事件日历预公告闸门**（arXiv:2608.10693）——FOMC 等预定会议前 N 日收窄 sizer、抬升 `risk_scale`；无 IV 曲面仅用日历窗口，非美股退化为通用事件闸门（财报/央行）。
54. **强制**：受限市场/指数调整的 **分类边界邻近**须作组合监控状态（arXiv:2608.12634）——ST、指数调入调出、通股通标的变动等临近边界或规则分歧时标记 `MONITOR`，**禁止**当作可交易 alpha 或 sizer；仅触发集中度/再分类监控，与 #43 准入纪律一致。

55. **推荐**：路径特征优先用**模型无关可解释**的 Itô 签名（arXiv:2608.18120）——把价格路径转为线性可交易特征，每项是自融资策略、透明可审计；优于 NN 黑箱因子（呼应 #37/#43 过拟合告警）。仅作 L2/L3 因子输入（`ENABLE_SIGNATURE_FEATURES`），路径长度 < ~20 根优雅回退原始矩特征；须过 `audit_checklist()`(#25)+ESS 闸(#33)，**禁止**替代否决项。
56. **强制**：共动结构应监控其**重构速率**（主角度均方正弦，arXiv:2608.20020）而非仅静态相关水平——速率对方差风险溢价定价（t=5.40，水平度量相关 ≤0.32）。作为 regime/风险调制（高速率 ⇒ 收紧 `risk_scale`/拓宽 CI），**禁止**作方向信号（论文三预注册零假设：无择时 alpha、无崩盘保护、下行不可分离）；需 ≥12 月滚动相关，不足则回退特征值缺口/广度变化率。
57. **推荐**：拥挤度除收益共动外应补**表征拥挤**（驱动空间重叠，arXiv:2608.18299）——谱统计量 ρ 结合 cross-impact/协方差/部署容量：ρ>0.5 ⇒ 惯例多重性/失稳区 ⇒ 收紧仓位上限；缺 cross-impact 优雅回退 CSAD/LSV(§13.10.7)。⚠️ 多重性阈值**未在数据中估计**（仅文档化 OOS 签名），只作**诊断/监控态**，不得作精确触发器，与 #43/#18 一致；配对 §13.12.5 行业间失衡。
58. **推荐**：粗糙波动率须用**跨资产 Hurst 经验基线**标定（arXiv:2608.16749）——类中位数 H： livestock 0.05 / rates·FX·农产品 0.07–0.10 / 个股 0.13 / 股指 0.20；用于 §13.8.5 尾部闸门与 §13.11.3 长记忆回撤指数 T^(H−1/2) 标度校准。H 是**regime 描述符非方向信号**；rates/FX 的隐含 H 估计失效(R²≈0)须改用已实现 H；H 不稳优雅回退 ATR/已实现波动率 z 分数。
59. **推荐**：终端 CVaR 约束产生**状态依赖非对称再配置**（arXiv:2608.20179）——不利结果后降险、有利结果后维持/临近到期可加仓，替代一刀切去风险；升级 §5 仓位 / §13.7 风险闸门 / §13.9.4 CVaR 配置 / §13.11.4 Wasserstein DRO。需**已验证的冲击分类器**，过 `audit_checklist()`(#25)；无 CVaR 预算优雅回退对称 vol-target；与 §13.11.1 诚实 OOS 告警一致。
60. **强制**：任何**另类数据/LLM 特征**上线前须过**校准可行性检查点**（arXiv:2608.20304）——拟合映射后在预设校准值上扰动特征，要求预测响应 Δ 超有意义阈值**方可**获取 holdout/付费特征；若校准权重→0 或响应平坦即判**退化**并拒绝。比 #43 更严（校验校准**传导**而非仅 IC），且**不用** holdout 结果故可作获取前闸门；本条为**负结果护栏**，落位 §14 / §13.10.4 治理检查点，非新 alpha。
61. **推荐**：微观结构压力测试可用**生成式订单流仿真**（M3，arXiv:2608.19227）——反事实 LOB 轨迹标定 `simulated_broker` 成本模型(§13.10.6)并压力测试拥挤读数(§13.13.3)；需 LOB/订单流数据(A股L2)，缺则历史压力回放；`ENABLE_MICRO_SIM` 默认关。⚠️ 生成模型须先验证轨迹复现 stylized facts(论文检查)再采信冲击估计，配对 §13.12.4 规范满足回测；是**情景生成器非方向信号**。
62. **推荐**：若启用 RL 组件，其训练稳定性应采用**自监督辅助任务自动发现**（arXiv:2608.15841，元梯度更新 cumulants+折扣）作为 meta-stabilizer，呼应 #46 范围边界（固定辅助设计跨 regime 失效）；仅当 RL 启用时适用(§15.4)，缺双网络+元梯度基础设施则回退手工辅助任务或禁用 RL；提升**稳定性/鲁棒性非必然 alpha**，晋升前过 §13.12.4 + #25。

63. **强制**：任何策略**晋升/上线前**须过 `minervascore` 后选择稳健性评级（DSR + PBO + SPA + MTR + regime 稳定性五闸合取，≥ 80 且全闸通过才发 Robustness Seal）；评分**不预测未来收益**（真实市场预注册 ρ_s = 0.013, p = 0.40），仅作审计/报告层，禁止读作"会赚钱"；与 #25 审计、§13.13.6 校准可行性一致。
64. **推荐**：增长最优配置可用**特征条件 KellyBoost**（softmax = XGBoost 组合、损失 −log(1+w·y) 精确增长目标）替代/增强 §13.11.1 共形 Kelly；必须**分数 Kelly**（≤ 0.5）且过 walk-forward(#25) + ESS(#33)，A 股特征须 point-in-time(§13.10.7)；树集成过拟合风险呼应 #37/#43。
65. **强制**：杠杆/再平衡产品稳定性监控须用**环路增益矩阵谱半径 ρ(L)**而非单产品标量增益（标量监控结构性低估系统反馈，盲区：环放大 + 传导位移）；监控须围绕 (complex × venue) 矩阵组织，ρ(L) 升高 ⇒ 收紧再平衡节奏 / 抬升冲击缓冲(§13.10.6) / 降 risk_scale；仅监控态非方向信号，与 #43/#18 一致。
66. **推荐**：均值方差求解可推广为**广义二次风险**（任意 SPD 风险矩阵 + 线性/常数项，封闭解覆盖有效前沿/切点/最大 Sharpe/最大效用）；注意广义下**切点组合 ≠ 最大 Sharpe**，目标须显式选定，不得套用经典重合；须过 #25/#33 再实盘。
67. **强制**：期权隐含崩盘信号须**按 regime 选择**：Cremers–Weinbaum IV 价差 + 风险中性偏度跨 regime 稳健（用作 §13.8.5 尾部闸门输入），**经典 smirk 系数已 regime 衰减**（2023+ 不显著）禁止装运陈旧 smirk 系数；boosted-tree 边缘仅 AI/mega-cap regime 局部（R²OOS +1.29），5 日崩盘 AUC 高波动仅 0.561（弱），作风险调制非方向信号；与 #18/#31 一致。
68. **推荐**：系统性风险监控可补**时序多重图神经网络**传染通道视图（银行基本面 + CDS + 宏观动态多重网络，边扰动剖析传导路径），作为宏观/系统风险 overlay 喂 risk_scale / regime(§13.3)；A 股需国内银行间/CDS 代理且季度低频，诊断/监控非 alpha，优雅回退 §13.12.5。
69. **强制**：超参/模型选择的目标须为**跨 regime OOS 交易表现**而非 in-sample 拟合（贝叶斯优化按三 regime 联合目标），确保信号在所有 regime 均高于随机基线才采纳；单一 regime 调参在别 regime 失效（#46 范围边界），须过 walk-forward(#25) + ESS(#33)，Hybrid 51% 收益为研究值（生存/前视风险）禁止直接照搬。
70. **强制**：任何**经验相关矩阵的谱方法**（§13.11.2 暴露图 / §13.12.6 下谱因子）须先做**时序相关校准护栏**——估计时间相关指数 γ，γ < 1/2 时体/边偏离 iid Marchenko–Pastur 参考 ⇒ 调整特征值收缩/下谱标定并标记非 iid 污染；直接落实 #16 无 IID 假设（及 #11/#17 依赖感知）。纯理论(Wigner 型)须谨慎迁移至金融相关矩阵。
71. **强制**：任何**方向性/分类信号**的评估须带**样本量核算 + bootstrap CI**（同日方向基准护栏，arXiv:2608.26106：71% 准确率但 |move| > 1% 可用样本仅 154、经济意义有限）；边缘在严格样本量核算下消失的策略判拒；与 #14 基率诚实、§13.11.6 情绪 ≠ 收益、#25/#33 一致——强化"方向信号怀疑论"纪律。


72. **推荐**：agentic 工作流须覆盖五阶段（因子挖掘→信号发现→组合构建→执行→风控），不得仅停留信号发现；按能力层级选用匹配评估工具（信号用方向 IC、组合用 OOS Sharpe、执行用冲击成本、风控用 tail 覆盖），禁止跨层错配（arXiv:2608.31041 综述：强预测≠实盘表现）；与 #25/#38/#63 一致。
73. **推荐**：组合复制权重可用**熵最小化（Fermi-Dirac）估计器**（arXiv:2609.03552），在压力下充当概率性熔断（受损资产权重自动收缩）；接入 §5 / §13.9.4 / §13.10.1，优雅回退 OLS/特征协方差；与 #21 CircuitBreaker 语义一致；须过 #25/#33 再实盘。
74. **推荐**：小盘含权宇宙协方差用**pairwise-complete + 神经 PD 收缩**（arXiv:2608.30446）——保留小盘信息（零样本接入 §13.10.1）并修复 indefinite 矩阵（§13.11.2/§13.12.6/§13.14.8 隐含 PD 假设）；有效样本长度条件化对接 ESS(#33)；优雅回退 Ledoit-Wolf；默认 OFF。
75. **推荐**：订单流长记忆指数可由异质切换阈值理论推导（arXiv:2609.02525），喂 §13.13.4 粗糙波动率 Hurst 校准与 §13.11.3 回撤标度视界；H 是 regime 描述符非方向信号(#58)；有限横截面缩短推断视界 ⇒ 接 #33 ESS；默认 OFF。
76. **推荐**：VRP 可经 IV-vs-GARCH-RV 过滤收割并去风险（arXiv:2609.01183）；作风险调制/去风险**非主 alpha**；费前+固定宇宙+初步稿 ⇒ 默认 OFF；与 #18（小权重软确认）、#67（期权隐含 regime 闸门）一致。
77. **强制**：LLM 披露 regime-条件 beta（DisclosureBeta，arXiv:2609.02900）必须过**校准可行性检查点(#60)** + 前瞻收益秩 IC 校正(#43) 方可使用；价格历史薄标的作**零样本 beta 软确认**（§13.10.1/§13.12.3），**绝不**作 sizer；理论预印本+披露噪声下界 ⇒ 权重须小(#18)；默认 OFF 待实证。
78. **强制**：任何 LLM/agentic 策略发现须做**结构化无前视 + 搜索 deflation**（arXiv:2608.27734）——(a) 注册表校验工具、特征空间按构造无前视（不冗余于统计校正）；(b) 按搜索试验次数对报告业绩 deflation，低于 agent 自身搜索驱动的阈值即拒绝；落位晋升前治理检查点，与 #25/#50/#63/#71 一致；是**护栏非 alpha**。
79. **推荐**：流动性尾部风险可用 **IlliQaR**（跳跃感知实现 Amihud 尾部分位，arXiv:2609.00943）作 §13.8.5 尾部闸门与 §13.10.6 冲击的补充读数；S&P 500 IlliQaR 作系统性领先指标，个股违例聚集 ⇒ 收紧 risk_scale/冲击缓冲/否决项；无高频退化为 ADV 代理；与 #31/#35 一致；默认 OFF。
80. **强制**：任何**观点/复盘/LLM 判断类信号源**在接入打分器或引擎前，必须运行 signal-attribution 契约（§16）——可证伪记录、独立行情源事后标签、基率诚实命中（Wilson CI vs 全市场基准）、样本 <30 不作结论、独立于动量的维度归因。CI 下界 ≤ 基率或样本不足 → 该源只能作软确认（#18 小权重），**禁止**以观点直接驱动仓位。

## §14 因子治理模块（FTS 派生的 6 项工程化能力）

> 来源：微信公众号《FTS：一套贯彻 Harness 工程规范的 AI 原生量化因子系统》。
> 实现：`scripts/factor_governance.py`，全部 **config 驱动、默认关闭**，与 §11–§13 的 arXiv 模块保持同一 opt-in 范式。
> 启用：在 `config.py` 将 `ENABLE_GOVERNANCE` / `GOV_*` 置 `True`，或在构造时传 `enable_governance=True` / `circuit_breaker=...`。

### 14.1 能力清单

| # | 能力 | 入口 | 接入的管线环节 |
|---|------|------|----------------|
| 1 | 契约先行 (TypedDict) + 原子持久化 | `FactorEvaluation` / `atomic_write` | 评估/治理结果落盘 |
| 2 | 三级评估链 L1回测 / L2经济逻辑 / L3多重检验 | `evaluate_factor_3level` | 因子准入（可编排进评分前置） |
| 3 | 走航验证 (Walk-forward) | `walk_forward_validate` | `BacktestEngine.run_walk_forward_validation` |
| 4 | 因子衰减检验 (Decay Test) | `factor_decay_test` | `BacktestEngine.run_decay_test` |
| 5 | 熔断机制 (Circuit Breaker) | `CircuitBreaker` | `SignalGenerator(circuit_breaker=...)` |
| 6 | 正交化 (Orthogonalization) | `orthogonalize_factors` / `govern_scores` | `MultiFactorScorer.calculate_scores` Step 2b |

### 14.2 关键契约与默认值

- **正交化阈值**：`GOV_CORR_THRESHOLD = 0.7`，因子分值相关性 >0.7 成对因子贪心剔除后者（保留先出现者），权重在保留因子上重新归一化。
- **走航验证**：`GOV_WALK_FORWARD` 关闭时 `run_walk_forward_validation` 直接返回 `None`（无副作用）；开启后要求滚动窗口 `mean_ic > 0.03` 且 `consistency ≥ 0.75`。
- **衰减检验**：`GOV_DECAY_WINDOW = 126`（≈6 月交易日），`GOV_DECAY_THRESHOLD = 0.30`，近期 IC 相对历史衰减 `> 30%` → 标记剔除。
- **熔断三类触发**：单日 token 超预算 2×、连续 3 代 `IC < 0.01`、失败率 `> 90%`；熔断后 `generate_signals` 必须返回空信号，不得绕过。
- **三级评估链 L2**：经济逻辑四维（theory/behavior/microstructure/institution）默认 rubric 见 `config.GOV_ECONOMIC_RUBRIC`，需 `≥ 3/4` 通过；L3 用 Bonferroni + BH-FDR 校正。
- **原子持久化**：`atomic_write` 写临时文件后 `os.replace`，中途崩溃不产生半截文件；评估结果统一走 `FactorEvaluation` 契约。

### 14.3 调用示例

```python
from scoring_engine import MultiFactorScorer
from signal_generator import SignalGenerator
from factor_governance import CircuitBreaker

scorer = MultiFactorScorer(enable_governance=True)          # 正交化去冗余
scores = scorer.calculate_scores(data, fundamentals, macro)

cb = CircuitBreaker(token_budget_daily=2_000_000)           # 自动化跑批安全网
gen = SignalGenerator(circuit_breaker=cb)
signals = gen.generate_signals(scores, realized_ic=0.05, passed=True)  # 熔断则空
```

### 14.4 真实归因记录（WQUANT 周度回灌，triple_gate 实证）

> **数据来源**：自动化「WQUANT 全因子归因（周度）」每周日 14:00 回灌 `C:\Users\Administrator\.workbuddy\skills\multi-factor-scoring\factor_attribution_latest.json`（由 `F:\workbuddy\2026-06-24-10-35-11\factor_attribution.py` 生成）。本技能**只采纳该 JSON 的 admitted/retired/excluded 作为"跑赢沪深300"的真实结论**，不凭印象宣称某因子跑赢。

- **最新窗口**：`generated_at = 2026-12-26 16:34:16`（距 2026-12-27 仅 1 天，10 天内有效；本自动化 2026-12-27 经 `factor_attribution.py --no-refresh --dry-run` 重跑复核一致，佐证 `_attr_verify_1227.txt`）；基准 `sh000300`（主）+ HS300 成分等权（对照）；窗口 `2024-07-09 ~ 2026-12-25`（600 日、25 独立期）；`net_cost_rate = 0.02`、`strict_block=21`、`strict_nboot=2000`。
- **admitted（跑赢，1 个）**：`amihud`——基线 `ci_lo=0.000119>0`、`p_gt0=0.009`、`net_edge=0.1786`、`baseline_passed=true`；严格口径 `n_periods=25`、`cap_ok=true`（cap_lo=0.0044、cap_p=0.005）、`ew_ok=true`（ew_lo=0.0040、ew_p=0.002）、`long_block_ci_lo=0.0001>0`（long_block_p=0.021）、`ew_tilt_only=false`、`passed=true`。★ 较上周（12-20 `volume` 准入、`amihud` 淘汰）互换；但**窗口稳健性仅 1/3 确认**（见下），按 #171/#176 延续 `WINDOW_FRAGILE` 观察状态、门控不放宽、**严禁写入实盘因子库**。
- **retired（淘汰，12 个）**：`trend`、`volume`、`marketbreadth`、`capitalflow`、`volatility`、`momentum`、`new_high`、`momentum_lr`、`idio_vol`、`value`、`quality`、`size`。
- **★ 本周核心形态：`capitalflow` 口径缺口清零，转为真实数据下的 `ew_tilt_only` 淘汰**——新浪 `MoneyFlow.ssl_qsfx_zjlrqs` 逐股资金流历史（免鉴权、每只 1000 交易日、覆盖 2022-11 起，300/300 只覆盖；`netamount` = 全单主动买卖净额 r0~r3 之和，非东财「主力」口径；因子=近 20 日累计净流入额/累计成交额；2024-07-16 全市场缺 1 日、rolling min_periods=15 容忍）已覆盖 600 日窗口，故 `excluded={}`。**其淘汰不是数据缺失**：基线 `ci_lo=4.49e-5>0`、`p=0.021`、`net_edge=0.1414`、`baseline_passed=true`，严格 `cap_ok=true`（cap_lo=0.0028、p=0.009）、`long_block_ci_lo=0.0001`、`ew_ok=false`（ew_lo=-0.0012、ew_p=0.048）⇒ `ew_tilt_only=true`。治理动作因此从「补数/合成代理」升级为「**真实流质量过滤 + 等权倾斜剥离**」（§13.31.5 / #200），不得再以「数据缺口」解释其淘汰，也不得用合成净流冒充已解决（#95/#172/#180）。
- **其余淘汰形态**：`volume` 上周唯一准入，本周基线 `ci_lo=-8.04e-5`、p=0.053、`long_block_ci_lo=-0.0` 完整回落淘汰（#101 经济寿命实证）；`new_high` 基线 `ci_lo=7.56e-5`、p=0.018、`cap_ok=true`、`long_block_ci_lo=0.0001`，但 `n_periods=16<20` 且 `ew_ok=false` ⇒ 维持 `SAMPLE_INSUFFICIENT`（#175）；`momentum_lr` 16 期样本不足；`idio_vol` / `volatility` Gate1+Gate2 双失败；`trend`/`marketbreadth`/`momentum`/`value`/`quality`/`size` Gate1 不显著（`size` 为重构近似、置信度受限，#185）。
- **excluded（口径缺口）：无（`{}`）**。历史资金流补数路线（§13.18.4 / §13.19.1 / §13.20.2 / §13.21.1–3 / §13.22.1–2 / §13.23.2 / §13.23.4 / §13.24.4–5 / §13.25.1 / §13.25.8 / §13.26.4–5 / §13.27.7 / §13.28.2–3 / §13.29.4–5 / §13.30.5–7 / 约束 #95/#100/#109/#116–118/#124–125/#133/#135/#143–144/#148–155/#159–160/#162/#168–169/#173–174/#183–184/#192–194）在真实源接入后**不再作为「缺口补数」主线**，其中队列位置/瞬时单过滤思路转为 §13.31.5 / #200 的**流质量与等权倾斜分离**用途。
- **治理复核**：2026-12-27 经 `factor_attribution.py --no-refresh --dry-run` 重跑全因子归因（同窗口、内部调用 `triple_gate_admission`），结果与回灌 JSON **完全吻合 12/12，一致率 100%**（admitted replay=`["amihud"]`=json；12 因子 replay 全部=False=json 淘汰判定；`未纳入: 无`=`excluded={}`），淘汰理由逐条对齐（capitalflow 唯一失败项「严格口径周期聚合对等权基准不显著」）；`factor_governance.py` 引擎冒烟 BEAT `passed=True` / LAG `passed=False`（Gate1+Gate2）。佐证 `_attr_verify_1227.txt`。
- **#161 窗口稳健性复核（2026-12-27 执行）**：250 日窗口（2025-12-16~2026-12-25，8 期）`amihud` 淘汰——基线 `ci_lo=-0.0012`、`p=0.304`、严格口径样本不足（8<20）；600 日通过；1000 日受本地 HS300 公共面板仅 600 交易日限制无法独立检验 ⇒ **1/3 确认**，不满足 #161「≥2/3 窗口同号」。按 #171/#176 如实记录 JSON 的 admitted=[amihud]，但标 `WINDOW_FRAGILE` 延续、门控不放宽、严禁写入实盘库。佐证 `_attr_verify_1227_w250.txt`。
- **解读纪律**：`admitted=[amihud]` 是**当前 600 日滚动窗口对沪深300的真实检验结果**，不得外推为「amihud 永久有效」，须持续周度重验（#91/#101/#146）。本周主线为**「真实流数据的等权倾斜识别」与「窗口/规格范围诚实」**：§13.31.2 窗口继承权重与再平衡成本、§13.31.3 盲法规格范围（已发表 92% vs Neutral 68% vs Pro 96%）、§13.31.6 行动是否逆转判据共同解释 amihud 第六次边界震荡与 volume 一周翻转；§13.31.1 APS 明示等权效应来自小市值暴露；§13.31.5 将 capitalflow 治理从补数升级为瞬态单过滤 + 双基准剥离；§13.31.7 PIT 结构性时间锁约束重构序列与新浪全单口径。所有 §13.31 信号未过 `triple_gate_admission` + 双基准前不得称 alpha（#91/#140/#200）。

## §15 FTS 差距矩阵映射：能力演进路线（2026-08-11）

> **来源**：FTS 能力差距总览矩阵（L1~L4 × T1/T2/T3 机构对标）。本技能已覆盖多数 T1/T2 维度；以下仅就 T3（海外顶级）差距中**属于技能范畴**的 5 项给出演进路线，明确哪些纳入技能、哪些标注为外部依赖（呼应 skillevolver「精准修订、不过拟合单实例」原则）。

### §15.1 实时成本监控与冲击成本实证标定
**Gap（T3）**：L2 过拟合控制缺实时成本监控；基础层回溯复盘缺冲击成本实证标定 / 融资成本。
**Framework mapping**：升级 §13.10.6 被动市场冲击与未成交风险。
- `cost_calibration_loop(fills, ref_prices)`: 用实盘成交滑点分布定期重估 `p_fill ≈ exp(−δ/κ)` 的 `κ` 与被动冲击系数，写回 `SimulatedBroker`，并触发 `audit_checklist()` 重标（#35）。
- 融资成本（融券/保证金）作为固定日费计入 `tail_risk_gate` 损失预算。
- 默认关闭，配置 `ENABLE_LIVE_COST_CALIB=True` 时启用；缺实盘数据则保留 §13.10.6 理论值并记日志。
- **Caveat**：实证标定须用同标的同周期实盘成交，禁止用模拟盘滑点反标（前视偏差）。

### §15.2 自动重校准触发器（核心优先级）
**Gap（T3）**：L4 反馈闭环缺自动重校准。
**Framework mapping**：在 §13.10.3 `shadow_before_swap` 与 §13.10.4 `effective_sample_gate` 基础上新增触发协议。
- `auto_recalibrate_watch(live_ic, bt_ic, ess)`: 当 `|live_ic − bt_ic|` 持续超过 `RECALIB_IC_GAP`（默认 0.02）且 `ESS ≥ ESS_MIN` 时，自动在 shadow 路径外热重训 challenger；晋升仍须过 #32 配对比较（margin 固定），**禁止**日历式或自动直接替换在位模型。
- 重训触发频率受 `CircuitBreaker`（#21）兜底，避免抖动式反复换模。
- **Caveat**：自动重校准不是自动上线——它只产出候选 challenger，最终晋升由 #32 门控决定。

### §15.3 在线学习护栏（核心优先级）
**Gap（T3）**：L4 在线监控缺在线学习 / 实时重标定深度。
**Framework mapping**：强化 #32 / #37 / #43 的「禁止静默替换」语义。
- **强制**：任何 online update（增量训练、权重热替换、RL 在线策略更新）**不得**直接替换在位模型权重；必须先走 `shadow_before_swap` 配对比较，净优势超 margin 才晋升。
- 在线学习得到的模型同样须过 ESS 闸（#33）与三闸门（#27）方可放量；低 ESS 下在线更新只能作流程准则降级处理。
- 与 §13.10.7 市场对齐 RL 过拟合告警一致：直接在目标上在线训练扩大过拟合面，必须封存/预注册并过 `audit_checklist()`（#25）。
- **Caveat**：本护栏目的是防「热权重漂移」型静默绕过（SkillEvolver 关键失败模式之一），而非禁止学习。

### §15.4 ML 组合层范围边界
**Gap（T3）**：L3 组合层 / 优化器缺 ML 组合层（Transformer/GAN/RL 组合器）。
**Framework mapping**：界定技能当前范围，防止范围蔓延。
- 技能当前组合层 = Elastic Net + Regime 切换 + 风险平价/均值方差 + Ledoit-Wolf 收缩（§14.2）；**维持**此实现为默认。
- ML 组合器（learning-to-rank、RL 配置、Transformer 时序组合）列为**路线图项**，默认禁用；启用前必须：(a) 经 `shadow_before_swap`（#32）晋升；(b) 过 `audit_checklist()`（#25）；(c) 保留单标的/单行业上限（#30）。
- 与 #9（禁止盲目上大模型 TSFM）一致：ML 组合器须有 MCS / 多重检验支撑，不得仅凭回测 Sharpe 上线。

### §15.5 另类数据准入边界
**Gap（T3）**：L1 知识补给 / 基础数据深度缺海外另类数据（卫星、供应链）。
**Framework mapping**：明确技能只做**准入审计**，不内建另类数据抓取。
- 卫星/供应链/舆情图谱等另类数据经外部 pipeline 接入，技能仅负责其因子化后的准入：须过前瞻收益秩 IC（#43 校正）与 ESS 闸（#33），未过则保持小权重软确认（#18）。
- 与 §13.8.6 新闻情绪、§13.10.7 市场对齐 RL 情绪保持同一套「分类≠收益」护栏。
- **Caveat**：另类数据常含非结构化/低频/口径漂移，必须在 `cost_calibration_loop` 之外单独做时点对齐（point-in-time）校验，禁止未来函数。

**本周主题**：把「实盘反馈 → 重校准 → 在线学习」闭环作为技能的**第三类治理对象**（与 §14 因子治理并列），并以 scope boundary 防止 ML 组合器 / 另类数据的范围蔓延。

## §16 signal-attribution：观点/复盘类信号源的证据验证契约（2026-09-09）

> **来源**：WQUANT 实盘复盘体系反补 —— report 每天生成"聪明数据"(板块观点+三维评分: 延续性/政策/美股映射)，
> 但从不受验证 → 无法区分"叙事还是 alpha"。参照实现：`signal_attribution.py`(T日盘后 record → T+1 收盘归因 → 聚合报告)。
> 本模块填补技能缺口：技能已有完整准入纪律(#27 三闸门 / #33 ESS / #43 情绪 IC / #71 方向怀疑论)教你**什么信号不允许直接上**，
> 但没有标准契约教你**如何验证一个已经存在的定性判断型信号源**(复盘观点/板块轮动判断/LLM 判断)到底有没有预测力。
> signal-attribution 就是这条"信号记录 → 事后归因"的流水线，任何观点类信号源接入引擎前的必经证据流程。

### 16.1 契约定式（四步，全部时间门控、无前视）

```
T日盘后 观点生成(tomorrow_picks: 板块+方向+置信度)
   └─① record   → signal_log.jsonl   {signal_date, 标的/板块, 方向, 维度标签, 置信度}
T+1日收盘 ──────→ ② attribute 拉标的当日实际表现
   └─③ label    → 命中判定: 表现 > 基准(基率诚实) → attribution_daily.jsonl
   └─④ report   → 按维度/排位分组: 命中率 + Wilson 95% CI vs 基率 + 样本量声明
累计 N 日 → 判定: 某维度 CI 下界 > 基率 且 样本≥30 → 才可申请接入引擎(走 #27/#33)
              否则 → 诚实标注"无证据显示预测力", 停止对该源放权
```

1. **① record（可证伪预测记录）**：只记录**可事后检验**的预测 —— 明确 标的/板块、方向、失效日(T+1收盘)、来源维度。append-only JSONL，幂等(同日同标的只记一次)。判断型观点必须拆到"哪个维度打的信号"(如 policy vs 动量延续)，否则无法归因增量价值。
2. **②③ attribute + label（事后贴标签）**：T+1 收盘用**独立于观点生成方的行情源**取实际表现。命中判定必须**基率诚实**(#14)：板块/标的方向信号用"跑赢基准"(中证全指当日涨幅)而非"涨幅>0" —— 普涨日 >0 命中虚高、普跌日虚低。天然无前视：信号记录于 T 日盘后、表现取自 T+1 收盘，时间严格门控(#25)。
3. **④ report（诚实聚合）**：命中率必须带 **Wilson 95% CI**；**样本 <30 只作记录不作结论**(#33 ESS 精神)；CI 下界 ≤ 基率 → 判定无预测力，**明写失败不粉饰**。
4. **准入闸**：观点信号源只有在其**独立维度**(不依赖价格动量的部分) CI 下界 > 基率 且样本足量后，才允许申请接入打分器/引擎 —— 复用 #27 三闸门与 #43(若为情绪/文本源则另须前瞻 IC 校正)。

### 16.2 与既有约束的关系（不重复造轮子）

| 本模块步骤 | 复用的既有纪律 | 新增点 |
|-----------|--------------|--------|
| record 幂等/时间门控 | #25 审计(无前视) | 观点类信号也要留痕, 不只是回测留痕 |
| label 基率诚实 | #14(方向 CI vs 基率) | 用"跑赢全市场基准"而非 >0 做命中 |
| report 样本门槛 | #33 ESS(不足不作结论) | Wilson CI 显式化, 维度分组归因 |
| 动量共线警示 | #43(情绪≠收益, 须正交) | "延续性分"本质是动量 → 单独归因 policy/us_map 维度 |
| 准入闸 | #27 三闸门 / #32 shadow-swap | 观点源先证据、后放权, 不静默上引擎 |

### 16.3 常见失误（复用 S_appendix 结构）

- ❌ **用观点生成方自己的复盘数据做标签**：T+1 表现必须来自独立行情源(quote/收盘接口)，禁止拿"次日复盘里自己写的延续性分"当结果 —— 自我确认无信息量。
- ❌ **命中 = 涨**：普涨日所有板块都涨，命中率虚高到 ~100%；必须用"跑赢全市场基准"(中证全指/板块中位数)做判定。
- ❌ **样本不足就下结论**：5 个样本 80% 命中率毫无意义；Wilson CI 会把小样本的不确定摊开 —— 报告必须同时给 CI，且 <30 样本禁作准入结论。
- ❌ **忽略动量共线**：观点分常含"延续性=昨日强势"成分，它与价格动量因子高度共线；只归因"独立维度"(政策/事件/映射)的增量命中，否则会把动量延续误判为观点 alpha。
- ❌ **观点源一次性接入**：归因是持续管道(每日 append)，不是一次性验证；命中率要滚动更新，源失效(CI 回落到基率)时须降权或摘除(#32 精神)。

### 16.4 适用对象（何时用本契约）

| 信号源类型 | 例子 | 是否适用 |
|-----------|------|---------|
| 复盘/日报类观点 | 每日板块主线推荐、明日策略 | ✅ 核心场景 |
| LLM 判断类信号 | 大模型选股/看多理由 | ✅ 同契约(方向+置信度标签), 另过 #60 校准可行性 |
| 情感/舆情分 | 新闻情绪分(§13.8.6) | ⚠️ 用 #43 前瞻 IC 校正替代命中率(连续分非二元方向) |
| 量化因子(价格派生) | 动量/技术因子 | ❌ 走 §14 因子治理, 不需本契约(本契约针对"观点"类) |

> ⚠️ **约束 #80**：任何**观点/复盘/LLM 判断类信号源**在接入打分器或引擎前，必须运行 signal-attribution 契约 —— 可证伪记录、独立行情源事后标签、基率诚实命中(Wilson CI vs 全市场基准)、样本 <30 不作结论、独立于动量的维度归因。CI 下界 ≤ 基率或样本不足 → 该源只能作**软确认**(#18 小权重)，**禁止**以观点直接驱动仓位。本契约产出的是"该源值不值得进一步验证"的证据，不是 alpha 本身。

> ⚠️ **约束 #81**：订单流/波动率**变点检测**（§13.16.1 BOCPD、§13.16.7）只作 **regime 状态描述符**，**禁止**单独驱动仓位或方向（#58）；变点后验概率须与 §13.12.1 regime 路由权重一致，且须做 hazard 先验敏感性检查。

> ⚠️ **约束 #82**：**ALM-GARCH**（§13.16.2）的 memory 通道在**正分支近乎不活跃时弱识别**——启用前**必须**做通道可识别性检验；其样本外"与标准基准大致可比"⇒ 视为**等价替代而非增益**（#38），不得因模型更复杂而默认开启。

> ⚠️ **约束 #83**：**ESFM 共同损失严重度因子**（§13.16.3）准入前**必须**过 §14 三级评估链（L1 回测 / L2 经济逻辑 / L3 多重检验）+ 走航验证 + 衰减检验 + #25 审计 + #50 deflation；须与既有 CVaR / 下行 beta 因子做**正交化归因**（#43）；**排序组合（long-short）证据不得读作单资产可交易信号**。

> ⚠️ **约束 #84**：多信号合成 / 因子去冗余前，**禁止**用横截面**信号相关性**代理 **PnL 相关性**（§13.16.4 非可识别性定理）；必须报告「未中心化 IC 交叉矩 + transverse Gram 相似度」两项，并检验风险度量在信号张量上的**各向同性**——非各向同性时"最优组合 = 多重相关界"**不成立**。

> ⚠️ **约束 #85**：§16 契约 / #80 的命中率显著性判定（信号命中率 **vs 基率**）**必须**用**椭圆最优（EO）区间**（§13.16.5），**禁止**用 Wald 区间或"两个 Wilson 区间直接相减"；EO 区间不改变 #33 的样本 ≥30 门槛，其极端比例下的过度覆盖代价须在报告中说明。

> ⚠️ **约束 #86**：**联合极值网络**（§13.16.6）的 log score 改善是**概率校准证据而非收益证据**；仅作风险监控 / 敞口收缩输入，**禁止**作方向信号；提升幅度须过 #25 审计与 #50 deflation。

> ⚠️ **约束 #87**：执行/做市层**禁止**把**平稳假设下训练**的策略直接部署到 regime 切换环境（§13.16.7 负 PnL 证据）；状态增广须含 **BOCPD 方向流变点**；无 RL 时保持 GLFT + 显式 regime 闸门（§13.12.1），不得默认启用 RL。

> ⚠️ **约束 #88**：风险平价度量推广（**EVaR**，§13.16.8）须先验证**高斯退化一致性**（高斯下回到波动率 IRP/ERC）作为实现正确性检查；"相对等权取得正 Sharpe 差异"是**弱基准**，须补与风险平价 / 最小方差等强基准的对比后方可准入（#25/#50）。

> ⚠️ **约束 #89**：使用**预训练/基础模型**（TSFM、LLM 等）生成的因子，其 vintages **必须**与预测 origin **point-in-time 对齐**（§13.17.1）；每个替代预测须配 origin-aligned PIT 基准，exposed-minus-PIT 差值 CI 下界 > 0 才计入，否则**禁止**进入打分器（时间暴露 = 信息集违反 = look-ahead，§13.17.1 实证显示 post-origin 更新平均降低准确率、暴露减 PIT 年化确定性等价差中位 −1.77pp）。

> ⚠️ **约束 #90**：**因子流/资金流/成交量流**类信号的显著性判定**必须**用**厚尾稳健推断**（m-out-of-n bootstrap 或 §13.7 移动块 bootstrap），**禁止**用 sandwich/正态 CI（§13.17.3：双边流量为 Pareto 厚尾，PPML 得分呈稳定分布极限，sandwich 区间过窄、可推翻常规显著）。

> ⚠️ **约束 #91**：任何因子/策略**通过 §14 三级评估链或 §13.9.2 triple_gate，只说明"未证伪"，不等于有 edge**（§13.17.5：零售自营评估在零技能下 pass 概率≈0.40、且 pass 率混淆技能与仓位激进度；盈亏平衡须过成本后 40.5%–41.5% 胜率阈值）。须配 §16 契约（样本≥30、独立维度归因、基率诚实）才升级为软确认（#80/#18），**禁止**把"过门控"直接读作可交易 edge。

> ⚠️ **约束 #92**（§13.18.1，arXiv:2609.29530）：时间序列验证存在**不可能三角守恒律** α+β ≤ 1+Λ（α=前视防护、β=样本外保险、Λ=过拟合面/自由度消耗）；**k-fold 交叉验证在时间序列上结构性泄漏**（折叠间时序依赖使 test 含 train 信息），**禁止**用于因子/模型 OOS 评估；须用 **expanding walk-forward**（rolling origin 仅向未来扩窗），其为该守恒律下 Pareto 前沿的唯一可行解（与 #25 审计、#33 ESS 一致）。

> ⚠️ **约束 #93**（§13.18.2，arXiv:2609.27051）：任何 **LLM/agent 因子挖掘**须采用 **propose-don't-judge 分离架构**——提议者（agent）与裁判（冻结、anytime-valid 假发现保证）**分离**，**禁止**同一 LLM 既挖因子又判自己通过；冻结裁判仅判"未证伪"，其 CSI500 十年 walk-forward 实证显示**少准入 5–11 倍 sub-threshold 因子**（更严格），准入仍须等待 500 交易日验证，**禁止**为快而跳过裁判（与 #38 校准≠增长、#91 过门控≠edge 一致）。

> ⚠️ **约束 #94**（§13.18.3，arXiv:2609.26303）：多信号**等权集成仅在 avg alignment ≫ dispersion 时才优于无信息预测**；当信号目标对齐度低/分散度高时，等权会**误奖稀释信号**（稀释有效预测）。新信号准入须用**正 IC 边际 β**（对现有组合的 Incremental IC 贡献为正）而非"加了不差"；**禁止**以等权融合掩盖低质量信号（与 #27/#33 一致）。

> ⚠️ **约束 #95**（★优先，§13.18.4，arXiv:2609.25617，针对 excluded capitalflow 缺口）：**禁止**用合成代理直接填回 excluded 缺口冒充"已解决"。流动性感知合成资金流代理（`synthetic_fundflow_proxy`：turnover/|Δprice| 或 amount/|ret| 等）只作**新候选因子**，须过 **#90 厚尾稳健推断**（flow 为 Pareto 厚尾）+ §13.9.2 triple_gate（#27）；若代理仍无法跑赢 CSI300（triple_gate 失败），capitalflow **维持 EXCLUDED** 状态，不得粉饰。流动性信号仅作方法启示非现成因子。

> ⚠️ **约束 #96**（§13.18.5，arXiv:2609.23272）：回撤控制须采用 **回撤调制不变性控制** `drawdown_modulated_control(cushion, direction, dd_limit)`——在回撤 cushion 收缩时自动降险/反向收紧，保持对回撤状态的**不变性响应**（非对称于 drawdown 与 drawup）；替换一刀切去风险（呼应 #59 状态依赖非对称再配置），须过 #25 审计，无回撤预算优雅回退对称 vol-target。

> ⚠️ **约束 #97**（§13.18.6，arXiv:2609.27785）：半离散最优传输（SDOT）尾部风险估计 `sdot_tail_estimate(returns)` 仅作**尾部不可信护栏**——Lipschitz 生成器在尾部**结构性不可信**（生成模型尾部覆盖不足），其尾部 VaR/CVaR 估计**不得**直接驱动仓位/保证金；须与 §13.8.5 厚尾闸门、#17 时间感知采样并列作监控态（与 #11/#17 无 IID 规则一致）。

> ⚠️ **约束 #98**（§13.18.7，arXiv:2609.29887）：在线窗口选择须**成本敏感**——`cost_sensitive_window_aggregate(candidate_windows, turnover_loss)` 在候选窗口间用 Fixed Share / Hedge 专家组合，把**换手成本**显式计入窗口选择目标（非仅 OOS 误差）；**禁止**为最小误差而频繁换窗导致隐性高换手（与 #21 CircuitBreaker、#45 自动重校准范围边界一致）。

> ⚠️ **约束 #99**（§13.18.8，arXiv:2609.27113，呼应本周 size 准入）：集中（低广度/高集中度）市场主动配置须用 `concentration_aware_alloc(sdd_forecast, ew_port, cap_port)`——在集中度升高时**降主动权重**回等权/市值，防主动管理在低效集中市场被拥挤度吞噬；呼应本周实盘归因 **size（小市值）为唯一准入因子**（小市值溢价证据），但**禁止**把单因子准入外推为"集中市场必配小市值"——size 仍须过 §14 治理链 + WQUANT 周度归因复核（#91）。

> ⚠️ **约束 #100**（★优先，§13.19.1，arXiv:2610.01897，针对 excluded capitalflow 缺口）：构造 #95 的合成资金流代理时**必须计入订单流构成、而非仅净 signed flow**——同质群体在其活跃决策同向时会**移除反向流**，故净订单数稳定时流的信息含量可随新闻表述变动 40–48pp（2610.01897）。忽略流源异质性的净流代理**低估微观结构信息**，不得宣称解决 capitalflow 缺口；代理仍须过 #90 厚尾稳健推断 + §13.9.2 triple_gate(#27)，未过则 capitalflow **维持 EXCLUDED**。

> ⚠️ **约束 #101**（§13.19.2，arXiv:2610.01115）：任何通过 §14 triple_gate 或 §16 归因的因子都有**可认证的经济寿命**（有限信息预算下，套利活动缩短之，2610.01115：生存前沿/搜索惩罚/衰减均衡）。须按 KL 证据→衰减时钟**周期重验** alpha，已过门控≠永久 edge——强化 #91（pass≠edge）与衰减检验；将跨截面拥挤(#36/#83) 读作寿命缩短信号。

> ⚠️ **约束 #102**（§13.19.3，arXiv:2610.00147）：**条件信息本身是受硬可接纳约束的决策变量**——可用性 + 无套利 filtration 扩张 + 统计分离 + 干预不变性（2610.00147）。"按决策损失选择"在存在前瞻信息时**必引入 look-ahead**；任何用 post-decision 信息的因子/特征**不可接纳**。强化 #89（PIT 对齐）与 §13.10.7：优化前拒绝未过分离/不变性检查的特征；对预分散组合（等权 HS300 构造）特质可接纳**不得假设**。

> ⚠️ **约束 #103**（§13.19.4，arXiv:2610.00619）：RL/agent 仿真的**执行成本与市场冲击须过共谋稳健性检查**（2610.00619：独立 PPO 学到惩罚机制使成本低于 Nash）。以 **Nash 基准为地板**校准 `simulated_broker` 冲击，而非习得调度；习得调度优于 Nash 即**警示**非成本估计。强化 #35（被动冲击）、#61（微观结构仿真）、#87（RL 部署警示）。

> ⚠️ **约束 #104**（§13.19.5，arXiv:2610.01325）：任何 **regime 感知 RL 交易**策略须将习得动作与**波动率感知 regime 先验**混合（2610.01325：PPO-HRAP 在 SPY 2020–22 将最大回撤 34%→18%），且须跨 regime 验证而非单牛/COVID 窗口。默认 OFF；高换手与单次跨资产证据**禁止部署**。强化 §13.12.1（regime 路由）、#31（regime 作描述符）、#38（校准≠增长）、#59（状态依赖去风险）。

> ⚠️ **约束 #105**（§13.19.6，arXiv:2610.01348）：模块化 agent/因子变更**必须按证据审计而非聚合分数评判**（2610.01348：每结论记 supported/unsupported/unresolved + 成立边界；oracle 策略度量可达改进）。扩展 §16 `signal_attribution` 增加 `claim_verdict` 字段，任何因子晋升前跑 oracle 可达改进检查。强化 #25（审计）、#50（deflation）、#78（LLM 因子挖掘）、#80（观点源）。

> ⚠️ **约束 #106**（§13.19.7，arXiv:2610.01562）：双向拍卖微观结构是**价格发现健全性校验**而非信号（2610.01562：Walras 均衡 = 重复双向拍卖不动点，价格收敛竞争均衡）。用以校验 #95/#100 `synthetic_fundflow_proxy` 隐含价是否贴近收敛均衡；持续偏离即数据质量告警。纯交换经济理论（无实证）。

> ⚠️ **约束 #107**（§13.19.8，arXiv:2610.00998）：组合**再平衡必须建模搜索摩擦**——交易仅于 Cox 过程跳时机会到达时发生、而非连续（2610.00998：非凹效用产生多动作区间 + 风险权重突变）。用 `friction_aware_rebalance` 较连续再平衡降换手；呼应 #35（交易成本）、#98（成本敏感窗口）。HJB 非局部理论；A股 T+1/涨跌停改变跳达假设。

> ⚠️ **约束 #108**（§13.20.1，arXiv:2610.06947）：任何 LLM/agent/遗传编程/RL **自动化因子挖掘**产出须置于**组合感知基准契约**下——报告 (a) 与 Alpha101 的跨方法池独特性（避免重复挖掘）、(b) **after-cost 纯多 AND 多空双向**组合表现（不只 IC）、(c) 过 §13.9.2 triple_gate 才准入；"无范式持续占优" ⇒ 技能**不得默认偏好**任一挖掘范式（LLM/GP/RL），统一过 #78 搜索 deflation + #93 冻结裁判 + #27 三闸门。

> ⚠️ **约束 #109**（★优先，§13.20.2，arXiv:2610.11691，针对 excluded capitalflow 缺口）：capitalflow 合成代理（`synthetic_fundflow_proxy`#95）须建模为**流 innovation → 价格的因果 all-pass 传播子**（脉冲响应衰减 50–60% 带），**而非**瞬时静态比率（turnover/|Δprice| 或 amount/|ret|）；长尾冲击相位允许传播子完全松弛。仍须叠加 #100 流构成异质性读数（净流≠信息流），过 #90 厚尾稳健推断 + §13.9.2 triple_gate，失败则 capitalflow **维持 EXCLUDED**（呼应 #95/#100）。

> ⚠️ **约束 #110**（§13.20.3，arXiv:2610.09613）：深化神经资产定价因子须用**残差学习接回浅层基准**；纯深度前馈 OOS Sharpe 崩至约 0.89（较残差 2.07 损失 ~54%）——无残差连接的"large asset pricing model"深化**禁止**直接采信，须过 #27 三闸门 + #33 ESS + §13.9.2 triple_gate（深度≠edge，#91）。

> ⚠️ **约束 #111**（§13.20.4，arXiv:2610.03598）：任何 RL 执行策略（PPO 等）**必须对照解析/数值基准诊断**——报告 critic 对邻近动作的排序可靠性 + 部分信息下因果 certainty-equivalent 控制器作**地板**的差距；解析策略作晋升前起始策略与适应基准。PPO-only 无基准诊断部署**禁止**（呼应 #87 RL 部署警示 / #103 共谋稳健 / #104 regime RL）。

> ⚠️ **约束 #112**（§13.20.5，arXiv:2610.05740）：regime 指标（含 #81 BOCPD 变点）须暴露**连续潜应力坐标**，非仅离散 regime 标签 / 变点；离散化连续统导致 OOS 性能损失（EURO STOXX LOB 有效维 ~1.4，宏观 tier 泛化、micro tier 过拟合）；连续细尺度信息作监控态非方向信号（呼应 #31 regime 描述符 / #87）。

> ⚠️ **约束 #113**（§13.20.6，arXiv:2610.11917）：Wasserstein-DRO 组合允许以 **expectile**（coherent+elicitable，唯一）替代 CVaR 作尾部风险度量；须显式检查 **ground metric 诱导的退化**（极限组合塌缩为集中或过度分散），退化即回退 CVaR/均值方差；仍须 #44 MCS/多重检验背书（呼应 §13.11.4 / §13.13.5）。

> ⚠️ **约束 #114**（§13.20.7，arXiv:2610.09246）：CVaR 组合优化须以 **reward–penalty 机制惩罚下行风险**（非仅最小化损失）；该不对称参数是 #59 状态依赖非对称再配置的**旋钮**而非自由超参，须过 #25/#33 校准（呼应 §13.13.5 / #17 无 IID）。

> ⚠️ **约束 #115**（★优先，§13.20.8，arXiv:2610.08194，针对 excluded capitalflow 代理选取）：构造 proxy 指标（含 capitalflow 合成代理 #95）时，**相关采样误差对 proxy 排序有信息量**——**禁止**过度校正共享误差（过度校正丢弃信号、留下主要排序噪声）；须在 **disjoint 随机半样本**上验证 proxy 排序（避免共享误差偏置）；呼应 #78 因子挖掘 proxy / #25 审计 / #90 厚尾推断。

> ⚠️ **约束 #116**（★优先，§13.21.1，arXiv:2610.12537，针对 excluded capitalflow 缺口）：capitalflow 合成代理须以 **do-intervention 因果基础模型**估反事实价（去混淆冲击），**而非**朴素 price-on-flow 回归（知情流混淆下高估达 68%）；metaorder 须编码为新增 flow 而非钳制价格水平；循环状态空间变体优先（冲击沿执行时长累积）。仍须叠加 #109 因果传播子 + #100 流构成 + #90 厚尾推断 + §13.9.2 triple_gate，失败则 capitalflow **维持 EXCLUDED**（呼应 #95/#109）。

> ⚠️ **约束 #117**（§13.21.2，arXiv:2610.19428）：capitalflow 代理（#95）或任何 proxy 若把**潜在共同信号制造的表观流激励**误读为真实结构流，即落入 **Hawkes 二阶不可辨识**；须用**三阶累积量 / 分箱 Whittle 结构辨识 + 三明治 SE** 拒伪流信号，仅凭谱拟合作结构解释不足（呼应 #78/#95/#25/#90）。

> ⚠️ **约束 #118**（§13.21.3，arXiv:2610.16151，针对 excluded capitalflow 缺口）：capitalflow 流质量读数须捕获 **LOB 路径不可逆性的 ordering increment**（order-sensitive − order-invariant 率，流方向性非净流），并报告**粗粒度 scale profile** 作鲁棒性；单尺度估计随尺度 >10 倍变化 ⇒ 禁止单尺度 proxy（呼应 #44/#100/#109/#95）。

> ⚠️ **约束 #119**（★优先，§13.21.4，arXiv:2610.21846）：任何因子/策略准入前须过 **回测-实盘 parity 守卫**——replay 实盘日、与回测比对 (a) 行情量覆盖 (b) 分红/拆细复权 parity (c) 代码路径可达性 (d) 配置可达性 (e) 时区 (f) 仓位限制，对 6 类静默缺陷断言相等；漂移不进汇总统计量 ⇒ 不靠汇总统计自证（强化 #91 过门控≠edge / #25 审计 / #50 搜索 deflation / §16 replay）。

> ⚠️ **约束 #120**（§13.21.5，arXiv:2610.14959）：LLM 符号因子挖掘（含 AlphaRLM 类）产出须过 **文献引导 + 冻结裁判（不自评，#93）+ 组合感知基准（after-cost 纯多&多空，#108）+ §13.9.2 triple_gate**；跨市场 8B 仅作初筛非准入证据，"优于基线"须 after-cost 复核（强化 #78 搜索 deflation / #93）。

> ⚠️ **约束 #121**（§13.21.6，arXiv:2610.13446）：尾部风险预测可用 **实现高频 expectile CARE（RTCARE）** 替 CVaR（呼应 #113）；须过 #44 MCS/多重检验 + #17 厚尾 + ground metric 退化检查；realized HF 须 tick/L2 数据（A股限制），分布集须放宽（呼应 #113/#44）。

> ⚠️ **约束 #122**（§13.21.7，arXiv:2610.20366）：regime 检测（含 #81 BOCPD）须表述为 **贝叶斯决策问题**（权衡 false alarm / 检测延迟 / 误分类）设行动阈值，非仅过滤；连续 stress 坐标驱动（呼应 #31/#81/#112）；阈值须校准 false-alarm/delay 权衡（呼应 #59/#31）。

> ⚠️ **约束 #123**（§13.21.8，arXiv:2610.21867）：任何 RL 执行/定价策略机制审计须 **冻结策略 + 对冻结伙伴 DP 最优偏离测试**，而非仅脉冲响应；若最优偏离盈利 ⇒ "习得惩罚机制"假（合谋靠惯性非威慑）；重配对测试作鲁棒性（强化 #103 共谋稳健 / #104 regime RL / #87 RL 部署警示 / §13.20.4）。

> ⚠️ **约束 #124**（★优先，§13.22.1，arXiv:2610.31141，针对 excluded capitalflow 缺口）：capitalflow 缺口的**第一性补数是真实独立流数据源，优先于合成代理**——A股可免费、长历史、逐股取 **北向资金净流（陆股通/沪深股通）** 作机构/smart-money 流代理，在合成流动性代理(#95/#100/#109/#116–#118) 之前优先评估；北向净流与分钟 bar 重建的订单流动量均须过 #90 厚尾稳健推断 + §13.9.2 triple_gate，未过则 capitalflow **维持 EXCLUDED**；机构流实证（flow-following Sharpe 16-63、被动执行提升 P&L）确认“流持续性/订单流动量可交易”，但 A股须用真实源重建，禁止把朴素净流直接等同 capitalflow 已解决（呼应 #44/#95/#100）。

> ⚠️ **约束 #125**（★优先，§13.22.2，arXiv:2610.28753，针对 excluded capitalflow 缺口）：**订单流不平衡（OFI）作为 microstructure 候选因子有实证支撑**（LOB foundation model 中 OFI 可解码 R²≈0.59、跨股泛化、因果可 steering）；但 A股免费源缺逐笔买卖拆分 → 须用分钟 bar 的 (close−open)/range×volume 或 L2 近似，且须经 PIT 对齐(#89) + 厚尾推断(#90) + triple_gate；在取得可靠买卖拆分数据前，OFI 候选**禁止**宣称已解决 capitalflow 缺口（呼应 #95/#100/#109/#124）。

> ⚠️ **约束 #126**（§13.22.3，arXiv:2610.27100）：执行冲击模型校准——LOB-Impact 实证 impact 指数 0.63–1.21（>平方根律 0.5），高参与率 metaorder 冲击高于 sqrt 假设；高换手因子（volume/momentum 类）的 `net_cost_rate=0.02` 可能**低估**真实冲击，须按参与率重新校准（呼应 §13.10.6 被动冲击 / #35 / #103 Nash 地板）；合成 LOB 仿真须过 LOB-Impact 三阶段基准（free gen / metaorder injection / relaxation），严禁用未校准仿真评估策略。

> ⚠️ **约束 #127**（§13.22.4，arXiv:2610.22727）：LOB/OFI 概率预测须用 **full-field 评估**（transport cost 敏感于价位位移+总量 + proper scoring + calibration 诊断），禁止仅用聚合统计量（如 MSE）评判（呼应 #91 过门控≠edge / #25 审计）；预测不确定性须作为 **置信闸门**而非方向信号（呼应 #86 / §13.8.5）。

> ⚠️ **约束 #128**（§13.22.5，arXiv:2610.25495）：LOB 概率预测器若部署须带**理论 OOS 保证**（LOBGrad 在指数混合下建立 excess-risk oracle inequality）；仅用经验性能而无理论界/校准诊断的扩散预测器**禁止**直接驱动仓位（呼应 #91 / #87 RL 部署警示）；队列预测区间须经验校准（呼应 §13.7 共形/移动块）。

> ⚠️ **约束 #129**（§13.22.6，arXiv:2610.30891）：做市/执行须以 **Nash 均衡价差为地板校准**（2610.30891：纯策略 Nash 恒存在、价差随波动严格扩大、no-internal-regret 学习收敛到连续 Nash 价格包络）；RL 做市策略的习得价差若优于 Nash 即**警示**非成本估计（强化 #103 共谋稳健 / #104 regime RL / #87）；价差随波动扩大 ⇒ 可作 microstructure regime 描述符（呼应 #31/#112），但禁止单独驱动方向。

> ⚠️ **约束 #130**（§13.22.7，arXiv:2610.29663）：**LLM 符号因子挖掘须用 lineage-aware 搜索控制**（LineageEvo：lineage-conditioned LLM 变异 + lineage-stratified 预算分配，CSI500 实证最强预测+更平衡 lineage 分布）；禁止仅靠个体/种群级变异导致搜索收敛于结构相似因子（强化 #50 搜索 deflation / #78 / #120 AlphaRLM）；新因子仍须过 #93 冻结裁判 + #108 after-cost 基准 + triple_gate，跨市场 8B 仅初筛非准入。

> ⚠️ **约束 #131**（§13.22.8，arXiv:2610.22745）：新闻/另类文本因子须**防后视 + 用长基线**（NoLBERT：主题建模语料须早于测试期、注意力冲击基线用 63 交易日而非 5 日；最佳验证模型各频率均亏损、等权组合 Sharpe 1.12 仅显著于零而非价格基准 ⇒ 文本因子弱/负）；任何新闻主题因子须过 §16 signal-attribution（样本≥30、基率诚实、独立于动量维度）+ #43 前瞻 IC 校正，未过只能软确认(#18)，**禁止**以文本因子直接驱动仓位（强化 #43/#80/#86）。

> ⚠️ **约束 #132**（§13.23.1，arXiv:2610.39636）：任何**新闻/LLM 文本情绪因子**在接入前**必须先过强基准**（naive 波动率/收益持续性、等权组合等）的 walk-forward + HAC 校正，增量不显著即**驳回**（2610.39636：transformer 新闻情绪在 33 个扩展窗比较中仅 2 个提升 HAR、且更长 HAC 带宽下不显著，naive persistence 取最低 QLIKE）；文本因子仍须走 §16 signal-attribution（样本≥30、基率诚实、独立维度）+ #43 前瞻 IC 校正，未过只能软确认(#18)，**禁止**以文本特征直接驱动仓位（强化 #43/#80/#86/#131）。
> ⚠️ **约束 #133**（★优先，§13.23.2，arXiv:2610.33400，针对 excluded capitalflow 缺口）：capitalflow 缺口的**A股本土逐笔订单流代理**——用深交所式 **active exact-match orders 占比**（限价单精确挂对手方最优价、毫秒级反应）作**逐股** order-flow 质量读数（速度优势/方向性流动性抽取的微观结构代理），直接对应"逐股资金流"本质、无北向通道聚合偏差；须过 PIT 对齐(#89) + 厚尾推断(#90) + triple_gate(#27)，且与 #124 北向净流并列对照，未过则 capitalflow **维持 EXCLUDED**（呼应 #95/#100/#124/#125）。
> ⚠️ **约束 #134**（§13.23.3，arXiv:2610.37324）：做市/执行策略的**订单放置须建模为 state-dependent Hawkes + 库存惩罚 DP**，评估以**库存惩罚目标**为准（非裸终端财富比较，2610.37324：2 tick 基准反超说明策略对 tick 尺度敏感）；评估须跨尺度、以 Nash 价差地板(#129)为下限，禁止用终端财富直接宣称策略优劣（强化 #117 Hawkes 结构辨识 / #87 RL 部署警示 / #103 共谋稳健）。
> ⚠️ **约束 #135**（★优先，§13.23.4，arXiv:2610.38442，针对 excluded capitalflow 缺口 + 执行冲击）：capitalflow 缺口的 OFI 补数与执行被动冲击**统一到 queue-sensitive propagator**——价格 = 通用 propagator 项（signed OFI 驱动）+ 状态依赖修正（对最优档成交量的依赖），回归仅用 **propagator 信号 + queue-weighted OFI** 两可观测信号；queue-weighted OFI 既作 capitalflow 候选因子（过 #90 + triple_gate）又作被动冲击驱动（重估高换手因子 `net_cost_rate=0.02`，呼应 #126/#35），未过 triple_gate 前 capitalflow **维持 EXCLUDED**（呼应 #95/#124/#125）。
> ⚠️ **约束 #136**（§13.23.5，arXiv:2610.34936）：多智能体因子挖掘须用**可微 log-determinant 惩罚**直接作用于智能体间相关矩阵（成本随资产数线性）以**防止多样性坍塌**（Det-MASO：IC +1.1%、年化 +6.4%、Sharpe +0.33，优于基线）；与 #130 lineage-aware 控制互补；新因子仍须过 #93 冻结裁判 + #108 after-cost 基准 + triple_gate，跨市场仅初筛非准入（强化 #78 搜索 deflation / #50）。
> ⚠️ **约束 #137**（§13.23.6，arXiv:2610.39205）：稀疏自编码器（SAE）稀疏表征可作**分散化正则器**（降相关性→降波动），但**不得读作 alpha**（2610.39205：SAE 未跑赢简单反转、因子身份跨训练不稳定）；仅作风险层（呼应 #30 TDA 分散化 / #39 单标的上限），因子身份不稳定 ⇒ 禁止把 SAE 特征当稳定 alpha 因子，须过 triple_gate 方可进打分（强化 #38 校准≠增长）。
> ⚠️ **约束 #138**（§13.23.7，arXiv:2610.37487）：系统性风险监控须用**双向量化评分**——SIS（系统性影响分，外生影响潜力）+ SVS（系统性脆弱分，对外部扰动暴露），并**显式披露识别不确定性**（receiving 角色可复现、transmitting 角色难复现、shock 独立判据未满足）；仅作宏观/系统风险 overlay 喂 risk_scale / regime，诊断/监控非 alpha（呼应 #68 多重图神经网络 / #31 regime 描述符谦逊）。
> ⚠️ **约束 #139**（§13.23.8，arXiv:2610.36491）：任何**新组合/复杂配置须先过 simple baseline 闸门**——在 simple baseline（risk parity / min-vol / 60-40）上做 walk-forward + ESS 闸门(#33)，**无显著增量即拒绝复杂化**（2610.36491：3 只 ETF 简单组合跑赢 60/40、无需回测调参）；复杂模型仅作风险正则用途，不得因"更复杂"默认启用（强化 #38 校准≠增长 / #41 广义二次风险显式目标）。


> ⚠️ **约束 #140**（§13.24.1，arXiv:2611.03384）：任何因子/策略**晋升须在 anytime-valid 框架下进行**（e-process 成本感知累积），**禁止**用 adaptive 反复 backtest 直到显著的路径宣布因子有效（2611.03384：固定 horizon 检验在自适应搜索下 family crossing 率 94.5%、anytime-valid 控制后归零）；本约束为 §14 严格 triple_gate（长块 bootstrap + 周期聚合 + 双基准）提供理论背书——放松门控会在自适应搜索下制造假阳性准入（强化 #27 三闸门 / #50 搜索 deflation / #91 过门控≠edge / #101 alpha 寿命）。

> ⚠️ **约束 #141**（§13.24.2，arXiv:2611.04040）：现有线性 characteristics 因子（§2）**可升级为条件/非线性载荷因子**（PanelGP：GP 先验条件因子模型，S&P500 1995-2024 非线性条件载荷优于 IPCA、Sharpe 更高 min-var 波动更低），但新载荷组合仍须过 #93 冻结裁判 + #108 after-cost 基准 + triple_gate，跨市场（S&P500）仅初筛非准入（强化 #38 校准≠增长 / #50 搜索 deflation）；GP 计算重、A股须重验。

> ⚠️ **约束 #142**（§13.24.3，arXiv:2611.07287）：波动率维度（§13.6 Log-HAR + TTM）的 RV 输入**可升级为 forecast-supervised 日内聚合**（Neural Realized Measures：加密货币 QLIKE 改善 7~9%、优于固定 RV 估计量），但改善须过 #25 审计 + #50 deflation，且聚合权重须 PIT 对齐(#89)防目标泄漏；加密货币实证不可直接外推（强化 #38 校准≠增长 / §13.7 共形校准）。

> ⚠️ **约束 #143**（§13.24.4，arXiv:2611.02866）：capitalflow 缺口的 OFI/订单流补数路线**可推进到张量域 LOB 结构建模**（TensorLOB：FI-2010 四 horizon P/R/F1 SOTA，结构保留张量优于向量展平）；A股可用 L2 快照构张量近似，仍须过 #90 厚尾推断 + #89 PIT + triple_gate，未过禁止宣称解决 capitalflow 缺口（呼应 #95/#100/#124/#125）；FI-2010 美股/期指基准、A股 L2 有限须重验。

> ⚠️ **约束 #144**（§13.24.5，arXiv:2611.05218）：★ capitalflow 缺口的**身份感知订单流**路线（钱包/账户级行为特征编码 order-flow 信息）须诚实标注为**on-chain 方法论验证**（Hyperliquid L4：147,113 钱包、markout 持续性 rho=0.52、R² 10.88%→12%），**A股无 L4/钱包身份数据**，A股补数仍须走 §13.22.1 北向净流 / §13.23.2 深交所 active exact-match / §13.23.4 queue-weighted OFI 等本土路线；任何身份/行为因子须过 #90 + triple_gate，且须聚合行为不触个体隐私合规，**未过 triple_gate 前 capitalflow 维持 EXCLUDED**（呼应 #95/#100/#109/#124/#125）。

> ⚠️ **约束 #145**（§13.24.6，arXiv:2611.03391）：characteristics 因子规格**可含 ×firm size 等交互的非线性加性项**（Specification LASSO：S-LASSO 具 oracle 性质，选特征+交互），但交互项须防维数爆炸与过拟合（呼应 #50 搜索 deflation / #38）；新规格须过 #93 冻结裁判 + #108 after-cost 基准 + triple_gate，模拟+特征模型实证非 A股实盘须重验。

> ⚠️ **约束 #146**（§13.24.7，arXiv:2611.04116）：任何因子/模型准入(#27)前**须做时序非平稳 rank reversal 三分解**（target alignment / miscalibrated aggressiveness / predictive instability），定位失败来自"记忆/复杂度错配"还是真无 edge（2611.04116：rank reversal 由 miscalibrated aggressiveness 骤升驱动，14 架构金融面板验证）；miscalibrated aggressiveness 骤升 ⇒ 该因子在当前相位无效、须按 #101 衰减时钟重验而非永久淘汰；本约束为严格长块/bootstrap 门控不可放松提供理论支撑（强化 #91 过门控≠edge / #101 / #27）。

> ⚠️ **约束 #147**（§13.24.8，arXiv:2611.03453）：多因子 top20% 等权组合存在**信号碰撞/拥挤**风险，可作 opt-in 后处理层**减去对近期共同收益模式的 loading 惩罚**（Penalize the Common Trade：10 ETF 面板 maxDD 23.6%→14.1%、vol 12.6%→10.7%，但配对 bootstrap 95% CI [-3.3,18.4]pp 含零）；改善非确定、仅作风险正则（呼应 #38 校准≠增长 / #88 弱基准），须与 #30/#39 上限并用且过 #25 审计；跨资产 ETF 实证、A股须重验。

> ⚠️ **约束 #148**（§13.25.1，arXiv:2611.17247）：★ capitalflow 缺口的**价格冲击代理**路线——PIMOT 在二次临时冲击下给出 superhedging 对偶 + Wasserstein 投影刻画，可把 per-stock 边际交易冲击（volume/return 协变估计）作为 order-flow 的微观结构代理；须与 amihud（`|ret|/amount` 水平非流动性）区分轴（冲击=边际成本、amihud=水平非流动性），仍须过 #90 厚尾 + #89 PIT + triple_gate，未过禁止宣称解决 capitalflow 缺口（呼应 #95/#100/#124/#125/#143）。

> ⚠️ **约束 #149**（§13.25.2，arXiv:2611.15657）：季节异象可作**新因子类**（与现有 6 因子正交），但**快模式（日/月）换手过高 net-of-cost 转负**，仅慢速模式（日-季/半年/年）且须成本感知 walk-forward 方可候选；新因子须过 #108 after-cost 基准 + triple_gate，且 turnover 受 #80/#88 上限约束（强化 #38 校准≠增长）。

> ⚠️ **约束 #150**（§13.25.3，arXiv:2611.15646）：因子模型须允许**个性-市场异质响应**（per-market 非线性响应曲线），但小样本 per-market 拟合须防过拟合（呼应 #50/#38）；异质响应可用于 idio_vol 因子细化与正交化(#145)，新模型须过 #93 冻结裁判 + triple_gate，跨市场仅初筛。

> ⚠️ **约束 #151**（§13.25.4，arXiv:2611.15747）：事件驱动"意外规模"因子（earnings surprise）可作候选，但须建模**乘数不确定性衰减**（高估值不确定性→平均响应降、近零处陡），且 PIT earnings 数据须防前视（呼应 #89/#14）；A股财报季密集须按 PIT 对齐，未过 triple_gate 不进打分。

> ⚠️ **约束 #152**（§13.25.5，arXiv:2611.16540）：组合配置评估**交易限制/再平衡约束比收益输入选择更主导结果**（relax target-adjustment limit 改变敞口/换手多于情景数/种子）；评估条件收益输入须同时考虑组合约束与再平衡成本（呼应 §5 仓位 / #30/#39 / Wasserstein DRO / conformal-Kelly），禁止仅比收益模型忽略约束（强化 #38）。

> ⚠️ **约束 #153**（§13.25.6，arXiv:2611.16129）：capitalflow 本质是**信息流**非仅资金流——Esscher 随机时限信息风险框架把"全部 agent 可获公开信息流 F"形式化；补数路线须区分"资金方向"与"信息含量"，避免把 co-movement 当作信息代理（呼应 §13.25.7 / #91）；纯概念、无直接 alpha。

> ⚠️ **约束 #154**（§13.25.7，arXiv:2611.16657）：**高横截面相关性（co-movement/coupling）≠ 预测信息含量**——Nordic 实证：耦合度分裂但价格信息不随分裂（邻区价格仅降 MAE≤2.2%）；任何候选因子的高相关/耦合不得读作 edge（呼应 #91 过门控≠技能 / #39 分散化 / 正交化 #145），因子须过 triple_gate + 信息增量检验方可准入。

> ⚠️ **约束 #155**（§13.25.8，arXiv:2611.16992）：★ capitalflow 缺口的**删失数据补数管道**——部分观测（仅成交价可见、未成交价删失）下 parallel exploratory 子样本给出一致估计（MSE O(N⁻¹)）；可设计"120 日已观测窗口校准 + 删失 480 日尾部插补"的日累积资金流管道，把缺失流当作 censored 而非缺失处理；须过 #90 厚尾 + triple_gate，未过禁止宣称解决 capitalflow 缺口（呼应 #95/#100/#124/#125/#148）。

> ⚠️ **约束 #156**（§13.26.1，arXiv:2611.25732）：**agentic/自动化因子挖掘的候选须过三审独立准入**——① semantic audit（须写出经济因果链，禁止"IC 高但无机制"）② quant review（Rank IC 中位数 ≥0.03 且 t 显著）③ human admission（人工复核**搜索策略数**而非随机种子数）；回顾性组合收益（如 Auto-Alpha 105 因子库 16.81% vs CSI1000）**不得作为 alpha 证据**，且其基准为小盘价格指数、无等权对照 ⇒ 须以沪深300 市值加权 + 成分等权（+ EWMA-PC1 诊断）三口径重跑（呼应 #140 anytime-valid / #50 deflation / #14 等权溢价 / #91）。交叉引用 2611.18872：AI 普及使价格聚合的私有信息下降、升级收益 -44%，为 #101 alpha 衰减提供结构性机理。

> ⚠️ **约束 #157**（§13.26.2，arXiv:2611.18934）：**因子/策略结论须满足"六行披露最小集"**——① 成本扣除方式（逐笔/统计/无）② 测试窗口起止与长度 ③ 训练截止日与泄漏控制 ④ **搜索策略数（非随机种子数）** ⑤ 多重性调整方法 ⑥ 基准与等权对照。缺任一项 ⇒ 只能标 `EXPLORATORY`，**禁止进入因子库与实盘打分器**。实证基率（91 篇预注册审计）：51% 不完全计成本、仅 9% 从数据建模成本、中位窗口 12 个月且 25% ≤6 个月、98% 未做训练截止后检验、仅 9% 多重性调整、仅 5/91 三项齐全；⚠️ 该文 5 条假设中 3 条失败（Sharpe 与窗口长度/成本无可检出关系、trial 数多为重复种子）——**成本扣除是必要条件而非充分条件**，不得反向自证。

> ⚠️ **约束 #158**（§13.26.3，arXiv:2611.19849）：**文本/基本面因子的后视藏在特征里**——"留出测试期不能移除后视，因为后视在特征中"。文本编码器预训练语料截止须**早于回测起点 ≥10 年**、适配集截止须为**回测起点前 1 年**，并必做"**训练年 vs 未见年**"无后视溢价对照（该文 2013–2026 逐年检验无溢价，78.0% vs 适配前 26.3%）；未做者不得以"重构序列"身份进入 `value`/`quality`（呼应 #89 PIT / #149）。

> ⚠️ **约束 #159**（§13.26.4，arXiv:2611.25762）：**信息价值有方向性，且承诺型重构流可作 capitalflow 事件型代理**——关于"目标**规模**（magnitude）"与"目标**构成**（composition）"的同等精度信号可具**相反的执行价值**，**禁止假定"预测越准 ⇒ 执行成本越低"**；指数审议/ETF 申赎等**公开承诺的重构**，其 T-5~T+1 预期被动流经 `expected_flow/ADV20` 标准化后，可作 **PIT 事件型** capitalflow 代理（须用**公告日**而非生效日、过 #90 厚尾 + triple_gate）；A股跟踪规模不公开、ETF 份额 T+1、年 2 次事件 ⇒ 仅代理、不得宣称解决缺口，**维持 EXCLUDED**。

> ⚠️ **约束 #160**（§13.26.5，arXiv:2611.20839）：**订单流强度/OFI 估计须给泛函置信带**——marked Hawkes 的 LLN/FCLT 可用于构造到达强度的渐近置信带，**仅当强度带上下界同号**方可认定方向，点估计不得直接读作显著（呼应 #90 厚尾推断 / #117 Hawkes 结构辨识 / #133/#135 OFI / #154 共动≠信息）。

> ⚠️ **约束 #161**（§13.26.6，arXiv:2611.23126）：**单窗口结论须做窗口稳健性**——同一因子至少在 **250 / 600 / 1000 日**三窗口重跑 `triple_gate_admission`，须 **≥2/3 窗口 `long_block_ci_lo>0` 且同号**方可准入；仅单窗口贴边（|CI 下界| ≲ 1bp 量级）者标 **`WINDOW_FRAGILE`**，**维持淘汰但进观察名单**（不是准入、不得放宽门控），最终超额取多窗口**等权集成**而非单窗口点值。依据：训练窗口/历史选择本身可翻转结论（264 次重拟合、12 配置，6 个月近端在 5–15 分钟领先、均匀配置在 60–120 分钟领先、等权集成在部分 horizon 超过任何单模型）⇒ 本周 amihud `long_block_ci_lo=-0.0` 属**边界性**而非确定性死亡（#101 / §13.24.7 同向）。

> ⚠️ **约束 #162**（§13.26.7，arXiv:2611.22277）：**解释力≠alpha，且"流"变量的解释力被实证否定**——常规宏观/现金流/预期/**flow** 变量对美国月度收益的 OOS 解释力 **<10%（常为负 R²）**；故 ① 禁止再用资金流（含合成代理）充当收益解释引擎或准入理由（呼应 #153 / #154，**capitalflow 维持 EXCLUDED**）；② 文本因子必须**过滤价格相关语言**（禁止用含价格的文本解释价格，防循环自指）；③ R² 提升只作解释，不得替代 triple_gate（呼应 #91）。

> ⚠️ **约束 #163**（§13.26.8，arXiv:2611.20363）：**等权基准是硬对手、不是宽松对照**——EWMA-PC1 方差削减 92.17% vs RSP 91.93%（仅高 0.24pp）、对 SPY 79.03% 优势一致 ⇒ 等权组合已近似市场成分，故 `ew_ok` 门控**保持不放宽**，**严禁**因"对等权基准不显著"而改用更弱基准；可选增设 **EWMA-PC1 第三基准**作贴边案例诊断（`cap_ok ∧ ew_ok ∧ long_block_ci_lo≈0` 且 PC1 残差超额 ≤0 ⇒ 判 `TILT_ONLY` 并移出观察名单），但第三基准**不作硬门控**（避免三重门控把统计功效压至零；呼应 #14）。


> ⚠️ **约束 #164**（§13.27.1，arXiv:2611.34209）：**图网络残差因子是候选而非 alpha**——去主特征模后的横截面依赖 + signed-edge attention 可分离特质均值回归与共动（GIDF OOS Sharpe 1.78），但网络重建须 PIT（禁止全样本相关矩阵，呼应 #89）、须以沪深300 市值加权 + 成分等权 + triple_gate 三口径重跑（#140/#14/#91），过门控前不得称"跑赢"；非 A股实盘、回顾性 Sharpe 须重验。

> ⚠️ **约束 #165**（§13.27.2，arXiv:2611.33458）：**文本/基本面因子须做成分分解与预训练截止审计**——新闻/文本预测力须拆为事件类别 / 公司身份 / 特质成分，短周期常由"事件类别后历史均值"等简单基准主导（#140）；编码器预训练语料截止须早于回测起点，否则公司身份/历史水平的优势来自**预训练记忆=前视偏差**（calendar 校准可证）。未做者不得以"重构序列"身份进入 `value`/`quality`（强化 #158），且须过六行披露（#157）。

> ⚠️ **约束 #166**（§13.27.3，arXiv:2611.30584）：**新增技术指标因子须先过 OHLC 强基线增量门**——A股 1707 只 2013-2025 实证：OHLC-only 在非线性模型下通常最佳，叠加手工技术指标组无系统改善；任何 trend/momentum 类复杂指标若不能证明在 OHLC 基线上有增量（#140 强基准 + #88 简单胜复杂）即判拒。为本周 trend/momentum `ew_tilt_only` 淘汰提供 A股本土证据；护栏非 alpha。

> ⚠️ **约束 #167**（§13.27.4，arXiv:2611.27992）：**regime 检测须用结果条件化信号，禁止 score-only 聚合**——逐预测不确定性在严格 concept shift 下的纯 score 聚合受可检测性界约束、不优于机会（股票 bad-day AUROC~0.55）；须用 Y-conditioning 的 partial-horizon RankIC CUSUM（k=5）+ matured-RankIC regime-trust 指数，且验证对象是可靠性架构非可搬运 alpha。直接对治 marketbreadth 宽度择时（呼应 #71 方向信号怀疑论 / #140 anytime-valid）。

> ⚠️ **约束 #168**（§13.27.5，arXiv:2611.27616）：**物理启发特征（RMT/Tsallis/Hawkes）默认无增量、须 ablation 证明**——leak-free 嵌套 walk-forward（11 折 + 多种子）下这类特征相对 HAR-RV/LSTM 无显著改善、物理正则被验证拒绝、ablation 无可测贡献、扣成本 Sharpe 无改善；对图网络先验（#164）与 Hawkes 强度带（#169）构成诚实约束，不得默认有增量。为 #162「flow 变量解释力<10%」再添 leak-free 实证。

> ⚠️ **约束 #169**（§13.27.6 + §13.27.7，arXiv:2611.30843 / 2611.29565）：**协方差外部分组清洗与订单流强度带均属方法论、非 alpha**——MaxVar 用行业/板块分组修正特征向量（约 n 参数、PD 保证）作风险配置诊断（须过 #70 时序相关校准）；marked INAR + rough Hawkes 的 LLN/FCLT 强度带强化 #160：**仅带上下界同号方可定资金流方向、点估计不得读显著**。A股逐股逐笔数据不可得，仅方法论验证，**未过 triple_gate 前 capitalflow 维持 EXCLUDED**（呼应 #95/#100/#160/#162）。

> ⚠️ **约束 #170**（§13.27.8，arXiv:2611.30046）：**健壮性/广度不构成收益 edge**——长只做多下标量 Wasserstein 半径只为有效广度定价；协方差正定不蕴含广度（无谱下界时最优塌缩到单资产），最小方差基准广度是不可约输入；14 A股面板 ex post 按构造精确。配置层健壮化不得冒充 alpha，须报有效持仓数与最小方差基准广度（呼应 #163 等权是硬对手 / #152 约束主导评估）。

> ⚠️ **约束 #171**（本周真实归因 #161 三窗口复核）：**边界准入须过窗口稳健性方可去观察名单**——amihud 本周从 `long_block_ci_lo=-0.0`（上周淘汰）翻转为 `0.0`（本周准入），但 250/600/1000 日三窗口复核仅 **1/3 确认**：250 日严格口径 8<20 周期样本不足（非统计拒绝）、600 日通过（主窗口）、1000 日受本地 HS300 公共面板 600 日长度限制无法独立检验。按 #161「≥2/3 窗口同号方可准入」判据，**尚不满足窗口稳健性 confirmed**——如实记录 JSON 的 `admitted=[amihud]`（尊重真实数据、不凭印象否认跑赢），但标 `WINDOW_FRAGILE` 观察状态延续、门控不放宽、**严禁写入实盘因子库**（归因脚本自身标注"候选未写入实盘库、入库须复核，实盘库由 daemon 驱动真实下单"）。体现"数据如实采纳 + 证据纪律不放宽"双轨原则。

> ⚠️ **约束 #172**（§13.28.1，arXiv:2611.40781）：**基准比较须先过构造空洞审计**——若对照基准与目标规则共享目标/可行集/输入且匹配测度取规则自身实现值，则基准=规则、超额构造性为零；我方双基准（市值加权 + 成分等权）是正确逃逸，但仍须报告**等权暴露约束是否绑定**，残差多为风险补偿而非风险调整后增益。`ew_tilt_only` 因子保持淘汰，不得因漂亮读数放宽 `ew_ok`（呼应 #14/#91/#163）。

> ⚠️ **约束 #173**（§13.28.2，arXiv:2612.01108）：**事件型资金流代理须过可识别性门**——须绑定「公告 / 执行 / 结算」三时间戳；记录本身不提供时点即判 `UNEVALUABLE`，输出用兼容区间（点/有限区间/单侧界/无界）而非点估计；观测等价历史下方向不可识别者不得进入因子库。A 股须本土映射，方法论门槛不等于新 alpha（延续 #95/#100/#160）。

> ⚠️ **约束 #174**（§13.28.3，arXiv:2612.02319）：**资金流代理须过预指定网格与冻结前瞻门**——预指定信号×目标网格 + Bonferroni + 双向去趋势；样本内单资产亮点仅算假设生成，冻结判据后须累计 ≥25 个非重叠期再一次性判定。零售可见打印流本身无预测力；不得用事后网格反转当证据（呼应 #162/#168）。

> ⚠️ **约束 #175**（§13.28.4，arXiv:2612.02302）：**统计全过但独立周期 <20 标 `SAMPLE_INSUFFICIENT`，不得晋升**——`new_high` 基线 `ci_lo=0.000506`、`p_gt0=0.000`、`net_edge=0.3012`，严格口径 `cap_ok/ew_ok/long_block_ci_lo=0.0005` 全过，唯一失败项 `n_periods=16<20`。既不得称「跑赢沪深300」（真实 JSON admitted=[]），也不得称「已证伪」；进观察名单，累计 ≥20 期后用单一冻结规则（不搜参数）+ 留出验证期重跑（呼应 #91/#101）。

> ⚠️ **约束 #176**（§13.28.5，arXiv:2611.39172）：**`WINDOW_FRAGILE` 观察对象须次周强制复核，翻转即出局**——协议与市场时段变化可翻转结论；amihud 上周 `long_block_ci_lo=0.0` 边界准入（仅 1/3 窗口、#171 标观察），本周 `cap_lo=-0.0004 / ew_lo=-0.0004 / long_block_ci_lo=-0.0001` 全数转负 ⇒ 撤销观察资格、回到淘汰。重新准入须 ≥2/3 窗口同号确认（延续 #161/#171）。

> ⚠️ **约束 #177**（§13.28.6，arXiv:2611.39297）：**归因须过会计审计清单**——因子收益自调仓**执行之后**起算、现金收益计入、成本模型明示、多种子块重采样给区间；把新配置计入执行前收益会双向改变排序。`ci_lo≈-0.0000` 等边界读数须先审计再解读；审计不改准入结论（呼应 #14/#27）。

> ⚠️ **约束 #178**（§13.28.7，arXiv:2612.04972）：**LLM 方向 overlay 须先过前瞻 no-change 基线**——scramble 证实无前视后，LLM 仍系统性外推最新收益（41/45 单元）而实现系数为负、80% 区间覆盖仅 67/60/57%、无一击败 no-change；未过前瞻基线与校准覆盖检验的方向信号不得接入，禁止教科书 ±1.28σ 区间直接采信（呼应 #71/#166）。

> ⚠️ **约束 #179**（§13.28.8，arXiv:2612.04009）：**秩线性是形状诊断，不是基准选择题**——美股 9/14 特征载荷对秩线性，须在 HS300 PIT 面板用无形状假设的约束 PCA 复验后才可用于 `new_high`/`size` 等秩构造；强非线性者拒。不得把美股结论直接移植，也不得用秩线性掩盖 `ew_tilt_only` 等权倾斜问题（`size` 市值序列为重构近似，诊断须标注置信度受限）。

> ⚠️ **约束 #180**（§13.29.1，arXiv:2612.12578）：**组合/因子层"倾斜"须显式分离强度与方向，并设等权风格暴露/主动风险罚项与信号误差预算**——只输出收益信号、由配置层固定缩放标准化时，倾斜强度近乎恒定、方向由信号决定，Sharpe 增益可能来自 style chasing 而非因子 alpha；须先过 §14 triple_gate 严格双基准门（#163 等权基准不放宽）。

> ⚠️ **约束 #181**（§13.29.2，arXiv:2612.13072）：**策略准入须报路径反应性审计**——端点统计只见标量、丢弃路径信息；对参考回撤/累计收益路径反应性不高于无信息随机基线者，端点超额不得作为准入依据（审计非 alpha，呼应 #177）。

> ⚠️ **约束 #182**（§13.29.3，arXiv:2612.08019）：**宣称 edge 前须做 edge-vs-miscalibration 分解**——重校准只修尺度不修排名；控制现价后无增量预测者不构成 edge；「对价格有 edge」≠「价格错了」。基线门（样本内日频）通过可能只是校准/尺度假象，须过严格门（长块 + 周期聚合 + 双基准排名）（呼应 #91）。

> ⚠️ **约束 #183**（§13.29.4，arXiv:2612.11507）：**capitalflow 新候选口径——指数再平衡可预测流**（公开审议日历 + 流量估计）；须过 #90 厚尾推断 + #27 triple_gate 且本地化标定（A股 6/12 月调样）后方可脱离 EXCLUDED；未过门控维持 EXCLUDED，不得称 alpha。

> ⚠️ **约束 #184**（§13.29.5，arXiv:2612.16128）：**capitalflow 微观结构代理——买卖订单数→信息事件类型互信息**；须先在 A股逐笔/分钟买卖单数据完成可识别性验证（#173），未验证不得作资金流代理；维持 EXCLUDED。

> ⚠️ **约束 #185**（§13.29.6，arXiv:2612.13003）：**重构序列/PIT 面板须按"信息可得性 / 预测使用 / 性能影响"三层做泄漏审计**；静态快照型重构（如 size 用当前股本 × 价格比）标置信度受限、禁入实盘库（呼应 #89 / §14.4 口径声明）。

> ⚠️ **约束 #186**（§13.29.7，arXiv:2612.08059）：**quality/value 等会计因子须按盈利符号分层构造与评估**——A股 2015–2019 证据显示正 ROE 持续性强于负 ROE、会计增量仅 0.49%；负 ROE 组单独处理，不得全局分位混算。

> ⚠️ **约束 #187**（§13.29.8，arXiv:2612.08778）：**不得以"更换风险度量"（STD/VaR/ES/EXP）作为抢救低波动/特质波动因子的手段**——风险预算下配置稳定性为范式内禀、OOS 业绩统计不可区分，风险度量选择不构成 alpha 来源（风险度量对尾部的独立**定价**价值见 §13.16.3，非配置 alpha）。

> ⚠️ **约束 #188**（§13.30.1，arXiv:2612.17389）：**宣称 edge 前须固定并报告 label / 聚合协议 / 股票池三选择，且做 PIT 对齐**——平滑 label 与非 PIT 横截面可制造 +0.202 IC / -0.99 Sharpe 的假 edge；基线门通过不等于准入，须过严格双基准门（#91/#182/#89）。

> ⚠️ **约束 #189**（§13.30.2，arXiv:2612.23048）：**预测排名（IC/RankIC）不得直接当 post-cost 表现**——须在目标成本（我方 net_cost=0.02）下报 post-cost 代理；正估计日级 95% 区间跨零即淘汰（#27 Gate2/#182/#91）。

> ⚠️ **约束 #190**（§13.30.3，arXiv:2612.23417）：**可解释因子（锚字典 + balanced OT）为候选升级路径，系统分须可精确分解、锚须绑定预测时可得状态（#89）**——过 #27/#14 双基准 + triple_gate 方可称 alpha（#91）；CSI300 RankIC 0.0773 非净超额。

> ⚠️ **约束 #191**（§13.30.4，arXiv:2612.17441）：**基准构造须防前视——按全序列最大值归一化会编码未来**——须审计我方等权对照基准是否存在同类前视（#172/#89）；relation state 作 exposure 须显式化倾斜强度/方向（#180）。

> ⚠️ **约束 #192**（§13.30.5，arXiv:2612.21695）：**capitalflow 新候选——A股相对订单簿（RelaLOB）须分离 movement 与 direction、匹配复杂度到报价动态**——过 #89/#90/#27，未过维持 EXCLUDED。

> ⚠️ **约束 #193**（§13.30.6，arXiv:2612.19340）：**资金流代理须显式建模价格冲击反身性（做市商是否从订单推断）**——naive 额/量当方向信号会误判自身冲击；预注册实验为 #173 可识别性门提供模板，维持 EXCLUDED。

> ⚠️ **约束 #194**（§13.30.7，arXiv:2612.19711）：**capitalflow 合成须采「被动基线 + 动作响应分解 + action gate 保持 no-action 不变」结构，报 no-action drift**——过 #90/#27，未过维持 EXCLUDED。

> ⚠️ **约束 #195**（§13.30.8，arXiv:2612.19063）：**A股新高/尖峰动量原始梯度须经 PIT 价格/市值/换手/行业控制后方可评估**——控制后消失或转负者维持淘汰或 SAMPLE_INSUFFICIENT，不得据原始 gradient 破格准入（#175/#14/#180）。
> ⚠️ **约束 #196**（§13.31.1，arXiv:2612.31420）：**多分辨率价格路径信号（APS 类）为准入候选而非 alpha**——须先过 OHLC-only 强基线增量门（#166），并在沪深300 市值加权 + 成分等权双基准下同时过 `triple_gate_admission`；**必须显式报告 size/等权暴露约束是否绑定**（论文自陈等权效应更强源于小市值暴露），不得把等权倾斜读作因子 alpha（#14/#172/#180/#91）。
> ⚠️ **约束 #197**（§13.31.2，arXiv:2612.39081）：**窗口边界读数翻转须审计继承权重与再平衡成本**——期末权重被下一评价期继承，相同业绩可因继承权重不同而作相反决策；250/600/1000 日窗口结论差异须显式报告这两个混淆源，不得凭单窗口边界读数宣布因子死亡或新生（#161/#98/#177）。
> ⚠️ **约束 #198**（§13.31.3，arXiv:2612.38654）：**因子准入须给 Neutral / Pro / Contra 三向规格范围并盲化评判**——只报最优单规格判 `EXPLORATORY`；搜索策略数（非种子数）入账；读过历史结论的 agent 不得独立评判该因子（#50/#157/#140/#93）。实证基率：5% 水平已发表 92% 显著、盲法 Neutral 68%、Pro 96%，Contra 推翻几乎所有已发表显著性。
> ⚠️ **约束 #199**（§13.31.4，arXiv:2612.39817）：**条件因子模型可用 RKHS 核载荷替代固定线性载荷**（非线性模拟中距无噪收益比 IPCA 近最多 4.4 倍），但因子数须由 trace norm 自动选择，且 value/quality/size 重构序列须过 #89/#185 PIT 审计 + #93 冻结裁判 + #108 after-cost 基准 + triple_gate，拟合误差改善不构成组合 alpha（#141/#145/#91）。
> ⚠️ **约束 #200**（★本周 capitalflow 口径重点，§13.31.5，arXiv:2612.36065）：**真实逐股资金流已就位后，capitalflow 的治理动作是「流质量过滤 + 等权倾斜剥离」而非再造合成净流代理**——用「撤单量↔近期挂单量匹配」识别瞬时单（fleeting orders）并以 `d/(Q-s)` 队列位置影响加权，替代固定队列比例启发式；须与原始 `netamount` 做正交化归因（#43）、绑定市值加权 + 成分等权双基准（#14/#180），并报 L10 截断/快照合并灵敏度；A股 L2 逐笔撤单标签不可得须本地验证可识别性（#173），过 #90 厚尾 + triple_gate 前维持 RETIRED（ew_tilt_only），不得称已解决（呼应 #95/#100/#193/#194）。
> ⚠️ **约束 #201**（§13.31.6，arXiv:2612.30728）：**非平稳下先判「变化是否逆转最优行动」再决定更新速度**——仅收益幅度漂移 ⇒ 用长窗/等权集成、勿频繁换因子；最优行动逆转 ⇒ 按 #101 衰减时钟重验并过 #32 配对前瞻门才换模；自适应策略必须对比买入持有/live 强基准（该文自适应 +22% 仍低于买入持有），禁止把"会适应"读作 alpha（#146/#91）。
> ⚠️ **约束 #202**（§13.31.7，arXiv:2612.37019）：**PIT 小幅泄漏在短样本下统计不可检出（检出 R²≈0.0529% 的泄漏需单指数约 46 年）⇒ 以结构性时间锁替代事后检验**——另类数据/重构序列须绑定「只准入决策时点前训练/发布版本 + 哈希链留痕 + 覆盖偏差再加权」；LM 交易 agent 相对 PIT 模型 OOS 多损 18.9pp alpha，故 `value`/`quality`/`size` 重构序列及新浪 `netamount` 全单分类口径须标注置信度边界、禁入实盘库（#89/#158/#165/#185）。
> ⚠️ **约束 #203**（§13.31.8，arXiv:2612.33508）：**文本/LM 表征因子须剥离公司身份与自身动量成分，并报相对标准因子的无条件 alpha**——无显著无条件 alpha 者仅作风险解释轴，不得进打分器或 sizer；滚动收益训练的情绪探针漂移主要来自公司身份与自身动量（重叠半样本 0.248 vs 无重叠公司 0.062），价格复述句按 #162 过滤（#43/#132/#165/#91）。



## 版本历史

| 版本 | 日期 | 变更说明 |
|------|------|---------|
| v2.29.0 | 2026-12-27 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-12-21~12-25 公告，q-fin recent 118 篇扫描、读 12 篇摘要选 8 篇成 8 节）：新增 §13.31 — §13.31.1 APS 多分辨率价格路径信号(2612.31420)★★正面候选、§13.31.2 周期评价继承权重与再平衡成本(2612.39081)、§13.31.3 盲法 AI 复现规格范围(2612.38654)★★、§13.31.4 核条件因子模型(2612.39817)、§13.31.5 L2 队列位置/瞬时单过滤→capitalflow 口径分离(2612.36065)★、§13.31.6 非平稳自适应行动逆转判据(2612.30728)、§13.31.7 EARTH PIT 结构性时间锁(2612.37019)、§13.31.8 LM 表征共同风险因子(2612.33508)；新增约束 #196–#203。**§14.4 真实归因记录刷新**：2026-12-26 回灌（窗口 2024-07-09~2026-12-25，600 日/25 期）经 `--no-refresh --dry-run` 重跑 **12/12 一致率 100%**——**admitted=[amihud]、retired=12、excluded={}（口径缺口清零）**；★ 结构性转折：capitalflow 由新浪 MoneyFlow 逐股历史（300/300 覆盖）补齐，转为真实数据下 `ew_tilt_only` 淘汰（cap_ok=true/ew_ok=false），治理从补数升级为流质量过滤+等权倾斜剥离(#200)；volume 从准入翻回淘汰；amihud 250 日窗口失败 ⇒ 仅 1/3 确认、WINDOW_FRAGILE 延续、不写入实盘库（同步 frontmatter 版本 2.28.0→2.29.0） |
| v2.28.0 | 2026-12-20 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-12-14~12-18 公告，q-fin recent 115 篇扫描、读 10 篇摘要选 8 篇成 8 节）：新增 §13.30 — §13.30.1 评价选择造 edge(2612.17389)★★本周核心护栏、§13.30.2 预测排名≠税后(2612.23048)、§13.30.3 LEXICON 可解释因子(2612.23417)★★正面候选、§13.30.4 RRST 关系状态+基准前视(2612.17441)★★、§13.30.5 RelaLOB A股相对订单簿补 capitalflow(2612.21695)、§13.30.6 价格冲击反身性补 capitalflow(2612.19340)、§13.30.7 PAR-FM 被动/动作分解补 capitalflow(2612.19711)、§13.30.8 A股尖峰持续性对治 new_high(2612.19063)；新增约束 #188–#195。**§14.4 真实归因记录刷新**：2026-12-19 回灌（窗口 2024-07-02~2026-12-18，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 **12/12 一致率 100%**——**admitted=[volume]（从 ew_tilt_only 回到严格双基准全过的真实准入：cap_lo=0.005/p=0.004、ew_lo=0.0026/p=0.007、long_block_ci_lo=0.0003>0、ew_tilt_only=false）**、retired=11（amihud/size 基线 ci_lo 转负完整淘汰、new_high 维持 SAMPLE_INSUFFICIENT）、excluded=[capitalflow]；引擎冒烟 BEAT=True/LAG=False（同步 frontmatter 版本 2.27.0→2.28.0） |
| v2.27.0 | 2026-12-13 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-12-07~12-11 公告，q-fin recent 98 篇扫描、读 8 篇摘要成 8 节）：新增 §13.29 — §13.29.1 GovE2E tilt 强度/方向双空间治理(arXiv:2612.12578)★★对治 ew_tilt_only、§13.29.2 回测路径 FoSR/SoFR 反应性(arXiv:2612.13072)★、§13.29.3 edge vs miscalibration 前瞻分解(arXiv:2612.08019)★★对治"基线通过≠edge"、§13.29.4 指数再平衡可预测流补 capitalflow(arXiv:2612.11507)★★、§13.29.5 买卖单信息传导代理补 capitalflow(arXiv:2612.16128)★、§13.29.6 LLM 金融 PIT 三层泄漏审计综述(arXiv:2612.13003)★、§13.29.7 中国公司 ROE 符号不对称持续性(arXiv:2612.08059)★对治 quality/value、§13.29.8 风险度量不变性(arXiv:2612.08778)★对治 volatility/idio_vol；新增约束 #180–#187。**§14.4 真实归因记录刷新**：2026-12-12 回灌（窗口 2024-06-25~2026-12-11，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 **12/12 一致率 100%**——**admitted=[]（连续第二周空准入）**、retired=12、excluded=[capitalflow]；★本周核心形态 `BASELINE_PASS_STRICT_FAIL`：amihud/size 基线门通过（net_edge 0.1654/0.1641、baseline_passed=true）但严格门长块 CI 下界 -0.0001、周期双基准不显著 → 淘汰，`failure_reasons=[]` 不等于通过；volume 延续 ew_tilt_only；new_high/momentum_lr 16 期样本不足（同步 frontmatter 版本 2.26.0→2.27.0） |
| v2.25.0 | 2026-11-29 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-11-23~11-29，q-fin recent 93 篇扫描、读 20 篇摘要选 8 篇成 8 节）：新增 §13.27 — §13.27.1 图网络残差因子 GIDF(arXiv:2611.34209)★正面候选、§13.27.2 新闻 embedding 信息含量分解→后视审计(arXiv:2611.33458)★、§13.27.3 A股 K线 vs 技术指标无增量(arXiv:2611.30584)、§13.27.4 逐预测不确定性≠regime 检测器→可检测性界(arXiv:2611.27992)★、§13.27.5 econophysics 特征 ablation 无贡献(arXiv:2611.27616)、§13.27.6 MaxVar 外部分组清洗协方差(arXiv:2611.30843)、§13.27.7 marked INAR + rough Hawkes 强度带补 capitalflow 方法论(arXiv:2611.29565)★、§13.27.8 Wasserstein 半径只定价有效广度(arXiv:2611.30046)；新增约束 #164–#171。**§14.4 真实归因记录刷新**：2026-11-28 回灌（窗口 2024-06-11~2026-11-27，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 **12/12 一致率 100%**——**admitted=[amihud]（连续四周空准入后首次回到准入，恰为上周 #161 标记的同一边界案例：long_block_ci_lo -0.0→0.0 符号翻转）**、retired=11、excluded=[capitalflow]；★执行 #161 三窗口复核（上周 TODO）：250 日样本不足淘汰 / 600 日通过 / 1000 日受 600 日公共面板限制无法独立检验 ⇒ 仅 1/3 确认，如实记录准入但标 `WINDOW_FRAGILE` 延续、门控不放宽、严禁写入实盘库（约束 #171）。§13.27.5 leak-free ablation 无贡献为 capitalflow 维持 EXCLUDED 再添反向护栏（同步 frontmatter 版本 2.24.0→2.25.0） |
| v2.26.0 | 2026-12-06 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-11-30~12-04 公告，q-fin recent 130 篇扫描、读 10 篇摘要选 8 篇成 8 节）：新增 §13.28 — §13.28.1 基准构造空洞审计(arXiv:2611.40781)★本周核心护栏（解释 trend/volume/momentum `ew_tilt_only`）、§13.28.2 结算披露可识别性门(arXiv:2612.01108)★capitalflow、§13.28.3 印刷流预指定网格全败(arXiv:2612.02319)★capitalflow、§13.28.4 技术分析前提预注册(arXiv:2612.02302)★对治 new_high 样本不足、§13.28.5 FinRegimeBench 协议时段敏感性(arXiv:2611.39172)★对治 amihud 边界翻转、§13.28.6 QuantCortex 归因会计审计(arXiv:2611.39297)、§13.28.7 LLM 趋势外推前瞻检验(arXiv:2612.04972)、§13.28.8 因子载荷对秩线性(arXiv:2612.04009)★形状诊断；新增约束 #172–#179。**§14.4 真实归因记录刷新**：2026-12-05 回灌（窗口 2024-06-18~2026-12-04，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 **12/12 一致率 100%**——**admitted=[]（零因子跑赢沪深300）**、retired=12、excluded=[capitalflow]；★两种形态：new_high 全统计门过但 16<20 期 → `SAMPLE_INSUFFICIENT`（非跑赢亦非证伪）、amihud 上周边界准入本周全数转负 → #171 实证兑现、撤销观察资格（#176）。capitalflow 收敛为「可识别性门 + 预指定门」准入前门槛，维持 EXCLUDED（同步 frontmatter 版本 2.25.0→2.26.0） |
| v2.24.0 | 2026-11-22 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-11-16~11-20 公告，q-fin recent 84 篇扫描、读 12 篇摘要选 8 篇成 8 节）：新增 §13.26 — §13.26.1 Auto-Alpha 自主因子研究三审准入(arXiv:2611.25732)★、§13.26.2 91 篇 LLM 交易论文预注册证据审计→六行披露最小集(arXiv:2611.18934)★、§13.26.3 NoLBERT-Calls 无后视文本因子检验协议(arXiv:2611.19849)★、§13.26.4 承诺型重构的 capitalflow 事件型代理(arXiv:2611.25762)★、§13.26.5 marked Hawkes 订单流强度置信带(arXiv:2611.20839)、§13.26.6 训练窗口选择可翻转结论→窗口稳健性(arXiv:2611.23126)★、§13.26.7 Roll's R²：flow 变量 OOS 解释力<10%(arXiv:2611.22277)、§13.26.8 EWMA-PC1 与等权基准仅差 0.24pp(arXiv:2611.20363)★；新增约束 #156–#163。**§14.4 真实归因记录刷新**：2026-11-21 回灌（窗口 2024-06-03~2026-11-20，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 **12/12 一致率 100%**——**admitted=[]（连续第四周零因子跑赢沪深300，自接入以来最长空准入）**、retired=12、excluded=["capitalflow"]；★本周结构变化：**首次出现单约束边界性淘汰**——amihud `cap_ok/ew_ok/周期聚合全过`（cap_p=0.009、ew_p=0.011），唯一失败项 `long_block_ci_lo=-0.0`(p=0.03) ⇒ 按新 #161 记 `WINDOW_FRAGILE` 进观察名单（非准入、门控不放宽）；volume 仍 `ew_tilt_only`、size 双口径失败。★呼应：§13.26.6 证明窗口选择可翻转结论、§13.26.8 反证等权基准不可放宽、§13.26.2 给出证据基率（51% 不计成本、仅 9% 多重性调整）、§13.26.7 以 flow 变量解释力<10% 支撑 capitalflow 维持 EXCLUDED（同步 frontmatter 版本 2.23.0→2.24.0） |
| v2.23.0 | 2026-11-15 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-11-09~11-15，q-fin recent 扫描选 8 篇成 8 节）：新增 §13.25 — §13.25.1 PIMOT 价格冲击代理补 capitalflow 缺口★优先(arXiv:2611.17247)、§13.25.2 全球季节异象因子类(arXiv:2611.15657)、§13.25.3 个性-市场异质响应细化 idio_vol(arXiv:2611.15646)、§13.25.4 意外规模事件因子(arXiv:2611.15747)、§13.25.5 约束感知组合评估(arXiv:2611.16540)、§13.25.6 Esscher 信息流本质厘定(arXiv:2611.16129)、§13.25.7 共动≠信息护栏(arXiv:2611.16657)、§13.25.8 删失拍卖价格补数管道补 capitalflow 缺口★优先(arXiv:2611.16992)；新增约束 #148–#155（#148/#155 专指 capitalflow 价格冲击代理/删失补数管道）。**§14.4 真实归因记录复核更新**：2026-11-14 回灌数据（窗口 2024-05-27~2026-11-13，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 triple_gate 12/12 一致率 100%——**admitted=[]（连续第三周零因子跑赢沪深300）**、retired=12（volume/size 基线 ci_lo>0 但严格口径不通过、amihud 维持淘汰）、excluded=["capitalflow"]；★本周呼应：§13.25.7 共动≠信息 与 §13.25.3 异质响应共同解释 12 因子严格门控下集体失败，§13.25.1/§13.25.8 推进 capitalflow 缺口双补数路线（PIMOT 价格冲击代理 + 删失尾部插补管道），维持 EXCLUDED（同步 frontmatter 版本 2.22.0→2.23.0） |
| v2.22.0 | 2026-11-08 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-11-02~11-08，q-fin recent 99 篇扫描选 8 篇成 8 节）：新增 §13.24 — §13.24.1 anytime-valid 晋升检验为严格 triple_gate 背书(arXiv:2611.03384)、§13.24.2 PanelGP 条件因子模型优于 IPCA(arXiv:2611.04040)、§13.24.3 监督式日内聚合改善 RV 预测(arXiv:2611.07287)、§13.24.4 张量 LOB 预测 FI-2010 SOTA(arXiv:2611.02866)、§13.24.5 钱包身份感知订单流补 capitalflow 缺口★优先(arXiv:2611.05218)、§13.24.6 Specification LASSO 含×size 交互非线性规格(arXiv:2611.03391)、§13.24.7 时序非平稳 rank reversal 三分解解释因子集体失败(arXiv:2611.04116)、§13.24.8 collision-aware 组合层降拥挤回撤(arXiv:2611.03453)；新增约束 #140–#147（#144 专指 capitalflow 身份感知订单流 on-chain 方法论验证）。**§14.4 真实归因记录复核更新**：2026-11-07 回灌数据（窗口 2024-05-20~2026-11-06，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 triple_gate 12/12 一致率 100%——**admitted=[]（连续第二周零因子跑赢沪深300）**、retired=12（amihud/size 维持淘汰）、excluded=["capitalflow"]；★本周呼应：§13.24.1 anytime-valid 检验为严格门控背书、§13.24.7 非平稳 rank reversal 三分解机理解释 12 因子集体失败（miscalibrated aggressiveness 骤升），与 #101 alpha 寿命 / #91 过门控≠edge 同向；capitalflow 缺口推进到身份感知订单流（on-chain 方法论验证，A股无 L4 数据须走本土路线），维持 EXCLUDED（同步 frontmatter 版本 2.21.0→2.22.0） |
| v2.21.0 | 2026-11-01 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-10-24~10-31，q-fin recent 94 篇扫描选 8 篇成 8 节）：新增 §13.23 — §13.23.1 文本情绪强基准纪律(arXiv:2610.39636)、§13.23.2 中国 A股 HFT active exact-match 订单流代理补 capitalflow 缺口★优先(arXiv:2610.33400)、§13.23.3 state-dependent Hawkes 订单放置+库存惩罚(arXiv:2610.37324)、§13.23.4 queue-sensitive propagator 被动冲击校准+queue-weighted OFI 补 capitalflow 缺口★优先(arXiv:2610.38442)、§13.23.5 Det-MASO 多智能体 log-det 多样性惩罚因子生成(arXiv:2610.34936)、§13.23.6 SAE 分散化正则≠alpha(arXiv:2610.39205)、§13.23.7 SIS/SVS 双向系统性风险+识别谦逊(arXiv:2610.37487)、§13.23.8 简单组合 baseline 闸门(arXiv:2610.36491)；新增约束 #132–#139（#133/#135 专指 capitalflow A股订单流代理+queue-weighted OFI）。**§14.4 真实归因记录复核更新**：2026-10-31 回灌数据（窗口 2024-05-13~2026-10-30，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 triple_gate 12/12 一致率 100%——**admitted=[]（零因子跑赢沪深300，自接入以来首次）**、retired=12（含上周双准入 amihud/size 本周掉出）、excluded=["capitalflow"]；★本周最显著变化：amihud/size 双因子掉出准入，实证再印证 #101 alpha 经济寿命；本周 arXiv 多为证据纪律/护栏（文本无增量/简单胜复杂/分散化≠alpha），呼应"当前窗口无因子可准入须持续重验"的治理结论 |
|------|------|---------|
| v2.20.0 | 2026-10-24 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-10-19~10-23，q-fin recent 77 篇扫描选 8 篇成 8 节）：新增 §13.22 — §13.22.1 机构流跟随+北向净流补 capitalflow 缺口★优先(arXiv:2610.31141)、§13.22.2 LOB 基础模型 OFI 可解码 R²≈0.59 补 capitalflow 缺口★优先(arXiv:2610.28753)、§13.22.3 LOB-Impact 参与率冲击校准指数 0.63–1.21(arXiv:2610.27100)、§13.22.4 OrderFlowDiT 全字段 LOB 评估(arXiv:2610.22727)、§13.22.5 LOBGrad 理论 OOS 保证(arXiv:2610.25495)、§13.22.6 竞争做市 Nash 价差地板(arXiv:2610.30891)、§13.22.7 LineageEvo lineage-aware LLM 因子挖掘 CSI500(arXiv:2610.29663)、§13.22.8 NoLBERT 新闻主题防后视弱信号(arXiv:2610.22745)；新增约束 #124–#131（#124/#125 专指 capitalflow 真实源北向净流+OFI）。**§14.4 真实归因记录复核更新**：2026-10-24 回灌数据（窗口 2024-05-06~2026-10-23，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 triple_gate 12/12 一致率 100%——admitted=["amihud","size"]、retired=10（含上周唯一准入的 volume 本周掉出）、excluded=["capitalflow"]；★本周显著变化（与上周逆转）：量能放大 volume 掉出准入、非流动性 amihud 新晋+小市值 size 重回，双因子准入，实证再印证 #101 alpha 经济寿命（同步 frontmatter 版本 2.19.0→2.20.0）。本周主题：真实数据源+微观结构实证补 capitalflow 缺口 + 执行冲击校准 + 因子挖掘/文本因子证据纪律延续（lineage-aware/防后视）★；护栏类（§13.22.3/4/5/6/8）核心价值是证据纪律非新 alpha |
| v2.19.0 | 2026-10-18 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-10-12~10-18，q-fin recent 87 篇扫描选 8 篇成 8 节）：新增 §13.21 — §13.21.1 因果基础模型市场冲击去混淆补 capitalflow 缺口★优先(arXiv:2610.12537)、§13.21.2 Hawkes 三阶结构辨识拒伪流(arXiv:2610.19428)、§13.21.3 LOB 路径不可逆性 ordering increment 流方向性(arXiv:2610.16151)、§13.21.4 回测-实盘 parity 守卫★(arXiv:2610.21846)、§13.21.5 文献引导 LLM 符号因子挖掘(arXiv:2610.14959)、§13.21.6 实现高频 expectile CARE 尾部风险(arXiv:2610.13446)、§13.21.7 regime 检测贝叶斯决策阈值(arXiv:2610.20366)、§13.21.8 RL 机制审计冻结策略+DP 最优偏离(arXiv:2610.21867)；新增约束 #116–#123（#116 专指 capitalflow 因果去混淆、#119 专指回测-实盘 parity）。**§14.4 真实归因记录复核更新**：2026-10-17 回灌数据（窗口 2024-04-24~2026-10-16，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 triple_gate 12/12 一致率 100%——admitted=["volume"]、retired=11（含上周准入的 size 本周掉出）、excluded=["capitalflow"]；★本周显著变化：量能放大 volume 替代小市值 size 成为唯一跑赢因子（size 严格长块/bootstrap CI 下界转负），实证印证 #101 alpha 经济寿命（同步校正 frontmatter 版本漂移 2.17.0→2.19.0）。本周主题：因果市场冲击补 capitalflow 缺口 + 流信号结构辨识 + 证据纪律延续（回测-实盘 parity / RL 机制审计）★ + 尾部风险 expectile / regime 决策阈值；护栏类（§13.21.4/8）核心价值是证据纪律非新 alpha |
| v2.18.0 | 2026-10-11 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-10-05~10，q-fin recent 104 篇扫描选 8 篇成 8 节）：新增 §13.20 — §13.20.1 组合感知因子挖掘基准契约(arXiv:2610.06947)、§13.20.2 市场冲击因果 all-pass 传播子补 capitalflow 缺口★优先(arXiv:2610.11691)、§13.20.3 残差学习深化神经资产定价(arXiv:2610.09613)、§13.20.4 RL 执行解析基准诊断(arXiv:2610.03598)、§13.20.5 regime 连续潜应力坐标(arXiv:2610.05740)、§13.20.6 Wasserstein expectile 组合(arXiv:2610.11917)、§13.20.7 reward-penalty CVaR(arXiv:2610.09246)、§13.20.8 相关采样误差 proxy 排序信息量(arXiv:2610.08194)；新增约束 #108–#115（#109 专指 capitalflow 因果传播子、#115 呼应代理选取防过度校正）。**§14.4 真实归因记录复核更新**：2026-10-10 回灌数据（窗口 2024-04-17~2026-10-09，600 日/25 期）经 `factor_attribution.py --no-refresh --dry-run` 重跑 triple_gate 12/12 一致率 100%——admitted=["size"]、retired=11、excluded=["capitalflow"]，与上周结论一致（size 小市值溢价持续有效，net_edge=0.2179、p_gt0=0.006）。本周主题：因子挖掘基准纪律 + 市场冲击微观基础补 capitalflow 缺口 + 证据纪律延续（RL 须基准诊断/regime 须连续/proxy 须防过度校正）★ + 尾部风险组合升级（expectile/reward-penalty CVaR）；护栏类（§13.20.4/5/8）核心价值是证据纪律非新 alpha |
| v2.17.0 | 2026-10-04 | SkillEvolver 周度自进化 + 真实归因复核（arXiv 2026-09-28~10-04，q-fin recent 25 篇扫描选 8 篇成 8 节）：新增 §13.19 — §13.19.1 订单流构成异质性补 capitalflow 缺口★优先(arXiv:2610.01897)、§13.19.2 alpha 经济寿命 KL 证据→衰减时钟(arXiv:2610.01115)、§13.19.3 条件信息可接纳+look-ahead 硬定理(arXiv:2610.00147,原 2026-09-10)、§13.19.4 RL 执行共谋稳健性检查(arXiv:2610.00619)、§13.19.5 regime 感知 RL 交易混合先验(arXiv:2610.01325)、§13.19.6 证据审计 claim-level verdict(arXiv:2610.01348)、§13.19.7 双向拍卖价格发现基桩(arXiv:2610.01562)、§13.19.8 搜索摩擦再平衡(arXiv:2610.00998)；新增约束 #100–#107（#100 专指 capitalflow 流构成、#101 呼应 alpha 寿命/#91）。**§14.4 真实归因记录复核更新**：2026-10-03 回灌数据（窗口 2024-04-15~2026-09-30，600 日/25 期）经 `factor_attribution.py --no-refresh` 重跑 triple_gate 12/12 一致率 100%——admitted=["size"]、retired=11、excluded=["capitalflow"]，与上周结论一致（size 小市值溢价持续有效）。本周主题：资金流微观结构 + 证据纪律升级（alpha 有寿命/条件信息须可接纳/RL 执行须共谋校验/审计审证据）★ + RL regime 交易 / 搜索摩擦再平衡；护栏类（§13.19.2/3/4/6）核心价值是证据纪律非新 alpha |
| v2.16.0 | 2026-09-27 | SkillEvolver 周度自进化 + 真实归因接入（arXiv 2026-09-21~25，q-fin pastweek 74 篇扫描选 8 篇成 8 节）：新增 §13.18 — §13.18.1 时序验证不可能三角守恒律(arXiv:2609.29530)、§13.18.2 冻结裁判 LLM 因子挖掘 propose-don't-judge(arXiv:2609.27051)、§13.18.3 横截面预测稀释/正 IC 边际 β 准入(arXiv:2609.26303)、§13.18.4 流动性感知合成资金流代理补 capitalflow 缺口★优先(arXiv:2609.25617)、§13.18.5 回撤调制不变性控制(arXiv:2609.23272)、§13.18.6 半离散 OT 尾部不可信护栏 SDOT(arXiv:2609.27785,本周重发原 2026-08-17)、§13.18.7 成本敏感在线窗口 Fixed Share/Hedge(arXiv:2609.29887)、§13.18.8 集中市场主动配置 SDD(arXiv:2609.27113)；新增约束 #92–#99（#95 专指 capitalflow 替代口径、#99 呼应本周 size 准入）；**§14.4 新增真实归因记录（WQUANT 周度回灌）**：本周 admitted=["size"]、retired=11、excluded=["capitalflow"]，governance triple_gate 重跑 12/12 一致率 100%。本周主题：证据纪律升级（验证守恒律+冻结裁判）+ 信号库工程化（共享目标稀释）+ capitalflow 缺口补数（流动性感知代理）★ + 风险机器精化（回撤不变性/OT 尾部/成本敏感窗口/集中市场 PM）；护栏类（§13.18.1/2/6）核心价值是证据纪律非新 alpha |
| v2.14.0 | 2026-09-13 | SkillEvolver 周度自进化（arXiv 2026-09-07~11，pastweek ~50 篇扫描选 8 篇成 8 节，提交日 09-06~09-10 与 §13.15 窗口无重叠）：新增 §13.16 — §13.16.1 订单流 regime 变点检测 BOCPD(arXiv:2609.07989)、§13.16.2 ALM-GARCH 非对称长记忆方差(arXiv:2609.06422)、§13.16.3 ESFM 共同损失严重度因子(arXiv:2609.10587)、§13.16.4 信号相关性 vs PnL 相关性非可识别性(arXiv:2609.09588)、§13.16.5 椭圆最优二元比例差区间 EO CI(arXiv:2609.10865)、§13.16.6 市场信息联合极值网络 JEAM(arXiv:2609.11575)、§13.16.7 regime 切换下稳健深度 RL 做市(arXiv:2609.11614)、§13.16.8 EVaR 风险平价 parity(arXiv:2609.11905)；新增约束 #81–#88。本周主题：推断严格性 + 尾部/regime 风险机器精化（ESFM 为唯一带正 alpha 证据的候选；4 篇升级 regime/尾部/执行风险机器；2 篇为相关性推断与比例推断护栏） |
| v2.15.0 | 2026-09-20 | SkillEvolver 周度自进化 + 因子治理补完（arXiv 2026-09-14~20，q-fin recent 50 篇扫描选 8 篇成 8 节，提交日 09-14~09-17）：新增 §13.17 — §13.17.1 look-ahead/PIT 基准(arXiv:2609.20554)、§13.17.2 高维因子模型 PCA 误差下界(arXiv:2609.20550)、§13.17.3 厚尾因子流 m-out-of-n bootstrap(arXiv:2609.18750)、§13.17.4 分离信号库堆积/饱和/联合谱(arXiv:2609.17609)、§13.17.5 过门控≠技能(arXiv:2609.14859)、§13.17.6 无模型被动执行 Shadow-PPOV(arXiv:2609.18019)、§13.17.7 超越粗糙波动率 GLE 解耦记忆/scaling(arXiv:2609.20293,本周重发原7月)、§13.17.8 传染网络 Ising/救助敏感性(arXiv:2609.17415,本周重发原7月)；**§14 因子治理新增第 7 项能力「跑赢基准淘汰门控」`triple_gate_admission`**，补完 §13.9.2 承诺的"beats-CSI300"因子淘汰机制（G1 超额收益 stationary-bootstrap CI>0、G2 净超额>0、G3 衰减检验；已 by `factor_governance.py` 自测验证：跑赢因子准入、跑输因子淘汰）；新增约束 #89–#91。本周主题：信号库工程化纪律 + 证据诚实护栏 + 执行/波动率鲁棒性（§13.17.4 库成长准则为正面方法论核心，其余多为护栏/等价替代） |
| v2.13.0 | 2026-09-09 | WQUANT 实盘反补（signal-attribution 契约）：新增 §16 观点/复盘类信号源的证据验证契约（可证伪 record → 独立行情源事后 label → Wilson CI 基率诚实 → 独立维度归因 → 样本≥30 才准入）；新增约束 #80（观点/复盘/LLM 判断源接入前必须过本契约，未过只能软确认）；参照实现 WQUANT signal_attribution.py |
| v2.0.0 | 2026-07-01 | SkillEvolver + Loop 演化：新增 4-Layer 评分框架（萌芽/量价/结构/确认）、否决项规则、期货/衍生品 OI 数据说明、4-Layer config 示例、S_appendix 双层结构 |
| v2.1.0 | 2026-07-11 | SkillEvolver 演化（arXiv:2607.05291）：新增波动率预测模块 `volatility_forecaster.py`，实现 Log-HAR + TTM 等权集成（带 TTM 缺失优雅回退与 Mincer-Zarnowitz 重校准），接入 `MultiFactorScorer` 为可选 `volatility` 维度分数（config 驱动，默认关闭） |
| v2.2.0 | 2026-07-11 | SkillEvolver 演化（arXiv:2607.06690）：新增无分布不确定性量化模块 `uncertainty_quantification.py`，实现依赖感知移动块自助法 CI（tsbootstrap 主路径 + 纯numpy回退）、split-conformal 预测半宽、仓位置信度映射与风控闸门（CI跨零则否决），接入 `MultiFactorScorer` 为可选 `confidence`/`ci_low`/`ci_high`/`edge_significant`/`risk_scale` 字段（config 驱动，默认关闭） |
| v2.3.0 | 2026-07-18 | SkillEvolver 周度自进化（arXiv 2026-07-14~18）：新增 6 篇本周论文集成 — §13.8.1 成本感知多期配置(arXiv:2607.15195)、§13.8.2 基率诚实方向显著性(arXiv:2607.12248)、§13.8.3 去噪相关广度因子(arXiv:2607.10297)、§13.8.4 特征向量旋转危机领先指标(arXiv:2607.11935)、§13.8.5 厚尾风险闸门(arXiv:2607.10810)、§13.8.6 新闻情绪另类因子(arXiv:2607.13968)；新增约束 #14–#18 |
| v2.5.0 | 2026-07-25 | SkillEvolver 周度自进化（arXiv 2026-07-20~24，64 篇扫描选 6）：新增 §13.9 — §13.9.1 趋势跟随谱质量诊断与成本最优 span(arXiv:2607.19497)、§13.9.2 三闸门因子准入(arXiv:2607.20093)、§13.9.3 Brier+Winkler 校准评分乘子(arXiv:2607.16229)、§13.9.4 非对称波动 CVaR 配置与度量分歧标记(arXiv:2607.16450)、§13.9.5 TDA 拓扑分散化+保留滞回换仓(arXiv:2607.21170)、§13.9.6 回测取证清单 audit_checklist(arXiv:2607.19453+2607.20168)；新增约束 #25–#30；修正 frontmatter 版本号漂移（v2.4.0 时未同步） |
| v2.6.0 | 2026-08-02 | SkillEvolver 周度自进化（arXiv 2026-07-27~31，76 篇扫描选 8 篇成 7 节）：新增 §13.10 — §13.10.1 特征驱动协方差 CD-DFM 与零样本标的接入(arXiv:2607.24410)、§13.10.2 早期预警事件异质性护栏（**部分回撤 §13.8.4** 的领先指标定位，arXiv:2607.27070）、§13.10.3 Shadow-Before-Swap 前瞻门控换模/换因子(arXiv:2607.28577)、§13.10.4 有效样本量闸门 ESS 与 INSUFFICIENT_EVIDENCE 判定(arXiv:2607.27544)、§13.10.5 区间相干性投影 KQSP(arXiv:2607.26792)、§13.10.6 被动市场冲击与未成交风险(arXiv:2607.28323)、§13.10.7 A股羊群拥挤度 + 市场对齐情绪 RL(arXiv:2607.27063+2607.28127)；新增约束 #31–#37（其中 #31 为对 #16 的修订） |
| v2.7.0 | 2026-08-10 | SkillEvolver 周度自进化（arXiv 2026-08-04~10，92 篇扫描选 8 篇成 7 节）：新增 §13.11 — §13.11.1 共形 Kelly 区间宽度仓位 + 诚实 OOS 崩塌(arXiv:2608.01494)、§13.11.2 MINGLE 因子暴露相似度建图(arXiv:2608.06618)、§13.11.3 非高斯长记忆回撤预算 T^(H−1/2) 标度(arXiv:2608.00127)、§13.11.4 认证型 Wasserstein 分布鲁棒配置(arXiv:2608.07032)、§13.11.5 预测差 Shapley 归因(arXiv:2608.04547)、§13.11.6 情绪分类≠收益可预测护栏(arXiv:2608.04200)、§13.11.7 板块嵌入横截面异质性 + 知情流/龙虎榜席位持续性(arXiv:2608.05755+2608.04373)；新增约束 #38–#44。本周主题：不确定性→仓位、共动→结构、锐利→稳健（证据纪律贯穿：共形 Kelly OOS 崩塌 / 情绪 IC 无一显著 / 预测差归因） |
| v2.8.0 | 2026-08-11 | SkillEvolver 演化（FTS 差距矩阵 L1-L4×T1/T2/T3 对标）：新增 §15 FTS 差距矩阵映射：能力演进路线 — §15.1 实时成本监控与冲击成本实证标定、§15.2 自动重校准触发器、§15.3 在线学习护栏、§15.4 ML 组合层范围边界、§15.5 另类数据准入边界；新增约束 #45–#46。本周主题：实盘反馈→重校准→在线学习闭环作为第三类治理对象（与 §14 因子治理并列），并以 scope boundary 防 ML 组合器/另类数据范围蔓延 |
| v2.9.0 | 2026-08-16 | SkillEvolver 周度自进化（arXiv 2026-08-10~16，约 120 篇扫描选 8 篇成 8 节 + 1 护栏）：新增 §13.12 — §13.12.1 regime 路由波动率集成(arXiv:2608.12251)、§13.12.2 校准期覆盖部署闸门(arXiv:2608.12259)、§13.12.3 解耦 alpha/beta 触发+认知协方差收缩(arXiv:2608.12283)、§13.12.4 规范满足回测验证(arXiv:2608.10410)、§13.12.5 部门间失衡监控(arXiv:2608.12023)、§13.12.6 下谱同步因子(arXiv:2608.09641)、§13.12.7 FOMC 预公告波动闸门(arXiv:2608.10693)、§13.12.8 分类边界邻近监控(arXiv:2608.12634)；+ 护栏 §13.12 TSI 同步态(arXiv:2608.10788)；新增约束 #47–#54。本周主题：波动率集成回归(regime路由+部署期校准)、信号解耦、回测可取性证明、结构网络、准入边界 |
| v2.10.0 | 2026-08-23 | SkillEvolver 周度自进化（arXiv 2026-08-17~23，pastweek ~50+ 篇扫描选 8 篇成 8 节）：新增 §13.13 — §13.13.1 可解释 Itô 签名路径特征(arXiv:2608.18120)、§13.13.2 共动结构重构速率(arXiv:2608.20020)、§13.13.3 表征拥挤与惯例多重性(arXiv:2608.18299)、§13.13.4 跨资产粗糙波动率标尺(arXiv:2608.16749)、§13.13.5 CVaR 状态依赖非对称再配置(arXiv:2608.20179)、§13.13.6 LLM 校准可行性检查点护栏(arXiv:2608.20304)、§13.13.7 M3 微观结构反事实压力仿真(arXiv:2608.19227)、§13.13.8 自监督辅助任务稳定 RL(arXiv:2608.15841)；新增约束 #55–#62。本周主题：可解释/结构特征 + 证据完整性闸门（签名/重构速率/表征拥挤为透明特征，跨资产粗糙 vol/CVaR 非对称升级风险机器，校准可行性/微观仿真/稳定RL 为诊断或护栏） |
| v2.11.0 | 2026-08-30 | SkillEvolver 周度自进化（arXiv 2026-08-24~28，pastweek ~60+ 篇扫描选 9 篇成 9 节 + 2 护栏/校准护栏）：新增 §13.14 — §13.14.1 MinervaScore 回测稳健性评级(arXiv:2608.23808)、§13.14.2 KellyBoost 增长最优树组合(arXiv:2608.23393)、§13.14.3 环路增益矩阵再平衡稳定性(arXiv:2608.22768)、§13.14.4 广义二次风险 Markowitz(arXiv:2608.24449)、§13.14.5 期权隐含崩盘 regime 闸门(arXiv:2608.26115)、§13.14.6 系统性风险多重图神经网络(arXiv:2608.27295)、§13.14.7 跨 regime 贝叶斯信号搜索(arXiv:2608.27076)、§13.14.8 时序相关随机矩阵谱护栏(arXiv:2608.23944)、§13.14.9 同日方向基准护栏(arXiv:2608.26106)；新增约束 #63–#71。本周主题：回测证据纪律升级 + 增长最优/广义风险配置 + 再平衡与系统性稳定监控 + 谱/区间校准护栏 |
| v2.12.0 | 2026-09-06 | SkillEvolver + Loop 周度自进化（arXiv 2026-08-31~09-04，pastweek 50 篇扫描选 8 篇成 8 节）：新增 §13.15 — §13.15.1 agentic 量化交易工作流综述(arXiv:2608.31041)、§13.15.2 熵因子模型稳健复制(arXiv:2609.03552)、§13.15.3 小盘含权神经协方差收缩(arXiv:2608.30446)、§13.15.4 订单流长记忆指数(arXiv:2609.02525)、§13.15.5 VRP 卖 Put 去风险(arXiv:2609.01183)、§13.15.6 披露 beta regime 条件 LLM(arXiv:2609.02900)、§13.15.7 诚实评估结构化无前视+搜索 deflation 护栏(arXiv:2608.27734)、§13.15.8 IlliQaR 流动性尾部(arXiv:2609.00943)；新增约束 #72–#79。本周主题：agentic 工作流纪律 + 稳健因子/协方差主干 + 诚实评估（证据纪律延续） | SkillEvolver 周度自进化（arXiv 2026-08-24~28，pastweek ~60+ 篇扫描选 9 篇成 9 节 + 2 护栏/校准护栏）：新增 §13.14 — §13.14.1 MinervaScore 回测稳健性评级(arXiv:2608.23808)、§13.14.2 KellyBoost 增长最优树组合(arXiv:2608.23393)、§13.14.3 环路增益矩阵再平衡稳定性(arXiv:2608.22768)、§13.14.4 广义二次风险 Markowitz(arXiv:2608.24449)、§13.14.5 期权隐含崩盘 regime 闸门(arXiv:2608.26115)、§13.14.6 系统性风险多重图神经网络(arXiv:2608.27295)、§13.14.7 跨 regime 贝叶斯信号搜索(arXiv:2608.27076)、§13.14.8 时序相关随机矩阵谱护栏(arXiv:2608.23944)、§13.14.9 同日方向基准护栏(arXiv:2608.26106)；新增约束 #63–#71。本周主题：回测证据纪律升级 + 增长最优/广义风险配置 + 再平衡与系统性稳定监控 + 谱/区间校准护栏
| v2.4.0 | 2026-07-24 | SkillEvolver + Loop 演化（FTS 文章派生）：新增因子治理模块 `scripts/factor_governance.py`，实现 6 项工程化能力——契约先行(TypedDict)+原子持久化、三级评估链(L1回测/L2经济逻辑/L3多重检验)、走航验证(Walk-forward)、因子衰减检验(Decay Test)、熔断机制(Circuit Breaker)、正交化(去冗余)；接入 `scoring_engine`(正交化)、`signal_generator`(熔断网关)、`backtest`(走航/衰减报告)，全部 config 驱动默认关闭；SKILL.md 新增 §14 与约束 #19–#24 |
| v1.x | 2026-06 | 初始版本：6-Category 多因子评分框架，支持 A股/港股/美股，含 2026 arXiv 研究集成 |

---

**To use this skill:** Ask WorkBuddy to "build a multi-factor scoring trading system", "create a factor-based stock selection model", or "implement a quantitative trading strategy with momentum, technical, and fundamental factors".
