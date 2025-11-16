"""
Create self-explanatory diagrams for sector inter and intra connections
Shows sector-level network with weights and aggregation formulas
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import networkx as nx
from matplotlib.patches import Rectangle
import seaborn as sns

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

def create_sector_aggregation_diagram():
    """
    Create diagram showing how stock correlations aggregate to sector-level
    """
    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)
    
    # Panel 1: Stock-to-Sector Aggregation Concept
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis('off')
    
    # Title
    ax1.text(5, 9.5, 'Intra-Sector Aggregation', fontsize=16, fontweight='bold', 
             ha='center', va='center')
    
    # Stock nodes (within a sector)
    stock_x = [2, 3, 4, 5, 6, 7, 8]
    stock_y = [6] * 7
    stock_labels = ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7']
    
    # Draw stock nodes
    for i, (x, y, label) in enumerate(zip(stock_x, stock_y, stock_labels)):
        circle = Circle((x, y), 0.3, color='lightblue', ec='black', lw=2)
        ax1.add_patch(circle)
        ax1.text(x, y, label, ha='center', va='center', fontsize=10, fontweight='bold')
    
    # Draw connections between stocks
    for i in range(len(stock_x)-1):
        for j in range(i+1, len(stock_x)):
            if np.random.random() > 0.5:  # Random connections for illustration
                ax1.plot([stock_x[i], stock_x[j]], [stock_y[i], stock_y[j]], 
                        'gray', alpha=0.3, linewidth=1)
    
    # Sector node
    sector_circle = Circle((5, 2.5), 0.8, color='orange', ec='black', lw=3)
    ax1.add_patch(sector_circle)
    ax1.text(5, 2.5, 'Sector A', ha='center', va='center', fontsize=12, fontweight='bold')
    
    # Arrows from stocks to sector
    for x in stock_x:
        arrow = FancyArrowPatch((x, 5.7), (5, 3.3), 
                               arrowstyle='->', mutation_scale=20, 
                               color='red', lw=2)
        ax1.add_patch(arrow)
    
    # Formula box
    formula_box = FancyBboxPatch((0.5, 0.5), 9, 1.2, 
                                boxstyle="round,pad=0.1", 
                                facecolor='wheat', edgecolor='black', lw=2)
    ax1.add_patch(formula_box)
    ax1.text(5, 1.3, r'Intra-Sector Weight: $w_{intra}(S_a) = \frac{1}{|S_a|(|S_a|-1)} \sum_{i,j \in S_a, i \neq j} |\tilde{C}_{ij}|$', 
             ha='center', va='center', fontsize=11, fontweight='bold')
    ax1.text(5, 0.7, r'where $|S_a|$ = number of stocks in sector $S_a$', 
             ha='center', va='center', fontsize=10, style='italic')
    
    # Panel 2: Inter-Sector Aggregation
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis('off')
    
    # Title
    ax2.text(5, 9.5, 'Inter-Sector Aggregation', fontsize=16, fontweight='bold', 
             ha='center', va='center')
    
    # Sector A (left)
    sector_a = Circle((2.5, 6), 0.8, color='lightblue', ec='black', lw=2)
    ax2.add_patch(sector_a)
    ax2.text(2.5, 6, 'Sector A', ha='center', va='center', fontsize=11, fontweight='bold')
    
    # Stocks in Sector A
    stocks_a_x = [1, 2, 3, 4]
    stocks_a_y = [8] * 4
    for x, y in zip(stocks_a_x, stocks_a_y):
        circle = Circle((x, y), 0.2, color='lightblue', ec='black', lw=1)
        ax2.add_patch(circle)
    
    # Sector B (right)
    sector_b = Circle((7.5, 6), 0.8, color='lightcoral', ec='black', lw=2)
    ax2.add_patch(sector_b)
    ax2.text(7.5, 6, 'Sector B', ha='center', va='center', fontsize=11, fontweight='bold')
    
    # Stocks in Sector B
    stocks_b_x = [6, 7, 8, 9]
    stocks_b_y = [8] * 4
    for x, y in zip(stocks_b_x, stocks_b_y):
        circle = Circle((x, y), 0.2, color='lightcoral', ec='black', lw=1)
        ax2.add_patch(circle)
    
    # Inter-sector connection
    arrow = FancyArrowPatch((3.3, 6), (6.7, 6), 
                           arrowstyle='<->', mutation_scale=25, 
                           color='red', lw=3)
    ax2.add_patch(arrow)
    ax2.text(5, 6.5, 'w = 0.65', ha='center', va='center', 
             fontsize=12, fontweight='bold', color='red',
             bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
    
    # Cross-connections between stocks
    for x_a in stocks_a_x:
        for x_b in stocks_b_x:
            if np.random.random() > 0.6:  # Some cross-connections
                ax2.plot([x_a, x_b], [stocks_a_y[0], stocks_b_y[0]], 
                        'gray', alpha=0.2, linewidth=0.5, linestyle='--')
    
    # Formula box
    formula_box2 = FancyBboxPatch((0.5, 0.5), 9, 1.2, 
                                 boxstyle="round,pad=0.1", 
                                 facecolor='wheat', edgecolor='black', lw=2)
    ax2.add_patch(formula_box2)
    ax2.text(5, 1.3, r'Inter-Sector Weight: $w_{inter}(S_a, S_b) = \frac{1}{|S_a| \times |S_b|} \sum_{i \in S_a, j \in S_b} |\tilde{C}_{ij}|$', 
             ha='center', va='center', fontsize=11, fontweight='bold')
    ax2.text(5, 0.7, r'Average correlation between all stock pairs across sectors', 
             ha='center', va='center', fontsize=10, style='italic')
    
    # Panel 3: Complete Sector Network Visualization
    ax3 = fig.add_subplot(gs[1, :])
    ax3.set_xlim(0, 20)
    ax3.set_ylim(0, 12)
    ax3.axis('off')
    
    # Title
    ax3.text(10, 11.5, 'Sector Network: Inter and Intra Connections', 
             fontsize=18, fontweight='bold', ha='center', va='center')
    
    # Define sectors and their positions
    sectors = ['Financial\nServices', 'IT', 'Pharma', 'Auto', 'Oil & Gas', 
               'FMCG', 'Metals', 'Banking', 'Energy', 'Telecom', 
               'Real Estate', 'Media', 'Consumer', 'Capital Goods', 
               'Utilities', 'Chemicals']
    
    # Create circular layout
    n_sectors = len(sectors)
    angles = np.linspace(0, 2*np.pi, n_sectors, endpoint=False)
    radius = 4
    center_x, center_y = 10, 6
    
    sector_positions = {}
    for i, (sector, angle) in enumerate(zip(sectors, angles)):
        x = center_x + radius * np.cos(angle)
        y = center_y + radius * np.sin(angle)
        sector_positions[sector] = (x, y)
        
        # Draw sector node
        circle = Circle((x, y), 0.6, color='lightblue', ec='black', lw=2)
        ax3.add_patch(circle)
        ax3.text(x, y, sector.replace('\n', ' '), ha='center', va='center', 
                fontsize=8, fontweight='bold', wrap=True)
    
    # Create network graph for visualization
    G = nx.Graph()
    for sector in sectors:
        G.add_node(sector)
    
    # Add some inter-sector connections (example)
    # Financial Services connects to many
    high_connectivity = ['Financial\nServices', 'IT', 'Banking', 'Auto']
    for sector1 in high_connectivity:
        for sector2 in sectors:
            if sector1 != sector2 and np.random.random() > 0.7:
                if not G.has_edge(sector1, sector2):
                    weight = np.random.uniform(0.3, 0.8)
                    G.add_edge(sector1, sector2, weight=weight)
    
    # Draw edges
    for edge in G.edges(data=True):
        sector1, sector2, data = edge
        x1, y1 = sector_positions[sector1]
        x2, y2 = sector_positions[sector2]
        weight = data.get('weight', 0.5)
        
        # Edge color and width based on weight
        color = plt.cm.Reds(weight)
        width = 1 + 3 * weight
        
        ax3.plot([x1, x2], [y1, y2], color=color, linewidth=width, alpha=0.6, zorder=0)
    
    # Legend
    legend_elements = [
        mpatches.Patch(color='lightblue', label='Sector Node'),
        mpatches.Patch(color='red', label='Inter-Sector Edge (weighted)'),
        mpatches.Patch(color='orange', label='Intra-Sector Aggregation'),
    ]
    ax3.legend(handles=legend_elements, loc='upper left', fontsize=10)
    
    # Add formula summary box
    summary_box = FancyBboxPatch((1, 0.5), 18, 1.5, 
                                 boxstyle="round,pad=0.15", 
                                 facecolor='lightyellow', edgecolor='black', lw=2)
    ax3.add_patch(summary_box)
    ax3.text(10, 1.8, 'Sector Network Construction:', 
             ha='center', va='center', fontsize=12, fontweight='bold')
    ax3.text(10, 1.2, 
             r'1. Intra-Sector: $w_{intra}(S_a) = \frac{1}{|S_a|(|S_a|-1)} \sum_{i,j \in S_a} |\tilde{C}_{ij}|$  |  ' +
             r'2. Inter-Sector: $w_{inter}(S_a, S_b) = \frac{1}{|S_a| \times |S_b|} \sum_{i \in S_a, j \in S_b} |\tilde{C}_{ij}|$  |  ' +
             r'3. Edge exists if $w_{inter}(S_a, S_b) > \tau$ (threshold = 0.3)',
             ha='center', va='center', fontsize=10)
    
    plt.suptitle('Sector-Level Network Aggregation: From Stock Correlations to Sector Connections', 
                 fontsize=16, fontweight='bold', y=0.98)
    
    plt.savefig('../FIGURES/fig_sector_aggregation_diagram.jpg', dpi=300, bbox_inches='tight')
    print("✅ Created sector aggregation diagram: fig_sector_aggregation_diagram.jpg")
    
    return fig


def create_sector_weight_matrix_diagram():
    """
    Create heatmap showing inter-sector weight matrix
    """
    # Example sector weight matrix
    sectors = ['Financial', 'IT', 'Pharma', 'Auto', 'Oil & Gas', 
               'FMCG', 'Metals', 'Banking', 'Energy', 'Telecom',
               'Real Estate', 'Media', 'Consumer', 'Capital', 'Utilities', 'Chemicals']
    
    n = len(sectors)
    # Create symmetric matrix with realistic values
    np.random.seed(42)
    weight_matrix = np.random.rand(n, n)
    weight_matrix = (weight_matrix + weight_matrix.T) / 2  # Make symmetric
    
    # Set diagonal (intra-sector weights) - typically higher
    np.fill_diagonal(weight_matrix, np.random.uniform(0.6, 0.9, n))
    
    # Make some sectors more connected (Financial, IT, Banking)
    high_connectivity_indices = [0, 1, 7]  # Financial, IT, Banking
    for idx in high_connectivity_indices:
        weight_matrix[idx, :] = np.maximum(weight_matrix[idx, :], 
                                          np.random.uniform(0.4, 0.7, n))
        weight_matrix[:, idx] = weight_matrix[idx, :]
    
    # Threshold: only show weights > 0.3
    weight_matrix[weight_matrix < 0.3] = 0
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
    
    # Panel 1: Inter-Sector Weight Matrix
    im1 = ax1.imshow(weight_matrix, cmap='YlOrRd', aspect='auto', vmin=0, vmax=1)
    ax1.set_xticks(range(n))
    ax1.set_yticks(range(n))
    ax1.set_xticklabels(sectors, rotation=45, ha='right', fontsize=9)
    ax1.set_yticklabels(sectors, fontsize=9)
    ax1.set_title('Inter-Sector Weight Matrix\n(Threshold: 0.3)', 
                  fontsize=14, fontweight='bold', pad=20)
    
    # Add text annotations for significant weights
    for i in range(n):
        for j in range(n):
            if weight_matrix[i, j] > 0.4:
                text = ax1.text(j, i, f'{weight_matrix[i, j]:.2f}',
                               ha="center", va="center", color="black", fontsize=7,
                               fontweight='bold')
    
    # Colorbar
    cbar1 = plt.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04)
    cbar1.set_label('Connection Weight', fontsize=11, fontweight='bold')
    
    # Panel 2: Intra-Sector Weights (Diagonal)
    intra_weights = np.diag(weight_matrix)
    colors = plt.cm.viridis(intra_weights / intra_weights.max())
    
    bars = ax2.barh(range(n), intra_weights, color=colors, edgecolor='black', linewidth=1.5)
    ax2.set_yticks(range(n))
    ax2.set_yticklabels(sectors, fontsize=9)
    ax2.set_xlabel('Intra-Sector Weight', fontsize=12, fontweight='bold')
    ax2.set_title('Intra-Sector Cohesion\n(Average correlation within sector)', 
                  fontsize=14, fontweight='bold', pad=20)
    ax2.set_xlim(0, 1)
    ax2.grid(axis='x', alpha=0.3)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, intra_weights)):
        ax2.text(val + 0.02, i, f'{val:.3f}', 
                va='center', fontsize=9, fontweight='bold')
    
    # Add formula boxes
    formula_text1 = r'$w_{inter}(S_a, S_b) = \frac{1}{|S_a| \times |S_b|} \sum_{i \in S_a, j \in S_b} |\tilde{C}_{ij}|$'
    formula_text2 = r'$w_{intra}(S_a) = \frac{1}{|S_a|(|S_a|-1)} \sum_{i,j \in S_a, i \neq j} |\tilde{C}_{ij}|$'
    
    fig.text(0.5, 0.02, f'Left: {formula_text1}  |  Right: {formula_text2}', 
             ha='center', fontsize=12, fontweight='bold',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.suptitle('Sector Network Weight Analysis: Inter and Intra Sector Connections', 
                 fontsize=16, fontweight='bold', y=0.98)
    
    plt.tight_layout(rect=[0, 0.05, 1, 0.96])
    plt.savefig('../FIGURES/fig_sector_weight_matrix.jpg', dpi=300, bbox_inches='tight')
    print("✅ Created sector weight matrix diagram: fig_sector_weight_matrix.jpg")
    
    return fig


def create_sector_network_topology_diagram():
    """
    Create network diagram showing sector topology with edge weights
    """
    fig, ax = plt.subplots(figsize=(16, 12))
    ax.set_xlim(-1, 11)
    ax.set_ylim(-1, 11)
    ax.axis('off')
    
    # Create network
    G = nx.Graph()
    
    # Key sectors (positioned strategically)
    sectors = {
        'Financial Services': (5, 9),
        'IT': (2, 7),
        'Banking': (8, 7),
        'Pharma': (1, 5),
        'Auto': (4, 5),
        'Oil & Gas': (6, 5),
        'FMCG': (9, 5),
        'Metals': (2, 3),
        'Energy': (5, 3),
        'Telecom': (8, 3),
        'Real Estate': (3, 1),
        'Media': (7, 1),
    }
    
    for sector, pos in sectors.items():
        G.add_node(sector, pos=pos)
    
    # Add edges with weights
    # Financial Services is hub
    financial_connections = [
        ('Financial Services', 'IT', 0.72),
        ('Financial Services', 'Banking', 0.85),
        ('Financial Services', 'Auto', 0.58),
        ('Financial Services', 'Oil & Gas', 0.45),
        ('Financial Services', 'Real Estate', 0.68),
    ]
    
    # IT connections
    it_connections = [
        ('IT', 'Banking', 0.52),
        ('IT', 'Telecom', 0.48),
        ('IT', 'Media', 0.35),
    ]
    
    # Other connections
    other_connections = [
        ('Banking', 'Auto', 0.55),
        ('Banking', 'Real Estate', 0.62),
        ('Auto', 'Metals', 0.42),
        ('Oil & Gas', 'Energy', 0.78),
        ('Pharma', 'FMCG', 0.38),
        ('Metals', 'Energy', 0.51),
    ]
    
    all_edges = financial_connections + it_connections + other_connections
    
    for source, target, weight in all_edges:
        if source in sectors and target in sectors:
            G.add_edge(source, target, weight=weight)
    
    # Draw network
    pos = nx.get_node_attributes(G, 'pos')
    
    # Draw edges with width proportional to weight
    for (u, v, d) in G.edges(data=True):
        weight = d['weight']
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        
        # Edge color and width
        color = plt.cm.Reds(weight)
        width = 1 + 5 * weight
        
        ax.plot([x1, x2], [y1, y2], color=color, linewidth=width, 
               alpha=0.6, zorder=0)
        
        # Edge label
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x, mid_y, f'{weight:.2f}', 
               fontsize=8, ha='center', va='center',
               bbox=dict(boxstyle='round,pad=0.3', facecolor='white', 
                        edgecolor='black', alpha=0.8),
               zorder=2)
    
    # Draw nodes
    node_sizes = []
    node_colors = []
    degrees = dict(G.degree())
    max_degree = max(degrees.values()) if degrees else 1
    for node in G.nodes():
        degree = degrees[node]
        node_sizes.append(800 + 200 * degree)
        # Color by degree (hub = red)
        node_colors.append(plt.cm.Reds(degree / max_degree))
    
    nx.draw_networkx_nodes(G, pos, node_size=node_sizes, 
                          node_color=node_colors, 
                          alpha=0.9, edgecolors='black', 
                          linewidths=2, ax=ax)
    
    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=9, font_weight='bold', ax=ax)
    
    # Title and legend
    ax.set_title('Sector Network Topology: Inter-Sector Connections\n(Edge width and color indicate connection strength)', 
                fontsize=16, fontweight='bold', pad=20)
    
    # Legend
    legend_elements = [
        mpatches.Patch(color='red', label='Strong Connection (w > 0.7)'),
        mpatches.Patch(color='orange', label='Moderate Connection (0.4 < w < 0.7)'),
        mpatches.Patch(color='yellow', label='Weak Connection (w < 0.4)'),
        mpatches.Patch(color='darkred', label='Hub Sector (High Degree)'),
    ]
    ax.legend(handles=legend_elements, loc='upper right', fontsize=10)
    
    # Formula box
    formula_box = FancyBboxPatch((0.5, -0.5), 10, 0.8, 
                                boxstyle="round,pad=0.1", 
                                facecolor='lightyellow', edgecolor='black', lw=2)
    ax.add_patch(formula_box)
    ax.text(5.5, -0.1, 
            r'Inter-Sector Edge Weight: $w(S_a, S_b) = \frac{1}{|S_a| \times |S_b|} \sum_{i \in S_a, j \in S_b} |\tilde{C}_{ij}|$  |  ' +
            r'Edge exists if $w(S_a, S_b) > \tau = 0.3$',
            ha='center', va='center', fontsize=11, fontweight='bold')
    
    plt.savefig('../FIGURES/fig_sector_network_topology.jpg', dpi=300, bbox_inches='tight')
    print("✅ Created sector network topology diagram: fig_sector_network_topology.jpg")
    
    return fig


if __name__ == "__main__":
    print("Creating sector network diagrams...")
    
    # Create all diagrams
    fig1 = create_sector_aggregation_diagram()
    fig2 = create_sector_weight_matrix_diagram()
    fig3 = create_sector_network_topology_diagram()
    
    print("\n✅ All sector diagrams created successfully!")
    print("   - fig_sector_aggregation_diagram.jpg")
    print("   - fig_sector_weight_matrix.jpg")
    print("   - fig_sector_network_topology.jpg")

