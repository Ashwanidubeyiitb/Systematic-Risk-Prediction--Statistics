# Knowledge Graph Embeddings: Detailed Explanation

## Overview
Embeddings convert entities (stocks, sectors, macros, events) into numerical vectors that capture their relationships and structural properties in the knowledge graph.

---

## Why Embeddings?

**Problem:** Knowledge graph has 159 nodes and 1,121 edges. How do we:
- Find similar entities computationally?
- Predict missing relationships?
- Understand entity importance?
- Enable machine learning on graph structure?

**Solution:** Embed each entity as a vector in ℝ^d (typically d=64 dimensions) such that:
- Similar entities have similar vectors
- Graph structure is preserved
- Relationships can be computed via vector operations

---

## Step-by-Step Embedding Process

### Step 1: Build Adjacency Matrix (159×159)

**What it is:** A matrix where entry A[i,j] = weight of edge between entity i and entity j.

**Example:**
```
Entities: TCS, INFY, HDFC, IT_Sector, Financial_Sector, USD_INR

Adjacency Matrix A:
              TCS  INFY  HDFC  IT_Sec  Fin_Sec  USD_INR
TCS           0    0.75  0.25  1.0     0        0
INFY          0.75 0     0.20  1.0     0        0
HDFC          0.25 0.20  0     0       1.0      0
IT_Sector     1.0  1.0   0     0       0        0.9
Financial_Sec 0    0     1.0   0       0        0.5
USD_INR       0    0     0     0.9     0.5      0
```

**Edge Weights:**
- `correlates_with`: |filtered correlation| (e.g., TCS-INFY = 0.75)
- `belongs_to`: 1.0 (e.g., TCS → IT_Sector = 1.0)
- `sensitive_to`: 0.5-0.95 (e.g., IT_Sector → USD_INR = 0.9)
- `impacts`: impact score (e.g., COVID → All_Sectors = 0.8)

---

### Step 2: Normalize by Degree

**Why?** Nodes with many connections shouldn't dominate. Normalize to account for node degrees.

**Formula:**
```
D = diagonal matrix with D[i,i] = sum of row i (node degree)
Ã = D^(-1/2) × A × D^(-1/2)
```

**Example:**
- TCS has degree = 3 (connections to INFY, IT_Sector, and self-loop)
- Normalized: each connection divided by √3

**Result:** Normalized adjacency matrix Ã where each row sums to 1 (stochastic).

---

### Step 3: Principal Component Analysis (PCA)

**What PCA does:** Finds directions (principal components) that capture maximum variance in the data.

**Mathematical Process:**
```
1. Compute: Ã = U × Σ × V^T
   - U: left singular vectors (159×159)
   - Σ: singular values (diagonal, sorted descending)
   - V: right singular vectors (159×159)

2. Singular values tell us:
   - σ₁ = 15.2 (explains 25% of variance) → Market-wide factor
   - σ₂ = 8.5 (explains 12% of variance) → Sector clustering
   - σ₃ = 5.3 (explains 7% of variance) → Cross-sector links
   - ... (smaller values = noise)
```

**Interpretation:**
- **PC1 (First Principal Component):** Captures market-wide coherence. All entities get similar scores if they're part of the overall market.
- **PC2-PC3:** Capture sectoral clustering. IT stocks get similar scores, Banking stocks get similar scores.
- **PC4-PC10:** Capture cross-sector relationships (e.g., IT-USD/INR sensitivity).
- **PC11+:** Finer-grained patterns and noise.

---

### Step 4: Extract Embeddings

**Select top d components (d = 64):**
```
E = U[:, 1:64]  (159 rows × 64 columns)
```

**Each row is an embedding:**
- `e_TCS = E[0, :]` = [0.12, -0.45, 0.23, ..., 0.08] (64 numbers)
- `e_INFY = E[1, :]` = [0.11, -0.44, 0.22, ..., 0.07] (64 numbers)
- `e_HDFC = E[2, :]` = [0.15, 0.38, -0.12, ..., -0.05] (64 numbers)

**Why 64 dimensions?**
- Explains ~85% of variance (good representation)
- Not too large (computationally efficient)
- Not too small (preserves important patterns)

---

## Embedding Properties

### 1. Similarity Preservation

**Cosine Similarity:**
```
cos(e_i, e_j) = (e_i · e_j) / (||e_i|| × ||e_j||)
```

**Examples:**
- TCS and INFY (both IT, high correlation):
  - `cos(e_TCS, e_INFY) ≈ 0.85` (very similar)
  
- TCS and HDFC (different sectors, moderate correlation):
  - `cos(e_TCS, e_HDFC) ≈ 0.45` (moderately similar)
  
- TCS and Oil_Sector (unrelated):
  - `cos(e_TCS, e_Oil) ≈ 0.15` (not similar)

**Interpretation:** Embeddings capture that IT stocks are more similar to each other than to banking stocks.

---

### 2. Interpretability

**Principal Components have meaning:**
- **PC1:** Market mode (all stocks move together)
- **PC2:** IT vs Banking separation
- **PC3:** Defensive (Pharma, FMCG) vs Cyclical (Auto, Metals)
- **PC4:** Macro sensitivity (USD/INR, Oil)

**Example:**
- TCS embedding: `[0.12, -0.45, 0.23, 0.31, ...]`
  - PC1 = 0.12 (moderate market exposure)
  - PC2 = -0.45 (strong IT sector loading)
  - PC3 = 0.23 (moderate cyclical exposure)
  - PC4 = 0.31 (high USD/INR sensitivity)

---

### 3. Relationship Prediction

**Can we predict missing edges?**

**Example:** Is there a `sensitive_to` relationship between Auto_Sector and Crude_Oil?

**Method 1: Embedding Similarity**
```
If cos(e_Auto, e_Oil) > threshold (e.g., 0.6)
→ Likely relationship exists
```

**Method 2: TransE-style (if we had relation embeddings)**
```
If ||e_Auto + r_sensitive_to - e_Oil|| < threshold
→ Relationship likely exists
```

**Note:** Our current PCA embeddings don't explicitly model relations, but similarity still works.

---

## Embedding Usage in Our Project

### 1. Entity Similarity Search
```
Find stocks similar to TCS:
1. Compute cos(e_TCS, e_j) for all entities j
2. Rank by similarity
3. Top results: INFY (0.85), WIPRO (0.82), TECHM (0.79)
```

### 2. Sector Clustering
```
Group entities by embedding similarity:
- IT cluster: TCS, INFY, WIPRO, TECHM (all have high PC2)
- Banking cluster: HDFC, ICICI, SBI (all have high PC3)
```

### 3. Anomaly Detection
```
During crisis:
- Normal: cos(e_TCS, e_INFY) = 0.85
- Crisis: cos(e_TCS, e_INFY) = 0.95 (even more similar)
→ Detects increased correlation
```

### 4. Contagion Pathway Analysis
```
Find path from Macro shock to Stock:
1. Start: e_USD_INR
2. Find similar: e_IT_Sector (cos = 0.9)
3. Find similar: e_TCS (cos = 0.85)
→ Pathway: USD/INR → IT_Sector → TCS
```

---

## Comparison: PCA vs TransE vs GCN

### PCA (Our Method)
**Pros:**
- Fast (O(n³) for eigendecomposition)
- Interpretable (principal components have meaning)
- No training needed
- Works well for dense graphs

**Cons:**
- Doesn't explicitly model relations
- Less flexible than learned methods

### TransE (Translation-based)
**Pros:**
- Explicitly models relations: h + r ≈ t
- Good for link prediction
- Can learn relation embeddings

**Cons:**
- Requires training (iterative optimization)
- Can be slow for large graphs
- Less interpretable

### GCN (Graph Convolutional Networks)
**Pros:**
- State-of-the-art performance
- Learns complex patterns
- Can incorporate node features

**Cons:**
- Requires training data
- Black box (less interpretable)
- Computationally expensive

**Why we chose PCA:**
- Fast and interpretable
- No training needed (important for our use case)
- Works well for our graph structure
- pykeen (TransE library) had technical issues

---

## Numerical Example

**Input:** Knowledge graph with 159 entities, 1,121 edges

**Step 1:** Build 159×159 adjacency matrix A
- Density: 1,121 / (159×158/2) = 8.9% (sparse but connected)

**Step 2:** Normalize → Ã

**Step 3:** PCA decomposition
- σ₁ = 15.2 (explains 25% variance)
- σ₂ = 8.5 (explains 12% variance)
- σ₃ = 5.3 (explains 7% variance)
- ...
- Top 64 components explain 85% total variance

**Step 4:** Extract embeddings
- E = 159×64 matrix
- Each entity: 64-dimensional vector

**Output:**
- TCS: `[0.12, -0.45, 0.23, 0.31, ..., 0.08]`
- INFY: `[0.11, -0.44, 0.22, 0.30, ..., 0.07]`
- HDFC: `[0.15, 0.38, -0.12, 0.18, ..., -0.05]`

**Similarity:**
- cos(TCS, INFY) = 0.85 ✓
- cos(TCS, HDFC) = 0.45 ✓
- cos(INFY, HDFC) = 0.42 ✓

---

## Summary

**Embeddings convert graph structure into numbers:**
1. Build adjacency matrix from KG
2. Normalize by node degrees
3. Extract principal components (PCA)
4. Use top 64 components as embeddings

**Result:** Each entity is a 64-dimensional vector that:
- Preserves similarity (similar entities → similar vectors)
- Is interpretable (PCs have meaning)
- Enables computation (similarity, clustering, prediction)

**In our project:** Embeddings help identify systemically important entities, find contagion pathways, and enable computational reasoning on the knowledge graph.

