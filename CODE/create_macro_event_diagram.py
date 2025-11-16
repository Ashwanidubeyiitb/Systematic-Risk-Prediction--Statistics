"""
Create self-explanatory diagrams for Macro Variables and Events
Shows connections, weights, and update mechanisms
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
import numpy as np

def create_macro_variables_diagram():
    """
    Create diagram showing 6 macro variables, their connections to sectors, and update frequencies
    """
    fig = plt.figure(figsize=(18, 12))
    gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)
    
    # Panel 1: Macro Variables Overview
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis('off')
    
    # Title
    ax1.text(5, 9.5, '6 Macro Variables', fontsize=16, fontweight='bold', ha='center')
    
    # Macro variables in circular layout
    macros = [
        ('USD/INR', 'Daily', (2, 7)),
        ('Crude Oil', 'Daily', (5, 8)),
        ('India VIX', 'Daily', (8, 7)),
        ('Gold', 'Daily', (2, 4)),
        ('Repo Rate', 'Monthly', (5, 3)),
        ('CPI Inflation', 'Monthly', (8, 4)),
    ]
    
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F']
    
    for i, (macro, freq, pos) in enumerate(macros):
        x, y = pos
        # Circle for macro
        circle = Circle((x, y), 0.6, color=colors[i], ec='black', lw=2)
        ax1.add_patch(circle)
        ax1.text(x, y, macro, ha='center', va='center', fontsize=10, fontweight='bold')
        # Update frequency
        ax1.text(x, y-0.9, freq, ha='center', va='center', fontsize=8, 
                style='italic', color='blue')
    
    # Legend
    legend_elements = [
        mpatches.Patch(color='#FF6B6B', label='USD/INR'),
        mpatches.Patch(color='#4ECDC4', label='Crude Oil'),
        mpatches.Patch(color='#45B7D1', label='India VIX'),
        mpatches.Patch(color='#FFA07A', label='Gold'),
        mpatches.Patch(color='#98D8C8', label='Repo Rate'),
        mpatches.Patch(color='#F7DC6F', label='CPI Inflation'),
    ]
    ax1.legend(handles=legend_elements, loc='lower left', fontsize=9)
    
    # Panel 2: Sector-Macro Connections
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis('off')
    
    # Title
    ax2.text(5, 9.5, 'Sector-Macro Connections (Weights)', fontsize=16, fontweight='bold', ha='center')
    
    # Sectors (left)
    sectors = [
        ('IT', (1.5, 7.5)),
        ('Financial', (1.5, 6)),
        ('Oil & Gas', (1.5, 4.5)),
        ('Auto', (1.5, 3)),
    ]
    
    # Macros (right)
    macro_conn = [
        ('USD/INR', (8.5, 7.5)),
        ('Repo Rate', (8.5, 6)),
        ('Crude Oil', (8.5, 4.5)),
        ('VIX', (8.5, 3)),
    ]
    
    # Draw sectors
    for sector, pos in sectors:
        x, y = pos
        rect = Rectangle((x-0.4, y-0.3), 0.8, 0.6, 
                        facecolor='lightblue', edgecolor='black', lw=1.5)
        ax2.add_patch(rect)
        ax2.text(x, y, sector, ha='center', va='center', fontsize=9, fontweight='bold')
    
    # Draw macros
    for macro, pos in macro_conn:
        x, y = pos
        circle = Circle((x, y), 0.3, color='orange', ec='black', lw=1.5)
        ax2.add_patch(circle)
        ax2.text(x, y, macro.split()[0], ha='center', va='center', fontsize=8, fontweight='bold')
    
    # Draw connections with weights
    connections = [
        ('IT', 'USD/INR', 0.9, (1.5, 7.5), (8.5, 7.5)),
        ('Financial', 'Repo Rate', 0.9, (1.5, 6), (8.5, 6)),
        ('Oil & Gas', 'Crude Oil', 0.95, (1.5, 4.5), (8.5, 4.5)),
        ('Auto', 'VIX', 0.6, (1.5, 3), (8.5, 3)),
    ]
    
    for sec, mac, weight, pos1, pos2 in connections:
        x1, y1 = pos1
        x2, y2 = pos2
        # Arrow
        arrow = FancyArrowPatch((x1+0.4, y1), (x2-0.3, y2),
                               arrowstyle='->', mutation_scale=20,
                               color='red', lw=2+weight*2)
        ax2.add_patch(arrow)
        # Weight label
        mid_x, mid_y = (x1+x2)/2, (y1+y2)/2
        ax2.text(mid_x, mid_y, f'{weight}', ha='center', va='center',
                fontsize=10, fontweight='bold', color='red',
                bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
    
    # Weight legend
    ax2.text(5, 1.5, 'Weight Range: 0.5 (Moderate) to 0.95 (Very High)', 
            ha='center', fontsize=11, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    # Panel 3: Update Mechanism
    ax3 = fig.add_subplot(gs[1, :])
    ax3.set_xlim(0, 20)
    ax3.set_ylim(0, 8)
    ax3.axis('off')
    
    # Title
    ax3.text(10, 7.5, 'Update Mechanism: How Macros Update Over Time', 
            fontsize=16, fontweight='bold', ha='center')
    
    # Timeline
    timeline_y = 5
    ax3.plot([2, 18], [timeline_y, timeline_y], 'k-', lw=3)
    
    # Daily updates
    daily_macros = ['USD/INR', 'Crude Oil', 'VIX', 'Gold']
    for i, macro in enumerate(daily_macros):
        x = 3 + i * 3.5
        # Marker
        ax3.plot(x, timeline_y, 'ro', markersize=12)
        ax3.text(x, timeline_y+0.8, macro, ha='center', fontsize=9, fontweight='bold')
        ax3.text(x, timeline_y-0.8, 'Daily', ha='center', fontsize=8, color='blue', style='italic')
        # Arrow showing update
        ax3.arrow(x, timeline_y-1.5, 0, -1, head_width=0.3, head_length=0.2, 
                 fc='green', ec='green', lw=2)
        ax3.text(x, timeline_y-2.8, 'Real-time', ha='center', fontsize=8, color='green')
    
    # Monthly updates
    monthly_macros = ['Repo Rate', 'CPI']
    for i, macro in enumerate(monthly_macros):
        x = 3 + (i+4) * 3.5
        # Marker
        ax3.plot(x, timeline_y, 'bs', markersize=12)
        ax3.text(x, timeline_y+0.8, macro, ha='center', fontsize=9, fontweight='bold')
        ax3.text(x, timeline_y-0.8, 'Monthly', ha='center', fontsize=8, color='blue', style='italic')
        # Arrow showing update
        ax3.arrow(x, timeline_y-1.5, 0, -1, head_width=0.3, head_length=0.2, 
                 fc='orange', ec='orange', lw=2)
        ax3.text(x, timeline_y-2.8, '8x/year\n(RBI)', ha='center', fontsize=8, color='orange')
    
    # Connection weights (static)
    ax3.text(10, 1.5, 
            'Connection Weights (Sector → Macro): STATIC\n' +
            'Based on Economic Theory (0.5-0.95)\n' +
            'Macro Values: DYNAMIC (Update Daily/Monthly)',
            ha='center', fontsize=11, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))
    
    plt.suptitle('Macro Variables: 6 Variables, Connections, and Update Mechanism', 
                 fontsize=18, fontweight='bold', y=0.98)
    
    plt.savefig('../FIGURES/fig_macro_variables_diagram.jpg', dpi=300, bbox_inches='tight')
    print("✅ Created macro variables diagram: fig_macro_variables_diagram.jpg")
    
    return fig


def create_events_diagram():
    """
    Create diagram showing 5 events, their impacts, and affected sectors
    """
    fig = plt.figure(figsize=(18, 12))
    gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)
    
    # Panel 1: Events Timeline
    ax1 = fig.add_subplot(gs[0, :])
    ax1.set_xlim(0, 20)
    ax1.set_ylim(0, 10)
    ax1.axis('off')
    
    # Title
    ax1.text(10, 9.5, '5 Major Crisis Events (2010-2024)', fontsize=16, fontweight='bold', ha='center')
    
    # Timeline
    timeline_y = 5
    ax1.plot([1, 19], [timeline_y, timeline_y], 'k-', lw=4)
    
    # Events
    events = [
        ('Taper\nTantrum', '2013', (3, timeline_y), 0.8, 'Financial'),
        ('Demonetization', '2016', (7, timeline_y), 0.9, 'Real Estate'),
        ('IL&FS\nCrisis', '2018', (11, timeline_y), 0.95, 'Financial'),
        ('COVID-19', '2020', (15, timeline_y), 0.9, 'All Sectors'),
        ('Russia-\nUkraine', '2022', (18, timeline_y), 0.9, 'Oil & Gas'),
    ]
    
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
    
    for i, (event, year, pos, impact, sector) in enumerate(events):
        x, y = pos
        # Event marker
        circle = Circle((x, y), 0.8, color=colors[i], ec='black', lw=2)
        ax1.add_patch(circle)
        ax1.text(x, y+0.2, event, ha='center', va='center', fontsize=9, fontweight='bold')
        ax1.text(x, y-0.3, year, ha='center', va='center', fontsize=8, style='italic')
        
        # Impact arrow
        ax1.arrow(x, y-1.5, 0, -1.5, head_width=0.4, head_length=0.3,
                 fc=colors[i], ec=colors[i], lw=2)
        ax1.text(x, y-3.5, f'Impact: {impact}', ha='center', fontsize=9, fontweight='bold',
                bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
        ax1.text(x, y-4.5, f'→ {sector}', ha='center', fontsize=8, style='italic')
    
    # Year labels
    years = [2010, 2013, 2016, 2018, 2020, 2022, 2024]
    year_x = [1, 3, 7, 11, 15, 18, 19]
    for year, x in zip(years, year_x):
        ax1.text(x, timeline_y+0.5, str(year), ha='center', fontsize=8, style='italic')
    
    # Panel 2: Event Impact Details
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis('off')
    
    # Title
    ax2.text(5, 9.5, 'COVID-19 Impact (Example)', fontsize=14, fontweight='bold', ha='center')
    
    # Event node
    event_circle = Circle((5, 8), 0.6, color='red', ec='black', lw=2)
    ax2.add_patch(event_circle)
    ax2.text(5, 8, 'COVID', ha='center', va='center', fontsize=10, fontweight='bold', color='white')
    
    # Affected sectors
    sectors_impact = [
        ('Financial', (2, 6), 0.9),
        ('Auto', (5, 6), 0.9),
        ('Real Estate', (8, 6), 0.9),
        ('IT', (2, 4), 0.6),
        ('Pharma', (5, 4), -0.3),  # Benefited
        ('FMCG', (8, 4), 0.7),
    ]
    
    for sector, pos, impact in sectors_impact:
        x, y = pos
        color = 'red' if impact > 0 else 'green'
        rect = Rectangle((x-0.6, y-0.4), 1.2, 0.8,
                        facecolor=color, edgecolor='black', lw=1.5, alpha=0.7)
        ax2.add_patch(rect)
        ax2.text(x, y, sector, ha='center', va='center', fontsize=8, fontweight='bold')
        
        # Connection
        arrow = FancyArrowPatch((5, 7.4), (x, y+0.4),
                               arrowstyle='->', mutation_scale=15,
                               color=color, lw=1+abs(impact)*2)
        ax2.add_patch(arrow)
        
        # Impact label
        ax2.text(x, y-0.8, f'{impact:+.1f}', ha='center', fontsize=9, fontweight='bold',
                color=color)
    
    # Panel 3: Event Properties
    ax3 = fig.add_subplot(gs[1, 1])
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 10)
    ax3.axis('off')
    
    # Title
    ax3.text(5, 9.5, 'Event Connection Properties', fontsize=14, fontweight='bold', ha='center')
    
    # Properties box
    props_box = FancyBboxPatch((0.5, 1), 9, 7.5,
                              boxstyle="round,pad=0.2",
                              facecolor='lightblue', edgecolor='black', lw=2)
    ax3.add_patch(props_box)
    
    properties = [
        ('Connection Type:', 'impacts'),
        ('Direction:', 'Event → Entity'),
        ('Weight Range:', '0.3 to 0.95'),
        ('Update:', 'STATIC (once defined)'),
        ('Based On:', 'Historical analysis'),
        ('', ''),
        ('Weight Meaning:', ''),
        ('0.9-0.95:', 'Very High Impact'),
        ('0.7-0.9:', 'High Impact'),
        ('0.5-0.7:', 'Moderate Impact'),
        ('0.3-0.5:', 'Low Impact'),
        ('Negative:', 'Benefited (e.g., Pharma)'),
    ]
    
    y_start = 8
    for prop, value in properties:
        if prop:
            ax3.text(1, y_start, prop, ha='left', fontsize=10, fontweight='bold')
            ax3.text(5.5, y_start, value, ha='left', fontsize=10)
            y_start -= 0.6
    
    plt.suptitle('Crisis Events: 5 Major Events, Impacts, and Connection Mechanism',
                 fontsize=18, fontweight='bold', y=0.98)
    
    plt.savefig('../FIGURES/fig_events_diagram.jpg', dpi=300, bbox_inches='tight')
    print("✅ Created events diagram: fig_events_diagram.jpg")
    
    return fig


if __name__ == "__main__":
    print("Creating macro and events diagrams...")
    
    fig1 = create_macro_variables_diagram()
    fig2 = create_events_diagram()
    
    print("\n✅ All diagrams created successfully!")
    print("   - fig_macro_variables_diagram.jpg")
    print("   - fig_events_diagram.jpg")

