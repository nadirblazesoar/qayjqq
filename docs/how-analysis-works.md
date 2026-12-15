# How Poly Weather Analyzer Works

> This guide explains the data flow, probability model, confidence score, scenarios, and analytical assumptions behind the project.

## Contents

- [System Objective](#system-objective)
- [Data Collection](#data-collection)
- [Event Parsing](#event-parsing)
- [Location Resolution](#location-resolution)
- [Forecast Normalization](#forecast-normalization)
- [Uncertainty Estimation](#uncertainty-estimation)
- [Temperature Brackets](#temperature-brackets)
- [Probability Calculation](#probability-calculation)
- [Market Probability](#market-probability)
- [Pricing Edge](#pricing-edge)
- [Expected Value](#expected-value)
- [Confidence Score](#confidence-score)
- [Scenario Analysis](#scenario-analysis)
- [Sensitivity Analysis](#sensitivity-analysis)
- [Important Assumptions](#important-assumptions)
- [Future Improvements](#future-improvements)

---

## System Objective

The system estimates the probability distribution of a target-day temperature and compares that distribution with Polymarket outcome prices.

The central analytical question is:

> How does the probability assigned by a weather ensemble differ from the probability implied by the prediction market?

The analyzer does not attempt to prove that either system is always correct. Instead, it quantifies their disagreement.

---

## Data Collection

### Polymarket Gamma API

The Gamma API provides:

- Event ID
- Event title
- Event slug
- Description
- Resolution source
- Start and end dates
- Outcome markets
- Yes and No prices
- Liquidity
- Volume
- Bid and ask prices
- Last trade price
- CLOB token IDs

### Polymarket CLOB API

The CLOB API provides historical token-price observations when available.

Historical prices help answer:

- Has the market recently moved?
- Which bracket gained probability?
- Did weather updates produce a price reaction?
- Is the current price an outlier relative to recent trading?

### Weather APIs

Each weather provider is converted into a common forecast record:

```json
{
  "source": "Provider name",
  "model": "model_identifier",
  "maximum_c": 29.1,
  "minimum_c": 23.4,
  "low_c": 27.8,
  "high_c": 30.4
}
```

This common structure allows different providers to be combined.

---

## Event Parsing

The analyzer extracts the city from titles such as:

```text
Highest temperature in Shanghai on September 10?
```

It also reads the event date from:

- `eventDate`
- `endDate`
- A date embedded in the title

Temperature outcomes are usually identified by `groupItemTitle`.

Examples:

```text
25°C or below
26°C
27°C
28°C
29°C
30°C
34°C or higher
```

---

## Location Resolution

The location name is passed to the Open-Meteo geocoding API.

The response includes:

- Canonical location name
- Country
- Administrative region
- Latitude
- Longitude
- Time zone
- Elevation

The time zone is important because daily maximum temperature must be calculated using the target location's calendar day rather than UTC.

### Resolution-station warning

The geocoded city center may not match the official market resolution station.

For example, a market may resolve using an airport station outside the city center. Differences can arise from:

- Urban heat effects
- Elevation
- Coastal influence
- Distance from the city center
- Station exposure
- Observation timing

Exact station matching should be preferred whenever station metadata is available.

---

## Forecast Normalization

Different providers return different structures:

| Provider Type | Typical Structure |
|---|---|
| Daily forecast | One daily maximum and minimum |
| Hourly forecast | Hourly temperatures aggregated to a daily maximum |
| Ensemble forecast | Many forecast members for each hour |
| Official forecast | Human-adjusted or national-service forecast periods |

The data layer converts these formats into Celsius.

Hourly forecast values are filtered using the target location's local date. The highest valid hourly temperature becomes the source's daily maximum estimate.

---

## Uncertainty Estimation

Each source needs both a forecast center and an uncertainty estimate.

The project derives a source standard deviation from its lower and upper interval:

\[
\sigma_s
=
\frac{|U_s-L_s|}{3.92}
\]

The denominator `3.92` approximates the width of a 95% normal interval:

\[
U_s-L_s \approx 3.92\sigma_s
\]

A lower bound is applied so that a source cannot become unrealistically certain.

When an interval is unavailable, the configured default is used:

```text
DEFAULT_TEMPERATURE_SIGMA=1.5
```

---

## Temperature Brackets

Markets resolved to whole degrees need continuous probability boundaries.

### Exact whole-degree bracket

For a `29°C` outcome:

\[
28.5 \le T < 29.5
\]

### Lower tail

For `25°C or below`:

\[
T < 25.5
\]

### Upper tail

For `34°C or higher`:

\[
T \ge 33.5
\]

This method maps a continuous forecast distribution to whole-degree observations.

---

## Probability Calculation

Each source is approximated by a normal distribution:

\[
T_s \sim \mathcal{N}(\mu_s,\sigma_s^2)
\]

where:

- \(\mu_s\) is the source's forecast maximum
- \(\sigma_s\) is the source's estimated uncertainty

For an interval \([a,b)\), the source probability is:

\[
P_s(a \le T < b)
=
\Phi\left(\frac{b-\mu_s}{\sigma_s}\right)
-
\Phi\left(\frac{a-\mu_s}{\sigma_s}\right)
\]

The combined model probability is a mixture across sources:

\[
P_{\text{ensemble}}
=
\frac{1}{S}
\sum_{s=1}^{S}P_s
\]

The probabilities are normalized across listed outcomes:

\[
\widehat{P}_i
=
\frac{P_i}{\sum_j P_j}
\]

Normalization makes the modeled outcome set sum to one.

---

## Market Probability

Each temperature outcome is represented by a binary Yes/No market.

The Yes price is interpreted as the raw market-implied probability:

\[
P_{\text{market,raw}} = \text{Yes price}
\]

The analyzer normalizes the Yes prices across all event outcomes:

\[
\widehat{P}_{\text{market},i}
=
\frac{P_{\text{market},i}}
{\sum_j P_{\text{market},j}}
\]

Normalization compensates for small inconsistencies across separate binary books.

It does not eliminate:

- Bid-ask spread
- Fees
- Stale orders
- Thin liquidity
- Execution costs

---

## Pricing Edge

The probability edge is:

\[
E_i
=
\widehat{P}_{\text{model},i}
-
\widehat{P}_{\text{market},i}
\]

### Interpretation

| Edge | Meaning |
|---:|---|
| \(E_i > 0\) | Model assigns more probability than the market |
| \(E_i \approx 0\) | Model and market approximately agree |
| \(E_i < 0\) | Market assigns more probability than the model |

A positive edge is not automatically a trade recommendation.

The difference may be caused by:

- Model bias
- Incorrect geocoding
- Resolution-station differences
- Unmodeled weather behavior
- Market information not included in the APIs
- Forecast update timing
- Liquidity distortions

---

## Expected Value

The simplified expected-value ratio is:

\[
EV_i
=
\frac{P_{\text{model},i}}
{Price_{\text{Yes},i}}
-1
\]

If the model probability is 20% and the Yes price is 10%:

\[
EV = \frac{0.20}{0.10}-1 = 1.0
\]

The displayed value is `+100%`.

This calculation does not include execution costs or payout timing. It is best treated as a screening metric rather than a final return estimate.

---

## Confidence Score

The confidence score combines four components.

### Source coverage

More independent forecast sources increase coverage.

\[
C_{\text{source}}
=
\min\left(\frac{S}{7},1\right)
\]

### Model agreement

Lower disagreement increases confidence.

\[
C_{\text{agreement}}
=
e^{-D/2.5}
\]

where \(D\) is the standard deviation of source maximum-temperature forecasts.

### Outcome concentration

A stronger leading probability produces a higher concentration component.

\[
C_{\text{concentration}}
=
\max_i P_{\text{model},i}
\]

### Uncertainty quality

Lower average source uncertainty increases this component.

\[
C_{\text{uncertainty}}
=
e^{-\overline{\sigma}/4}
\]

### Combined score

\[
C
=
100
\left(
0.30C_{\text{source}}
+
0.30C_{\text{agreement}}
+
0.25C_{\text{concentration}}
+
0.15C_{\text{uncertainty}}
\right)
\]

### Confidence labels

| Score | Label |
|---:|---|
| 80–100 | Very high |
| 65–79.99 | High |
| 50–64.99 | Moderate |
| 35–49.99 | Low |
| Below 35 | Very low |

The score measures internal model conditions. It is not a historical accuracy guarantee.

---

## Scenario Analysis

The analyzer creates three scenarios:

| Scenario | Temperature | Weight |
|---|---:|---:|
| Cool | Ensemble mean minus ensemble uncertainty | 20% |
| Base | Ensemble mean | 60% |
| Hot | Ensemble mean plus ensemble uncertainty | 20% |

Each scenario is mapped to its corresponding market bracket.

Scenario analysis provides an intuitive view of which outcome wins if the forecast shifts colder or warmer.

---

## Sensitivity Analysis

A prediction can appear strong only because of a specific uncertainty assumption.

The sensitivity model varies:

- Forecast bias from approximately `-3°C` to `+3°C`
- Standard deviation from approximately `0.5°C` to `4°C`

For each pair of assumptions, it recalculates the selected outcome's probability edge.

### Reading the sensitivity chart

| Pattern | Interpretation |
|---|---|
| Large stable positive region | Edge survives many assumptions |
| Narrow positive region | Edge is fragile |
| Rapid sign changes | Small forecast changes alter the conclusion |
| Mostly negative region | Market generally assigns more probability |
| Strong uncertainty dependence | Distribution width drives the result |

The sensitivity chart is one of the most important safeguards against overconfidence.

---

## Important Assumptions

### Normality

Source temperature uncertainty is approximated with a normal distribution. Real forecast errors may be:

- Skewed
- Heavy-tailed
- Regime dependent
- Seasonally biased
- Location dependent

### Source independence

Several providers may rely on the same underlying numerical models. Averaging providers does not necessarily create independent evidence.

### Equal weighting

The mixture currently gives comparable influence to available normalized forecast sources. A calibrated system should weight sources using historical performance.

### Stable uncertainty

Source uncertainty is estimated from intervals or defaults. True uncertainty changes with:

- Forecast horizon
- Weather regime
- Geography
- Season
- Model initialization
- Observation station

### Resolution precision

Half-degree boundaries assume whole-degree rounding. The actual resolution procedure must be confirmed from the event rules.

---

## Future Improvements

A stronger production model could add:

1. Exact station coordinates
2. Station elevation correction
3. Historical source-bias calibration
4. Forecast-horizon-dependent uncertainty
5. Model-family deduplication
6. Bayesian source weighting
7. Heavy-tailed forecast distributions
8. Time-series forecast revisions
9. Proper scoring-rule backtesting
10. Market fee and spread modeling
11. Order-book execution simulation
12. Automated station observation tracking

> The current system is designed as a transparent research framework. Its modular structure makes each assumption replaceable.

---

📡 Signals: [free trading signals — daily picks](https://194-242-56-10.sslip.io/m/gh)
