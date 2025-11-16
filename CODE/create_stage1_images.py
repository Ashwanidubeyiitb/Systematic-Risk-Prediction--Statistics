"""
Create Simple Professional Images for Stage 1 (Methodology Focus)
No actual results - just illustrative diagrams
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
import numpy as np
import networkx as nx

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
colors = {
    'primary': '#003366',
    'secondary': '#336699',
    'accent': '#0070C0',
    'light': '#E8F4F8',
    'text': '#2C3E50'
}

def create_data_collection_diagram():
    """Figure 1: Data Collection Overview"""
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # Title
    ax.text(5, 9.5, 'Data Collection Framework', 
            ha='center', va='top', fontsize=20, fontweight='bold', color=colors['primary'])
    
    # Stock Data Box
    stock_box = FancyBboxPatch((0.5, 6), 2.5, 2, 
                               boxstyle="round,pad=0.1", 
                               edgecolor=colors['primary'], 
                               facecolor=colors['light'], linewidth=2)
    ax.add_patch(stock_box)
    ax.text(1.75, 7.5, 'Stock Data', ha='center', fontsize=14, fontweight='bold', color=colors['primary'])
    ax.text(1.75, 7, '131 Stocks', ha='center', fontsize=11, color=colors['text'])
    ax.text(1.75, 6.6, '2006-2025', ha='center', fontsize=11, color=colors['text'])
    ax.text(1.75, 6.3, 'Yahoo Finance', ha='center', fontsize=10, style='italic', color=colors['accent'])
    
    # Sector Data Box
    sector_box = FancyBboxPatch((3.75, 6), 2.5, 2, 
                                boxstyle="round,pad=0.1", 
                                edgecolor=colors['primary'], 
                                facecolor=colors['light'], linewidth=2)
    ax.add_patch(sector_box)
    ax.text(5, 7.5, 'Sector Data', ha='center', fontsize=14, fontweight='bold', color=colors['primary'])
    ax.text(5, 7, '11 Sectors', ha='center', fontsize=11, color=colors['text'])
    ax.text(5, 6.6, 'GICS Classification', ha='center', fontsize=11, color=colors['text'])
    ax.text(5, 6.3, 'NSE/BSE', ha='center', fontsize=10, style='italic', color=colors['accent'])
    
    # Macro Data Box
    macro_box = FancyBboxPatch((7, 6), 2.5, 2, 
                               boxstyle="round,pad=0.1", 
                               edgecolor=colors['primary'], 
                               facecolor=colors['light'], linewidth=2)
    ax.add_patch(macro_box)
    ax.text(8.25, 7.5, 'Macro Data', ha='center', fontsize=14, fontweight='bold', color=colors['primary'])
    ax.text(8.25, 7, '10+ Variables', ha='center', fontsize=11, color=colors['text'])
    ax.text(8.25, 6.6, 'USD/INR, Oil, VIX', ha='center', fontsize=11, color=colors['text'])
    ax.text(8.25, 6.3, 'FRED, RBI', ha='center', fontsize=10, style='italic', color=colors['accent'])
    
    # Central Processing Box
    process_box = FancyBboxPatch((3, 3), 4, 1.5, 
                                 boxstyle="round,pad=0.1", 
                                 edgecolor=colors['accent'], 
                                 facecolor='white', linewidth=3)
    ax.add_patch(process_box)
    ax.text(5, 4, 'Data Processing & Integration', ha='center', fontsize=14, fontweight='bold', color=colors['primary'])
    ax.text(5, 3.5, '• Cleaning  • Alignment  • Feature Engineering', ha='center', fontsize=11, color=colors['text'])
    
    # Arrows from data boxes to processing
    arrow1 = FancyArrowPatch((1.75, 6), (4, 4.5), 
                            arrowstyle='->', mutation_scale=20, 
                            linewidth=2, color=colors['secondary'])
    arrow2 = FancyArrowPatch((5, 6), (5, 4.5), 
                            arrowstyle='->', mutation_scale=20, 
                            linewidth=2, color=colors['secondary'])
    arrow3 = FancyArrowPatch((8.25, 6), (6, 4.5), 
                            arrowstyle='->', mutation_scale=20, 
                            linewidth=2, color=colors['secondary'])
    ax.add_patch(arrow1)
    ax.add_patch(arrow2)
    ax.add_patch(arrow3)
    
    # Output boxes
    output1 = FancyBboxPatch((0.5, 0.5), 2.5, 1.5, 
                            boxstyle="round,pad=0.1", 
                            edgecolor=colors['accent'], 
                            facecolor=colors['light'], linewidth=2)
    ax.add_patch(output1)
    ax.text(1.75, 1.5, 'Correlation\nMatrices', ha='center', fontsize=12, fontweight='bold', color=colors['primary'])
    
    output2 = FancyBboxPatch((3.75, 0.5), 2.5, 1.5, 
                            boxstyle="round,pad=0.1", 
                            edgecolor=colors['accent'], 
                            facecolor=colors['light'], linewidth=2)
    ax.add_patch(output2)
    ax.text(5, 1.5, 'Network\nStructures', ha='center', fontsize=12, fontweight='bold', color=colors['primary'])
    
    output3 = FancyBboxPatch((7, 0.5), 2.5, 1.5, 
                            boxstyle="round,pad=0.1", 
                            edgecolor=colors['accent'], 
                            facecolor=colors['light'], linewidth=2)
    ax.add_patch(output3)
    ax.text(8.25, 1.5, 'Time Series\nFeatures', ha='center', fontsize=12, fontweight='bold', color=colors['primary'])
    
    # Arrows to outputs
    arrow4 = FancyArrowPatch((4, 3), (1.75, 2), 
                            arrowstyle='->', mutation_scale=20, 
                            linewidth=2, color=colors['secondary'])
    arrow5 = FancyArrowPatch((5, 3), (5, 2), 
                            arrowstyle='->', mutation_scale=20, 
                            linewidth=2, color=colors['secondary'])
    arrow6 = FancyArrowPatch((6, 3), (8.25, 2), 
                            arrowstyle='->', mutation_scale=20, 
                            linewidth=2, color=colors['secondary'])
    ax.add_patch(arrow4)
    ax.add_patch(arrow5)
    ax.add_patch(arrow6)
    
    plt.tight_layout()
    plt.savefig('../FIGURES/fig_data_collection_framework.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Created: fig_data_collection_framework.png")
    plt.close()

def create_methodology_flowchart():
    """Figure 2: Methodology Flowchart"""
    fig, ax = plt.subplots(figsize=(10, 12))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12)
    ax.axis('off')
    
    # Title
    ax.text(5, 11.5, 'Proposed Methodology Framework', 
            ha='center', va='top', fontsize=20, fontweight='bold', color=colors['primary'])
    
    # Step 1: RMT
    step1 = FancyBboxPatch((2, 9.5), 6, 1.2, 
                          boxstyle="round,pad=0.1", 
                          edgecolor=colors['primary'], 
                          facecolor=colors['light'], linewidth=2)
    ax.add_patch(step1)
    ax.text(5, 10.3, 'Step 1: Random Matrix Theory', ha='center', fontsize=13, fontweight='bold', color=colors['primary'])
    ax.text(5, 9.8, 'Filter noise from correlation matrices', ha='center', fontsize=10, color=colors['text'])
    
    # Arrow
    ax.arrow(5, 9.5, 0, -0.3, head_width=0.2, head_length=0.1, fc=colors['secondary'], ec=colors['secondary'])
    
    # Step 2: Network
    step2 = FancyBboxPatch((2, 7.8), 6, 1.2, 
                          boxstyle="round,pad=0.1", 
                          edgecolor=colors['primary'], 
                          facecolor=colors['light'], linewidth=2)
    ax.add_patch(step2)
    ax.text(5, 8.6, 'Step 2: Network Construction', ha='center', fontsize=13, fontweight='bold', color=colors['primary'])
    ax.text(5, 8.1, 'Build correlation networks & compute centrality', ha='center', fontsize=10, color=colors['text'])
    
    # Arrow
    ax.arrow(5, 7.8, 0, -0.3, head_width=0.2, head_length=0.1, fc=colors['secondary'], ec=colors['secondary'])
    
    # Step 3: Multi-layer
    step3 = FancyBboxPatch((2, 6.1), 6, 1.2, 
                          boxstyle="round,pad=0.1", 
                          edgecolor=colors['primary'], 
                          facecolor=colors['light'], linewidth=2)
    ax.add_patch(step3)
    ax.text(5, 6.9, 'Step 3: Multi-Layer Networks', ha='center', fontsize=13, fontweight='bold', color=colors['primary'])
    ax.text(5, 6.4, 'Integrate stock, sector, macro, event layers', ha='center', fontsize=10, color=colors['text'])
    
    # Arrow
    ax.arrow(5, 6.1, 0, -0.3, head_width=0.2, head_length=0.1, fc=colors['secondary'], ec=colors['secondary'])
    
    # Step 4: Knowledge Graph
    step4 = FancyBboxPatch((2, 4.4), 6, 1.2, 
                          boxstyle="round,pad=0.1", 
                          edgecolor=colors['primary'], 
                          facecolor=colors['light'], linewidth=2)
    ax.add_patch(step4)
    ax.text(5, 5.2, 'Step 4: Knowledge Graph', ha='center', fontsize=13, fontweight='bold', color=colors['primary'])
    ax.text(5, 4.7, 'Create interpretable entity-relation structure', ha='center', fontsize=10, color=colors['text'])
    
    # Arrow
    ax.arrow(5, 4.4, 0, -0.3, head_width=0.2, head_length=0.1, fc=colors['secondary'], ec=colors['secondary'])
    
    # Step 5: Cross-layer
    step5 = FancyBboxPatch((2, 2.7), 6, 1.2, 
                          boxstyle="round,pad=0.1", 
                          edgecolor=colors['primary'], 
                          facecolor=colors['light'], linewidth=2)
    ax.add_patch(step5)
    ax.text(5, 3.5, 'Step 5: Cross-Layer Analysis', ha='center', fontsize=13, fontweight='bold', color=colors['primary'])
    ax.text(5, 3, 'Granger causality & volatility spillovers', ha='center', fontsize=10, color=colors['text'])
    
    # Arrow
    ax.arrow(5, 2.7, 0, -0.3, head_width=0.2, head_length=0.1, fc=colors['secondary'], ec=colors['secondary'])
    
    # Step 6: Early Warning
    step6 = FancyBboxPatch((2, 1), 6, 1.2, 
                          boxstyle="round,pad=0.1", 
                          edgecolor=colors['accent'], 
                          facecolor='white', linewidth=3)
    ax.add_patch(step6)
    ax.text(5, 1.8, 'Step 6: Early Warning System', ha='center', fontsize=13, fontweight='bold', color=colors['primary'])
    ax.text(5, 1.3, 'Design indicators & backtest on historical events', ha='center', fontsize=10, color=colors['text'])
    
    # Side annotation
    ax.text(9.5, 6, 'Stage 2\nImplementation', ha='center', fontsize=11, 
            fontweight='bold', color=colors['accent'], rotation=-90)
    
    plt.tight_layout()
    plt.savefig('../FIGURES/fig_methodology_flowchart.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Created: fig_methodology_flowchart.png")
    plt.close()

def create_multilayer_architecture():
    """Figure 3: Multi-Layer Network Architecture"""
    fig, ax = plt.subplots(figsize=(12, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # Title
    ax.text(5, 9.5, 'Multi-Layer Network Architecture (Conceptual)', 
            ha='center', va='top', fontsize=18, fontweight='bold', color=colors['primary'])
    
    # Layer 1: Stock Layer
    layer1 = FancyBboxPatch((1, 7), 8, 1.5, 
                           boxstyle="round,pad=0.1", 
                           edgecolor=colors['primary'], 
                           facecolor=colors['light'], linewidth=2)
    ax.add_patch(layer1)
    ax.text(5, 8, 'Layer 1: Stock Network', ha='center', fontsize=14, fontweight='bold', color=colors['primary'])
    ax.text(5, 7.5, '131 stocks connected by correlation edges', ha='center', fontsize=11, color=colors['text'])
    
    # Small network illustration in Layer 1
    for i in range(5):
        circle = Circle((2 + i*1.5, 7.8), 0.15, color=colors['accent'], alpha=0.6)
        ax.add_patch(circle)
    
    # Layer 2: Sector Layer
    layer2 = FancyBboxPatch((1, 5), 8, 1.5, 
                           boxstyle="round,pad=0.1", 
                           edgecolor=colors['primary'], 
                           facecolor=colors['light'], linewidth=2)
    ax.add_patch(layer2)
    ax.text(5, 6, 'Layer 2: Sector Network', ha='center', fontsize=14, fontweight='bold', color=colors['primary'])
    ax.text(5, 5.5, '11 sectors aggregated from stocks', ha='center', fontsize=11, color=colors['text'])
    
    # Small network illustration in Layer 2
    for i in range(4):
        circle = Circle((2.5 + i*1.8, 5.8), 0.2, color=colors['secondary'], alpha=0.6)
        ax.add_patch(circle)
    
    # Layer 3: Macro Layer
    layer3 = FancyBboxPatch((1, 3), 8, 1.5, 
                           boxstyle="round,pad=0.1", 
                           edgecolor=colors['primary'], 
                           facecolor=colors['light'], linewidth=2)
    ax.add_patch(layer3)
    ax.text(5, 4, 'Layer 3: Macro Network', ha='center', fontsize=14, fontweight='bold', color=colors['primary'])
    ax.text(5, 3.5, 'USD/INR, Oil, VIX, GDP, CPI, Repo Rate, etc.', ha='center', fontsize=11, color=colors['text'])
    
    # Small network illustration in Layer 3
    for i in range(3):
        circle = Circle((3 + i*2, 3.8), 0.25, color='#FF6B6B', alpha=0.6)
        ax.add_patch(circle)
    
    # Layer 4: Event Layer
    layer4 = FancyBboxPatch((1, 1), 8, 1.5, 
                           boxstyle="round,pad=0.1", 
                           edgecolor=colors['primary'], 
                           facecolor=colors['light'], linewidth=2)
    ax.add_patch(layer4)
    ax.text(5, 2, 'Layer 4: Event Layer', ha='center', fontsize=14, fontweight='bold', color=colors['primary'])
    ax.text(5, 1.5, '2008 Crisis, 2016 Demonetization, 2020 COVID-19', ha='center', fontsize=11, color=colors['text'])
    
    # Cross-layer connections (vertical arrows)
    for x in [2.5, 5, 7.5]:
        ax.arrow(x, 7, 0, -0.3, head_width=0.15, head_length=0.1, 
                fc=colors['accent'], ec=colors['accent'], alpha=0.5, linestyle='--')
        ax.arrow(x, 5, 0, -0.3, head_width=0.15, head_length=0.1, 
                fc=colors['accent'], ec=colors['accent'], alpha=0.5, linestyle='--')
        ax.arrow(x, 3, 0, -0.3, head_width=0.15, head_length=0.1, 
                fc=colors['accent'], ec=colors['accent'], alpha=0.5, linestyle='--')
    
    # Legend
    ax.text(9.5, 5, 'Cross-Layer\nLinks', ha='center', fontsize=10, 
            color=colors['accent'], bbox=dict(boxstyle='round', facecolor='white', edgecolor=colors['accent']))
    
    plt.tight_layout()
    plt.savefig('../FIGURES/fig_multilayer_architecture.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Created: fig_multilayer_architecture.png")
    plt.close()

def create_kg_schema_diagram():
    """Figure 4: Knowledge Graph Schema"""
    fig, ax = plt.subplots(figsize=(12, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # Title
    ax.text(5, 9.5, 'Knowledge Graph Schema (Conceptual)', 
            ha='center', va='top', fontsize=18, fontweight='bold', color=colors['primary'])
    
    # Entity types
    entities = [
        ('Stock', 2, 7, colors['accent']),
        ('Sector', 8, 7, colors['secondary']),
        ('Macro', 2, 3, '#FF6B6B'),
        ('Event', 8, 3, '#9B59B6')
    ]
    
    for name, x, y, color in entities:
        circle = Circle((x, y), 0.6, color=color, alpha=0.7, edgecolor=colors['primary'], linewidth=2)
        ax.add_patch(circle)
        ax.text(x, y, name, ha='center', va='center', fontsize=13, fontweight='bold', color='white')
        
        # Example entities
        if name == 'Stock':
            ax.text(x, y-1, 'e.g., RELIANCE.NS\nTCS.NS, INFY.NS', 
                   ha='center', fontsize=9, color=colors['text'])
        elif name == 'Sector':
            ax.text(x, y-1, 'e.g., Financial\nIT, Healthcare', 
                   ha='center', fontsize=9, color=colors['text'])
        elif name == 'Macro':
            ax.text(x, y-1, 'e.g., USD/INR\nCrude Oil, VIX', 
                   ha='center', fontsize=9, color=colors['text'])
        elif name == 'Event':
            ax.text(x, y-1, 'e.g., COVID-19\nDemonetization', 
                   ha='center', fontsize=9, color=colors['text'])
    
    # Relations (arrows with labels)
    relations = [
        (2, 7, 8, 7, 'belongs_to', 'above'),
        (2, 7, 2, 3, 'correlates_with', 'left'),
        (8, 7, 2, 3, 'sensitive_to', 'above'),
        (8, 3, 2, 7, 'impacts', 'above'),
        (8, 3, 8, 7, 'affects', 'right')
    ]
    
    for x1, y1, x2, y2, label, pos in relations:
        arrow = FancyArrowPatch((x1, y1), (x2, y2), 
                               arrowstyle='->', mutation_scale=20, 
                               linewidth=2, color=colors['primary'], alpha=0.6,
                               connectionstyle="arc3,rad=0.2")
        ax.add_patch(arrow)
        
        # Label position
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        if pos == 'above':
            mid_y += 0.3
        elif pos == 'left':
            mid_x -= 0.5
        elif pos == 'right':
            mid_x += 0.5
        
        ax.text(mid_x, mid_y, label, ha='center', fontsize=9, 
               style='italic', color=colors['accent'],
               bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor=colors['accent'], alpha=0.8))
    
    # Legend box
    legend_box = FancyBboxPatch((0.5, 0.5), 4, 1, 
                               boxstyle="round,pad=0.1", 
                               edgecolor=colors['primary'], 
                               facecolor='white', linewidth=2)
    ax.add_patch(legend_box)
    ax.text(2.5, 1.2, 'Relation Types:', ha='center', fontsize=11, fontweight='bold', color=colors['primary'])
    ax.text(2.5, 0.8, '• belongs_to  • correlates_with  • sensitive_to\n• impacts  • granger_causes', 
           ha='center', fontsize=9, color=colors['text'])
    
    plt.tight_layout()
    plt.savefig('../FIGURES/fig_knowledge_graph_schema.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Created: fig_knowledge_graph_schema.png")
    plt.close()

def create_rmt_concept_diagram():
    """Figure 5: RMT Concept (Illustrative)"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Left: Marchenko-Pastur Distribution (Conceptual)
    x = np.linspace(0, 4, 1000)
    Q = 2.5  # T/N ratio
    sigma = 1
    lambda_min = sigma**2 * (1 + 1/Q - 2*np.sqrt(1/Q))
    lambda_max = sigma**2 * (1 + 1/Q + 2*np.sqrt(1/Q))
    
    # Theoretical MP distribution (simplified)
    mp_dist = np.zeros_like(x)
    mask = (x >= lambda_min) & (x <= lambda_max)
    mp_dist[mask] = (Q / (2 * np.pi * sigma**2)) * np.sqrt((lambda_max - x[mask]) * (x[mask] - lambda_min)) / x[mask]
    
    ax1.fill_between(x, mp_dist, alpha=0.3, color=colors['secondary'], label='Noise (MP bounds)')
    ax1.axvline(lambda_min, color=colors['accent'], linestyle='--', linewidth=2, label=f'λ_min = {lambda_min:.2f}')
    ax1.axvline(lambda_max, color=colors['accent'], linestyle='--', linewidth=2, label=f'λ_max = {lambda_max:.2f}')
    
    # Add some "signal" eigenvalues outside bounds
    signal_eigs = [3.2, 3.5, 3.8]
    for eig in signal_eigs:
        ax1.scatter(eig, 0.05, s=100, color='red', marker='^', zorder=5)
    
    ax1.set_xlabel('Eigenvalue (λ)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Density', fontsize=12, fontweight='bold')
    ax1.set_title('Marchenko-Pastur Distribution (Conceptual)', fontsize=14, fontweight='bold', color=colors['primary'])
    ax1.legend(loc='upper right', fontsize=10)
    ax1.grid(True, alpha=0.3)
    ax1.text(3.5, 0.15, 'Signal\n(Genuine\nCorrelations)', ha='center', fontsize=10, 
            color='red', fontweight='bold')
    
    # Right: Eigenvalue Interpretation
    ax2.axis('off')
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    
    ax2.text(5, 9, 'Eigenvalue Interpretation', ha='center', fontsize=14, fontweight='bold', color=colors['primary'])
    
    # Boxes for interpretation
    boxes = [
        (1, 7, 'λ₁ (Largest)', 'Market Mode\n(Collective movement)', colors['accent']),
        (1, 5, 'λ₂, λ₃, ...', 'Sector Factors\n(Group effects)', colors['secondary']),
        (1, 3, 'λ_noise', 'Random Noise\n(Filter out)', '#CCCCCC'),
    ]
    
    for x, y, title, desc, color in boxes:
        box = FancyBboxPatch((x, y), 8, 1.2, 
                            boxstyle="round,pad=0.1", 
                            edgecolor=colors['primary'], 
                            facecolor=color, alpha=0.3, linewidth=2)
        ax2.add_patch(box)
        ax2.text(x+0.5, y+0.8, title, fontsize=12, fontweight='bold', color=colors['primary'])
        ax2.text(x+0.5, y+0.3, desc, fontsize=10, color=colors['text'])
    
    # Key metrics box
    metrics_box = FancyBboxPatch((1, 0.5), 8, 1.5, 
                                boxstyle="round,pad=0.1", 
                                edgecolor=colors['accent'], 
                                facecolor='white', linewidth=2)
    ax2.add_patch(metrics_box)
    ax2.text(5, 1.6, 'Key RMT Metrics:', ha='center', fontsize=11, fontweight='bold', color=colors['primary'])
    ax2.text(5, 1.1, '• Participation Ratio (PR) = (Σλᵢ)² / Σλᵢ²', ha='center', fontsize=9, color=colors['text'])
    ax2.text(5, 0.7, '• Absorption Ratio = Variance explained by top eigenvalues', ha='center', fontsize=9, color=colors['text'])
    
    plt.tight_layout()
    plt.savefig('../FIGURES/fig_rmt_concept.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Created: fig_rmt_concept.png")
    plt.close()

def create_network_metrics_diagram():
    """Figure 6: Network Metrics Illustration"""
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Network Centrality Metrics (Conceptual)', fontsize=16, fontweight='bold', color=colors['primary'])
    
    # Create a simple network
    G = nx.karate_club_graph()
    pos = nx.spring_layout(G, seed=42)
    
    # 1. Degree Centrality
    ax = axes[0, 0]
    degree_cent = nx.degree_centrality(G)
    node_sizes = [v * 1000 for v in degree_cent.values()]
    nx.draw(G, pos, node_color=list(degree_cent.values()), node_size=node_sizes, 
           cmap='Blues', with_labels=False, ax=ax, edge_color='gray', alpha=0.6)
    ax.set_title('Degree Centrality\n(Number of connections)', fontsize=12, fontweight='bold')
    
    # 2. Betweenness Centrality
    ax = axes[0, 1]
    between_cent = nx.betweenness_centrality(G)
    node_sizes = [v * 5000 + 100 for v in between_cent.values()]
    nx.draw(G, pos, node_color=list(between_cent.values()), node_size=node_sizes, 
           cmap='Oranges', with_labels=False, ax=ax, edge_color='gray', alpha=0.6)
    ax.set_title('Betweenness Centrality\n(Bridge nodes)', fontsize=12, fontweight='bold')
    
    # 3. Eigenvector Centrality
    ax = axes[1, 0]
    eigen_cent = nx.eigenvector_centrality(G)
    node_sizes = [v * 1000 for v in eigen_cent.values()]
    nx.draw(G, pos, node_color=list(eigen_cent.values()), node_size=node_sizes, 
           cmap='Greens', with_labels=False, ax=ax, edge_color='gray', alpha=0.6)
    ax.set_title('Eigenvector Centrality\n(Influence)', fontsize=12, fontweight='bold')
    
    # 4. Clustering Coefficient
    ax = axes[1, 1]
    clustering = nx.clustering(G)
    node_sizes = [v * 1000 + 100 for v in clustering.values()]
    nx.draw(G, pos, node_color=list(clustering.values()), node_size=node_sizes, 
           cmap='Purples', with_labels=False, ax=ax, edge_color='gray', alpha=0.6)
    ax.set_title('Clustering Coefficient\n(Local cohesion)', fontsize=12, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('../FIGURES/fig_network_metrics.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Created: fig_network_metrics.png")
    plt.close()

def create_timeline_gantt():
    """Figure 7: Stage 2 Timeline (Gantt Chart)"""
    fig, ax = plt.subplots(figsize=(12, 8))
    
    tasks = [
        ('RMT Implementation', 0, 2),
        ('Network Construction', 2, 4),
        ('Knowledge Graph Building', 4, 6),
        ('Cross-Layer Analysis', 6, 9),
        ('Early Warning System', 9, 11),
        ('Visualization', 11, 13),
        ('Final Report', 13, 14)
    ]
    
    colors_list = ['#003366', '#336699', '#0070C0', '#4A90E2', '#7CB9E8', '#B0D4F1', '#D4E8F7']
    
    for i, (task, start, end) in enumerate(tasks):
        ax.barh(i, end - start, left=start, height=0.6, 
               color=colors_list[i], edgecolor='black', linewidth=1.5)
        ax.text(start + (end - start) / 2, i, task, 
               ha='center', va='center', fontsize=11, fontweight='bold', color='white')
        ax.text(end + 0.3, i, f'{end-start}w', ha='left', va='center', fontsize=9, color=colors['text'])
    
    ax.set_yticks(range(len(tasks)))
    ax.set_yticklabels([])
    ax.set_xlabel('Weeks', fontsize=12, fontweight='bold')
    ax.set_title('Stage 2 Implementation Timeline (14 Weeks)', fontsize=14, fontweight='bold', color=colors['primary'])
    ax.set_xlim(0, 15)
    ax.grid(axis='x', alpha=0.3)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    plt.tight_layout()
    plt.savefig('../FIGURES/fig_stage2_timeline.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("✓ Created: fig_stage2_timeline.png")
    plt.close()

def main():
    """Generate all Stage 1 images"""
    print("\n" + "="*60)
    print("Creating Stage 1 Images (Methodology Focus)")
    print("="*60 + "\n")
    
    create_data_collection_diagram()
    create_methodology_flowchart()
    create_multilayer_architecture()
    create_kg_schema_diagram()
    create_rmt_concept_diagram()
    create_network_metrics_diagram()
    create_timeline_gantt()
    
    print("\n" + "="*60)
    print("✅ ALL IMAGES CREATED SUCCESSFULLY!")
    print("="*60)
    print("\n📁 Location: ../FIGURES/")
    print("\n📊 Images created:")
    print("1. fig_data_collection_framework.png")
    print("2. fig_methodology_flowchart.png")
    print("3. fig_multilayer_architecture.png")
    print("4. fig_knowledge_graph_schema.png")
    print("5. fig_rmt_concept.png")
    print("6. fig_network_metrics.png")
    print("7. fig_stage2_timeline.png")
    print("\n🎯 These are conceptual/illustrative diagrams for Stage 1")
    print("   (No actual results - just methodology visualization)")

if __name__ == "__main__":
    main()

