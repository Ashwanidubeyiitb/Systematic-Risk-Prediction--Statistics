# Macro Variables aur Events: Complete Explanation

## PART 1: MACRO VARIABLES (6 Variables)

---

## 🎯 6 Macro Variables Kya Hain?

### 1. **USD/INR Exchange Rate**
- **Kya hai:** Dollar ka price rupees mein (e.g., 1 USD = 83 INR)
- **Kyun important:** 
  - IT sector ko directly affect karta hai (exports dollar mein milte hain)
  - Import-dependent companies (Oil, Electronics) ko affect karta hai
  - FII flows (Foreign Investment) ko influence karta hai
- **Source:** FRED Database, RBI
- **Update frequency:** Daily (real-time)

### 2. **Crude Oil Prices (Brent)**
- **Kya hai:** Global oil price (USD per barrel)
- **Kyun important:**
  - India oil importer hai (80% import)
  - Oil & Gas sector directly affected
  - Transportation costs affect (Auto, Logistics)
  - Inflation ko drive karta hai
- **Source:** FRED, Bloomberg
- **Update frequency:** Daily

### 3. **India VIX (Volatility Index)**
- **Kya hai:** Market ka fear gauge (0-100 scale)
- **Kyun important:**
  - Market sentiment ko capture karta hai
  - High VIX = High fear = Market crash risk
  - Financial Services sector ko directly affect karta hai
  - Early warning signal deta hai
- **Source:** NSE (National Stock Exchange)
- **Update frequency:** Daily (real-time)

### 4. **Gold Prices (INR)**
- **Kya hai:** Gold ka price rupees per gram
- **Kyun important:**
  - Safe-haven asset (crisis mein investors gold mein shift hote hain)
  - Inflation hedge
  - Jewelry sector ko affect karta hai
  - Market stress indicator
- **Source:** RBI, MCX
- **Update frequency:** Daily

### 5. **RBI Policy Rate (Repo Rate)**
- **Kya hai:** RBI ka interest rate (currently ~6.5%)
- **Kyun important:**
  - Banking sector ko directly affect karta hai (lending rates)
  - Auto, Real Estate (loan-dependent sectors) ko affect karta hai
  - Liquidity ko control karta hai
  - Economic growth ko influence karta hai
- **Source:** RBI (Reserve Bank of India)
- **Update frequency:** Monthly (RBI meetings - 8 times/year)

### 6. **Consumer Price Index (CPI) Inflation**
- **Kya hai:** Consumer goods ka average price change (%)
- **Kyun important:**
  - Purchasing power ko affect karta hai
  - FMCG sector ko directly affect karta hai
  - RBI policy decisions ko influence karta hai
  - Real returns ko impact karta hai
- **Source:** MOSPI (Ministry of Statistics), RBI
- **Update frequency:** Monthly

---

## 🔗 Sector-Macro Connections (Weights)

### Connection Type: `sensitive_to`
**Direction:** Sector → Macro (Sector is sensitive to Macro)

### Weight Range: 0.5 to 0.95
- **0.9-0.95:** Very high sensitivity (strong connection)
- **0.7-0.9:** High sensitivity (moderate-strong connection)
- **0.5-0.7:** Moderate sensitivity (weak-moderate connection)

---

## 📊 Detailed Sector-Macro Connections

### **Financial Services Sector:**
```
Financial Services → Repo_Rate:     weight = 0.9  (Very High)
Financial Services → GDP_Growth:    weight = 0.7  (High)
Financial Services → USD_INR:       weight = 0.5  (Moderate)
```

**Kyun:**
- Banking sector lending rates directly depend on Repo Rate
- GDP growth affects credit demand
- USD/INR affects foreign investments

---

### **Information Technology (IT) Sector:**
```
IT Sector → USD_INR:      weight = 0.9  (Very High)
IT Sector → GDP_Growth:   weight = 0.6  (Moderate-High)
```

**Kyun:**
- IT companies export services (revenue in USD)
- Strong rupee = lower revenue in INR
- Global GDP growth affects IT spending

---

### **Oil & Gas Sector:**
```
Oil & Gas → Crude_Oil_USD:  weight = 0.95  (Extremely High)
Oil & Gas → USD_INR:        weight = 0.7   (High)
```

**Kyun:**
- Directly linked to global oil prices
- USD/INR affects import costs

---

### **Automobile Sector:**
```
Auto → Repo_Rate:    weight = 0.7  (High)
Auto → IIP_Growth:   weight = 0.8  (High)
```

**Kyun:**
- Auto loans depend on interest rates
- Industrial Production (IIP) reflects demand

---

### **Pharmaceuticals Sector:**
```
Pharma → USD_INR:  weight = 0.6  (Moderate-High)
```

**Kyun:**
- Export-oriented (revenue in USD)
- Import raw materials (costs in USD)

---

### **Metals & Mining Sector:**
```
Metals → IIP_Growth:   weight = 0.8  (High)
Metals → GDP_Growth:   weight = 0.7  (High)
```

**Kyun:**
- Industrial demand drives metal prices
- GDP growth reflects economic activity

---

### **FMCG Sector:**
```
FMCG → CPI_Inflation:  weight = 0.7  (High)
FMCG → GDP_Growth:     weight = 0.6  (Moderate-High)
```

**Kyun:**
- Inflation affects consumer spending
- GDP growth affects purchasing power

---

## ⏰ Time Updates: Kaise Update Hota Hai?

### **Daily Updates:**
- USD/INR: Daily (market hours)
- Crude Oil: Daily
- India VIX: Daily (real-time during market hours)
- Gold: Daily

### **Monthly Updates:**
- RBI Repo Rate: 8 times/year (RBI meetings)
- CPI Inflation: Monthly (around 12th of each month)

### **In Our Analysis:**
- **Rolling Window:** T = 120 days (6 months)
- **Step Size:** 5 days (weekly update)
- **Macro values:** Forward-filled to daily frequency
  - Example: CPI (monthly) → same value for all days in that month

### **Dynamic Updates:**
- **Stock correlations:** Update every 5 days (rolling window)
- **Sector-macro weights:** Static (based on economic theory)
- **Macro values:** Update as new data arrives

**Note:** Sector-macro connection weights (0.5-0.95) are **static** (based on economic theory), but macro **values** (USD/INR, Oil prices) update daily/monthly.

---

## 📈 Macro-Macro Connections

Macro variables aapas mein bhi connected hain:

```
USD_INR ↔ Crude_Oil:    weight = 0.6  (Oil imports affect currency)
USD_INR ↔ India_VIX:    weight = 0.5  (Currency stress → volatility)
Repo_Rate ↔ CPI:         weight = 0.7  (RBI uses rates to control inflation)
Gold ↔ India_VIX:         weight = 0.4  (Safe-haven during volatility)
```

**Macro Layer Graph:**
- 6 nodes (macro variables)
- Fully connected (all macros connected to each other)
- Edge weights: 0.4-0.7 (moderate correlations)

---

## 🎯 PART 2: EVENTS (5 Major Events)

---

## 📅 5 Crisis Events Kya Hain?

### 1. **2013 Taper Tantrum**
- **Date:** May 2013 - September 2013
- **Kya hua:** US Federal Reserve ne QE (quantitative easing) reduce karne ka signal diya
- **Impact:**
  - FII outflows (foreign investors ne paise nikal liye)
  - Rupee crash (USD/INR 55 → 68)
  - Market crash (NIFTY -15%)
- **Affected Sectors:**
  - Financial Services (high impact: 0.8)
  - IT (moderate: 0.6)
  - All sectors (systemic: 0.5)

---

### 2. **2016 Demonetization**
- **Date:** November 8, 2016
- **Kya hua:** ₹500 aur ₹1000 notes ban (86% currency)
- **Impact:**
  - Cash shortage
  - Consumption drop
  - Real Estate crash
- **Affected Sectors:**
  - Real Estate (very high: 0.9)
  - FMCG (high: 0.7)
  - Banking (moderate: 0.6)
  - Auto (moderate: 0.6)

---

### 3. **2018 IL&FS Crisis**
- **Date:** September 2018
- **Kya hua:** IL&FS (Infrastructure Leasing & Financial Services) default
- **Impact:**
  - NBFC (Non-Banking Financial Companies) crisis
  - Credit crunch
  - Real Estate sector collapse
- **Affected Sectors:**
  - Financial Services (very high: 0.95)
  - Real Estate (very high: 0.9)
  - Banking (high: 0.8)
  - Infrastructure (high: 0.85)

---

### 4. **2020 COVID-19 Crash** (Primary Case Study)
- **Date:** March 2020 - May 2020
- **Kya hua:** Global pandemic, lockdown, economic shutdown
- **Impact:**
  - Market crash (NIFTY -40% in 1 month)
  - GDP contraction (-7.5%)
  - Unemployment surge
- **Affected Sectors:**
  - **All Sectors** (systemic: 0.8-0.9)
  - Pharma (positive: -0.3, actually benefited)
  - IT (moderate: 0.6, work-from-home helped)
  - Auto, Real Estate (very high: 0.9)

**Key Metrics:**
- λ₁ spike: 25 → 67 (168% increase)
- Average correlation: 0.30 → 0.75 (250% surge)
- Early warning: 21 days before crash

---

### 5. **2022 Russia-Ukraine War**
- **Date:** February 2022 - Ongoing
- **Kya hua:** War started, sanctions, oil price spike
- **Impact:**
  - Oil prices surge (Brent: $80 → $120)
  - Inflation spike
  - Currency pressure
- **Affected Sectors:**
  - Oil & Gas (very high: 0.9, actually benefited from high prices)
  - Metals (high: 0.7)
  - Auto (high: 0.7, input cost increase)
  - FMCG (moderate: 0.6, inflation impact)

---

## 🔗 Event Connections: Kaise Connect Hote Hain?

### Connection Type: `impacts`
**Direction:** Event → Entity (Event impacts Entity)

### Weight Range: 0.3 to 0.95
- **0.9-0.95:** Very high impact (directly affected)
- **0.7-0.9:** High impact (significantly affected)
- **0.5-0.7:** Moderate impact (moderately affected)
- **0.3-0.5:** Low impact (minimally affected)
- **Negative weights:** Benefited from event (e.g., Pharma during COVID)

---

## 📊 Event-Entity Connection Examples

### **COVID-19 Event:**
```
COVID_Crisis → Financial_Services:  weight = 0.9
COVID_Crisis → Auto:                weight = 0.9
COVID_Crisis → Real_Estate:          weight = 0.9
COVID_Crisis → IT:                   weight = 0.6
COVID_Crisis → Pharma:               weight = -0.3  (benefited)
COVID_Crisis → All_Sectors:          weight = 0.8  (systemic)
```

### **IL&FS Crisis Event:**
```
IL&FS_Crisis → Financial_Services:  weight = 0.95
IL&FS_Crisis → Real_Estate:          weight = 0.9
IL&FS_Crisis → Banking:              weight = 0.8
IL&FS_Crisis → Infrastructure:       weight = 0.85
```

### **Demonetization Event:**
```
Demonetization → Real_Estate:  weight = 0.9
Demonetization → FMCG:          weight = 0.7
Demonetization → Banking:       weight = 0.6
Demonetization → Auto:          weight = 0.6
```

---

## ⏰ Event Updates: Kaise Update Hota Hai?

### **Event Properties:**
- **Date:** Fixed (event start date)
- **Duration:** Event period (e.g., COVID: March-May 2020)
- **Impact Score:** Static (based on historical analysis)
- **Affected Entities:** Pre-defined (based on sector analysis)

### **In Our Analysis:**
- **Events are static:** Once defined, they don't change
- **Event impact weights:** Based on:
  1. Historical return analysis (how much sectors fell during event)
  2. Economic theory (which sectors should be affected)
  3. Empirical evidence (actual market data)

### **Dynamic Aspect:**
- **Event detection:** We can detect NEW events using:
  - λ₁ spike detection
  - Correlation surge
  - Early warning signals

---

## 🎯 Complete Connection Diagram

```
LAYER STRUCTURE:

Stock Layer (131 nodes)
    ↓ belongs_to (weight = 1.0)
Sector Layer (16 nodes)
    ↓ sensitive_to (weight = 0.5-0.95)
Macro Layer (6 nodes)
    ↑ impacts (weight = 0.3-0.95)
Event Layer (5 nodes)
```

### **Example Pathway:**
```
Crude_Oil (Macro) 
  → sensitive_to (weight = 0.95)
Oil & Gas Sector 
  → belongs_to (weight = 1.0)
ONGC Stock (Stock)
```

### **Contagion Pathway:**
```
COVID_Crisis (Event)
  → impacts (weight = 0.9)
Financial_Services (Sector)
  → belongs_to (weight = 1.0)
HDFC, ICICI (Stocks)
  → correlates_with (weight = 0.75)
Other Banking Stocks
```

---

## 📈 Summary Table

| Macro Variable | Update Frequency | Key Sectors | Max Weight |
|----------------|-----------------|-------------|------------|
| USD/INR | Daily | IT (0.9), Oil & Gas (0.7) | 0.9 |
| Crude Oil | Daily | Oil & Gas (0.95) | 0.95 |
| India VIX | Daily | Financial Services (0.8) | 0.8 |
| Gold | Daily | Jewelry, Safe-haven | 0.6 |
| Repo Rate | Monthly (8x/year) | Banking (0.9), Auto (0.7) | 0.9 |
| CPI Inflation | Monthly | FMCG (0.7) | 0.7 |

| Event | Date | Duration | Most Affected Sector | Max Weight |
|-------|------|----------|---------------------|------------|
| Taper Tantrum | May 2013 | 4 months | Financial Services | 0.8 |
| Demonetization | Nov 2016 | 6 months | Real Estate | 0.9 |
| IL&FS Crisis | Sep 2018 | 12 months | Financial Services | 0.95 |
| COVID-19 | Mar 2020 | 3 months | All Sectors | 0.9 |
| Russia-Ukraine | Feb 2022 | Ongoing | Oil & Gas | 0.9 |

---

## 🎯 Key Takeaways

1. **Macro Variables:**
   - 6 variables: USD/INR, Crude Oil, VIX, Gold, Repo Rate, CPI
   - Daily/Monthly updates
   - Sector connections: Static weights (0.5-0.95) based on economic theory
   - Macro values: Dynamic (update with new data)

2. **Events:**
   - 5 major events: Taper Tantrum, Demonetization, IL&FS, COVID, Russia-Ukraine
   - Static (once defined, don't change)
   - Impact weights: Based on historical analysis
   - Can detect new events using early warning signals

3. **Connections:**
   - Sector → Macro: `sensitive_to` (0.5-0.95)
   - Event → Entity: `impacts` (0.3-0.95)
   - Direction matters: Sector is sensitive to Macro, Event impacts Entity

4. **Updates:**
   - Macro values: Daily/Monthly
   - Connection weights: Static (economic theory)
   - Events: Static (historical)
   - Stock correlations: Dynamic (rolling window, every 5 days)

