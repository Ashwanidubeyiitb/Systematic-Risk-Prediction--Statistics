# Macro Variables aur Events: Quick Summary (Hinglish)

## 🎯 MACRO VARIABLES (6 Variables)

### 1. **USD/INR Exchange Rate**
- **Kya hai:** 1 Dollar = kitne rupees (e.g., ₹83)
- **Kyun:** IT companies ko directly affect (exports dollar mein)
- **Update:** Daily (real-time)
- **Sector connections:**
  - IT Sector → USD/INR: **weight = 0.9** (bahut high)
  - Oil & Gas → USD/INR: **weight = 0.7** (high)

### 2. **Crude Oil Prices**
- **Kya hai:** Global oil price (USD per barrel)
- **Kyun:** India oil importer hai, Oil & Gas sector directly affected
- **Update:** Daily
- **Sector connections:**
  - Oil & Gas → Crude Oil: **weight = 0.95** (extremely high)

### 3. **India VIX**
- **Kya hai:** Market ka fear gauge (0-100)
- **Kyun:** Market sentiment, Financial Services ko affect
- **Update:** Daily (real-time)
- **Sector connections:**
  - Financial Services → VIX: **weight = 0.8** (high)

### 4. **Gold Prices**
- **Kya hai:** Gold price (₹ per gram)
- **Kyun:** Safe-haven asset, crisis mein investors shift hote hain
- **Update:** Daily
- **Sector connections:**
  - Moderate connections (0.5-0.6)

### 5. **RBI Repo Rate**
- **Kya hai:** RBI ka interest rate (~6.5%)
- **Kyun:** Banking sector directly affected (lending rates)
- **Update:** Monthly (8 times/year - RBI meetings)
- **Sector connections:**
  - Financial Services → Repo Rate: **weight = 0.9** (very high)
  - Auto → Repo Rate: **weight = 0.7** (high)

### 6. **CPI Inflation**
- **Kya hai:** Consumer price change (%)
- **Kyun:** Purchasing power, FMCG sector affected
- **Update:** Monthly
- **Sector connections:**
  - FMCG → CPI: **weight = 0.7** (high)

---

## 🔗 SECTOR-MACRO CONNECTIONS

### Connection Type: `sensitive_to`
**Direction:** Sector → Macro (Sector is sensitive to Macro)

### Weight Range:
- **0.9-0.95:** Bahut high sensitivity (strong connection)
- **0.7-0.9:** High sensitivity
- **0.5-0.7:** Moderate sensitivity

### Examples:
```
IT Sector → USD/INR:        0.9  (bahut high - exports dollar mein)
Financial → Repo Rate:      0.9  (bahut high - lending rates)
Oil & Gas → Crude Oil:     0.95 (extremely high - direct link)
Auto → Repo Rate:          0.7  (high - loans depend on rates)
```

---

## ⏰ UPDATE MECHANISM

### Daily Updates:
- USD/INR, Crude Oil, VIX, Gold → **Daily** (real-time)

### Monthly Updates:
- Repo Rate → **Monthly** (8 times/year - RBI meetings)
- CPI Inflation → **Monthly** (around 12th of each month)

### Important:
- **Macro VALUES:** Dynamic (update daily/monthly)
- **Connection WEIGHTS:** Static (0.5-0.95, based on economic theory, don't change)

### In Analysis:
- Rolling window: 120 days (6 months)
- Step size: 5 days (weekly update)
- Macro values: Forward-filled to daily frequency

---

## 📅 EVENTS (5 Major Events)

### 1. **2013 Taper Tantrum**
- **Date:** May 2013
- **Kya hua:** US Fed ne QE reduce karne ka signal diya
- **Impact:** FII outflows, Rupee crash, Market crash
- **Most Affected:** Financial Services (weight = 0.8)

### 2. **2016 Demonetization**
- **Date:** Nov 2016
- **Kya hua:** ₹500/₹1000 notes ban
- **Impact:** Cash shortage, Consumption drop
- **Most Affected:** Real Estate (weight = 0.9)

### 3. **2018 IL&FS Crisis**
- **Date:** Sep 2018
- **Kya hua:** IL&FS default, NBFC crisis
- **Impact:** Credit crunch, Real Estate collapse
- **Most Affected:** Financial Services (weight = 0.95)

### 4. **2020 COVID-19** (Primary Case Study)
- **Date:** Mar 2020
- **Kya hua:** Global pandemic, lockdown
- **Impact:** Market crash (-40%), GDP contraction
- **Most Affected:** All Sectors (weight = 0.8-0.9)
- **Key Metrics:**
  - λ₁: 25 → 67 (168% spike)
  - Correlation: 0.30 → 0.75 (250% surge)
  - Early warning: 21 days before crash

### 5. **2022 Russia-Ukraine War**
- **Date:** Feb 2022
- **Kya hua:** War, sanctions, oil price spike
- **Impact:** Oil prices surge, inflation
- **Most Affected:** Oil & Gas (weight = 0.9, actually benefited)

---

## 🔗 EVENT CONNECTIONS

### Connection Type: `impacts`
**Direction:** Event → Entity (Event impacts Entity)

### Weight Range:
- **0.9-0.95:** Very high impact
- **0.7-0.9:** High impact
- **0.5-0.7:** Moderate impact
- **0.3-0.5:** Low impact
- **Negative:** Benefited (e.g., Pharma during COVID = -0.3)

### Examples:
```
COVID → Financial Services:  0.9  (very high)
COVID → Auto:                0.9  (very high)
COVID → IT:                  0.6  (moderate)
COVID → Pharma:             -0.3  (benefited - negative weight)

IL&FS → Financial Services: 0.95 (extremely high)
Demonetization → Real Estate: 0.9 (very high)
```

---

## ⏰ EVENT UPDATES

### Properties:
- **Date:** Fixed (event start date)
- **Duration:** Event period (e.g., COVID: Mar-May 2020)
- **Impact Score:** Static (based on historical analysis)
- **Affected Entities:** Pre-defined

### Important:
- **Events are STATIC:** Once defined, don't change
- **Impact weights:** Based on:
  1. Historical return analysis
  2. Economic theory
  3. Empirical evidence

### Dynamic Aspect:
- Can detect **NEW events** using:
  - λ₁ spike detection
  - Correlation surge
  - Early warning signals

---

## 📊 COMPLETE CONNECTION STRUCTURE

```
LAYER HIERARCHY:

Stock Layer (131 nodes)
    ↓ belongs_to (weight = 1.0)
Sector Layer (16 nodes)
    ↓ sensitive_to (weight = 0.5-0.95)
Macro Layer (6 nodes)
    ↑ impacts (weight = 0.3-0.95)
Event Layer (5 nodes)
```

### Example Pathway:
```
Crude_Oil (Macro, Daily Update)
  → sensitive_to (weight = 0.95)
Oil & Gas Sector
  → belongs_to (weight = 1.0)
ONGC Stock
```

### Contagion Pathway:
```
COVID_Crisis (Event, Static)
  → impacts (weight = 0.9)
Financial_Services (Sector)
  → belongs_to (weight = 1.0)
HDFC, ICICI (Stocks)
  → correlates_with (weight = 0.75)
Other Banking Stocks
```

---

## 🎯 KEY TAKEAWAYS

### Macro Variables:
1. **6 variables:** USD/INR, Crude Oil, VIX, Gold, Repo Rate, CPI
2. **Updates:** Daily (4) + Monthly (2)
3. **Connection weights:** Static (0.5-0.95, economic theory)
4. **Macro values:** Dynamic (update with new data)

### Events:
1. **5 events:** Taper Tantrum, Demonetization, IL&FS, COVID, Russia-Ukraine
2. **Static:** Once defined, don't change
3. **Impact weights:** Based on historical analysis (0.3-0.95)
4. **Can detect new events:** Using early warning signals

### Connections:
- **Sector → Macro:** `sensitive_to` (0.5-0.95)
- **Event → Entity:** `impacts` (0.3-0.95)
- **Direction matters:** Sector sensitive to Macro, Event impacts Entity

### Updates:
- **Macro values:** Daily/Monthly
- **Connection weights:** Static (economic theory)
- **Events:** Static (historical)
- **Stock correlations:** Dynamic (rolling window, every 5 days)

---

## 📈 VISUAL SUMMARY

### Macro Variables:
| Variable | Update | Key Sector | Max Weight |
|----------|--------|------------|------------|
| USD/INR | Daily | IT (0.9) | 0.9 |
| Crude Oil | Daily | Oil & Gas (0.95) | 0.95 |
| VIX | Daily | Financial (0.8) | 0.8 |
| Gold | Daily | Moderate | 0.6 |
| Repo Rate | Monthly | Banking (0.9) | 0.9 |
| CPI | Monthly | FMCG (0.7) | 0.7 |

### Events:
| Event | Date | Most Affected | Max Weight |
|-------|------|---------------|------------|
| Taper Tantrum | 2013 | Financial | 0.8 |
| Demonetization | 2016 | Real Estate | 0.9 |
| IL&FS | 2018 | Financial | 0.95 |
| COVID-19 | 2020 | All Sectors | 0.9 |
| Russia-Ukraine | 2022 | Oil & Gas | 0.9 |

---

**Sab kuch clear hai? Agar koi aur detail chahiye ho to batao!** 🚀

