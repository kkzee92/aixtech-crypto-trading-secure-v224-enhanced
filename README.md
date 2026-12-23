# Automated Cryptocurrency Trading Information System v224 Enhanced

**Paper-only / Educational / Research-oriented system. No live trading.**

Enhanced automated cryptocurrency trading *information* system featuring:
- Strengthened zero-trust cyber and data security architecture with multi-factor anomaly detection and audit-friendly design
- Multi-factor adaptive trading strategies tailored per asset class with refined indicator proxies (RSI-like, volume-price confluence, regime detection)
- Multi-timeframe confluence approximations and relative strength proxies
- Advanced input validation, sanitization, and resilience in data layer

**No real order placement, no withdrawals, no API keys required for basic operation.** All outputs are informational signals only.

Builds upon v223, prior versions, and research frameworks referencing zeekiankok92 patterns.

## Key Enhancements in v224

- Refined multi-factor scoring in strategies: momentum + volume confirmation + regime filter + confluence boost
- Proxy indicators for RSI-style overbought/oversold, volume divergence, multi-horizon trend strength
- Enhanced anomaly detection with additional integrity checks (market cap consistency, extreme volume)
- Improved data fetcher resilience and User-Agent for v224
- Expanded security documentation covering supply-chain and data feed threat models
- Modular indicators utilities for future expansion
- Better structured outputs and optional verbosity

## Asset Class Strategies

- **BTC**: Multi-horizon trend following with volume confirmation, regime adaptation, and confluence scoring
- **ETH**: Momentum plus relative strength approximation vs majors, with overbought/oversold filters
- **Altcoins**: Mean-reversion with volatility regime filters, correlation awareness proxies, and liquidity checks
- **Stablecoins**: Depeg detection, peg stability monitoring, and anomalous volume flags
- **DeFi tokens**: Liquidity/volume confluence with protocol risk flags and momentum filters

## Security Architecture

See `src/security/README.md` for details. Core principles:
- Zero-trust for all external data
- Least privilege modular components
- No hardcoded secrets
- Multi-factor anomaly flagging before signal generation
- Audit-friendly structured outputs
- Input sanitization to prevent injection

## Structure

```
/
├── src/
│   ├── security/
│   │   ├── validator.py
│   │   ├── anomaly.py
│   │   └── README.md
│   ├── strategies/
│   │   ├── base.py
│   │   ├── btc.py
│   │   ├── eth.py
│   │   ├── alt.py
│   │   ├── stable.py
│   │   └── defi.py
│   ├── data/
│   │   └── fetcher.py
│   ├── utils/
│   │   └── indicators.py
│   └── main.py
├── config/
│   └── settings.example.yaml
├── tests/
│   └── test_basic.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Setup & Usage

```bash
pip install -r requirements.txt
python -m src.main --asset BTC
python -m src.main --asset ETH --symbol ethereum --verbose
```

## Disclaimer

This is for educational and research purposes only. Cryptocurrency trading involves substantial risk of loss. This system does not provide financial advice or trading recommendations. Past performance is not indicative of future results. Always conduct your own research (DYOR) and consult professionals. The authors are not liable for any losses.

Inspired by secure software engineering practices and AI-agent harness patterns.
