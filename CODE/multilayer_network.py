"""
Multi-Layer Network for Financial Systems
Layers: Stock-Stock, Stock-Sector, Sector-Macro
"""

import numpy as np
import pandas as pd
import networkx as nx
from typing import Dict, List, Tuple
import matplotlib.pyplot as plt


class MultiLayerFinancialNetwork:
    """
    Multi-layer network representing different levels of financial system
    """
    
    def __init__(self):
        self.layers = {}
        self.inter_layer_edges = {}
        self.node_mapping = {}
        
    
    def add_layer(self, layer_name: str, graph: nx.Graph):
        """
        Add a layer to the multi-layer network
        
        Args:
            layer_name: Name of the layer (e.g., 'stock', 'sector', 'macro')
            graph: NetworkX graph for this layer
        """
        self.layers[layer_name] = graph
        print(f"✅ Added layer '{layer_name}' with {graph.number_of_nodes()} nodes and {graph.number_of_edges()} edges")
    
    
    def add_inter_layer_edges(self, layer1: str, layer2: str, 
                              edge_list: List[Tuple[str, str, float]]):
        """
        Add edges between layers
        
        Args:
            layer1: First layer name
            layer2: Second layer name
            edge_list: List of (node1, node2, weight) tuples
        """
        key = f"{layer1}-{layer2}"
        self.inter_layer_edges[key] = edge_list
        print(f"✅ Added {len(edge_list)} inter-layer edges between '{layer1}' and '{layer2}'")
    
    
    def build_stock_layer(self, corr_matrix, threshold=0.3):
        """
        Build stock-stock correlation layer
        
        Args:
            corr_matrix: Correlation matrix of stock returns
            threshold: Minimum correlation for edge creation
        """
        from ..network.network_builder import CorrelationNetwork
        
        net = CorrelationNetwork(threshold=threshold, method='fixed')
        G = net.build_network(corr_matrix)
        
        self.add_layer('stock', G)
        return G
    
    
    def build_sector_layer(self, sector_mapping_df, stock_layer):
        """
        Build sector-sector layer based on stock connections
        
        Args:
            sector_mapping_df: DataFrame with columns ['Ticker', 'Sector']
            stock_layer: Stock-layer graph
        """
        # Create sector graph
        sectors = sector_mapping_df['Sector'].unique()
        G_sector = nx.Graph()
        G_sector.add_nodes_from(sectors)
        
        # Count connections between sectors based on stock connections
        sector_connections = {}
        
        for edge in stock_layer.edges(data=True):
            stock1, stock2 = edge[0], edge[1]
            weight = edge[2].get('weight', 1)
            
            # Get sectors
            sec1 = sector_mapping_df[sector_mapping_df['Ticker_Clean'] == stock1.replace('.NS', '')]['Sector'].values
            sec2 = sector_mapping_df[sector_mapping_df['Ticker_Clean'] == stock2.replace('.NS', '')]['Sector'].values
            
            if len(sec1) > 0 and len(sec2) > 0:
                sec1, sec2 = sec1[0], sec2[0]
                
                if sec1 != sec2:  # Inter-sector connection
                    key = tuple(sorted([sec1, sec2]))
                    if key not in sector_connections:
                        sector_connections[key] = 0
                    sector_connections[key] += weight
        
        # Add edges to sector graph
        for (sec1, sec2), weight in sector_connections.items():
            G_sector.add_edge(sec1, sec2, weight=weight)
        
        self.add_layer('sector', G_sector)
        
        # Build stock-sector membership edges
        stock_sector_edges = []
        for _, row in sector_mapping_df.iterrows():
            ticker = row['Ticker']
            sector = row['Sector']
            stock_sector_edges.append((ticker, sector, 1.0))
        
        self.add_inter_layer_edges('stock', 'sector', stock_sector_edges)
        
        return G_sector
    
    
    def build_macro_layer(self, macro_variables: List[str], 
                         sector_macro_connections: pd.DataFrame):
        """
        Build macro-economic layer
        
        Args:
            macro_variables: List of macro variable names
            sector_macro_connections: DataFrame with columns ['Sector', 'Macro_Var', 'Weight']
        """
        # Create macro graph
        G_macro = nx.Graph()
        G_macro.add_nodes_from(macro_variables)
        
        # Macros are often correlated with each other
        # For now, create a fully connected graph (can be refined with actual correlations)
        for i, var1 in enumerate(macro_variables):
            for var2 in macro_variables[i+1:]:
                G_macro.add_edge(var1, var2, weight=0.5)
        
        self.add_layer('macro', G_macro)
        
        # Add sector-macro connections
        if sector_macro_connections is not None:
            sector_macro_edges = []
            for _, row in sector_macro_connections.iterrows():
                sector_macro_edges.append((row['Sector'], row['Macro_Var'], row['Weight']))
            
            self.add_inter_layer_edges('sector', 'macro', sector_macro_edges)
        
        return G_macro
    
    
    def compute_layer_metrics(self, layer_name: str) -> Dict:
        """Compute metrics for a specific layer"""
        if layer_name not in self.layers:
            raise ValueError(f"Layer '{layer_name}' not found")
        
        G = self.layers[layer_name]
        
        metrics = {
            'n_nodes': G.number_of_nodes(),
            'n_edges': G.number_of_edges(),
            'density': nx.density(G),
            'avg_clustering': nx.average_clustering(G) if G.number_of_edges() > 0 else 0,
        }
        
        if nx.is_connected(G):
            metrics['avg_shortest_path'] = nx.average_shortest_path_length(G)
        else:
            metrics['avg_shortest_path'] = np.nan
        
        return metrics
    
    
    def compute_cross_layer_influence(self, source_layer: str, target_layer: str) -> pd.DataFrame:
        """
        Compute influence scores from source layer to target layer
        Uses PageRank-style propagation across layers
        
        Returns:
            DataFrame with influence scores
        """
        # Get inter-layer edges
        key = f"{source_layer}-{target_layer}"
        if key not in self.inter_layer_edges:
            print(f"No inter-layer edges found for {key}")
            return None
        
        # Build influence matrix
        source_nodes = list(self.layers[source_layer].nodes())
        target_nodes = list(self.layers[target_layer].nodes())
        
        influence_matrix = np.zeros((len(target_nodes), len(source_nodes)))
        
        for source_node, target_node, weight in self.inter_layer_edges[key]:
            if source_node in source_nodes and target_node in target_nodes:
                i = target_nodes.index(target_node)
                j = source_nodes.index(source_node)
                influence_matrix[i, j] = weight
        
        # Normalize
        row_sums = influence_matrix.sum(axis=1, keepdims=True)
        row_sums[row_sums == 0] = 1  # Avoid division by zero
        influence_matrix = influence_matrix / row_sums
        
        df = pd.DataFrame(
            influence_matrix,
            index=target_nodes,
            columns=source_nodes
        )
        
        return df
    
    
    def propagate_shock(self, shock_node: str, shock_layer: str, 
                       intensity: float = 1.0, damping: float = 0.85) -> Dict[str, Dict[str, float]]:
        """
        Simulate shock propagation through multi-layer network
        
        Args:
            shock_node: Node where shock originates
            shock_layer: Layer where shock originates
            intensity: Initial shock intensity
            damping: Damping factor (similar to PageRank)
            
        Returns:
            Dictionary of {layer: {node: impact_score}}
        """
        impact = {}
        
        # Initialize
        for layer_name in self.layers:
            impact[layer_name] = {node: 0.0 for node in self.layers[layer_name].nodes()}
        
        # Set initial shock
        if shock_node in impact[shock_layer]:
            impact[shock_layer][shock_node] = intensity
        
        # Propagate within layer
        for layer_name, graph in self.layers.items():
            if layer_name == shock_layer:
                # Use PageRank-style propagation
                initial = {node: 0.0 for node in graph.nodes()}
                initial[shock_node] = intensity
                
                propagated = nx.pagerank(graph, alpha=damping, 
                                        personalization=initial, 
                                        weight='weight')
                
                for node, score in propagated.items():
                    impact[layer_name][node] = score
        
        # Propagate across layers
        # Simplified: multiply by inter-layer edge weights
        for edge_key, edge_list in self.inter_layer_edges.items():
            layer1, layer2 = edge_key.split('-')
            
            for node1, node2, weight in edge_list:
                if node1 in impact[layer1]:
                    transfer = impact[layer1][node1] * weight * damping
                    impact[layer2][node2] += transfer
        
        return impact
    
    
    def visualize_layers(self, figsize=(18, 6)):
        """
        Visualize all layers side by side
        """
        n_layers = len(self.layers)
        fig, axes = plt.subplots(1, n_layers, figsize=figsize)
        
        if n_layers == 1:
            axes = [axes]
        
        for idx, (layer_name, graph) in enumerate(self.layers.items()):
            ax = axes[idx]
            
            pos = nx.spring_layout(graph, seed=42)
            
            nx.draw_networkx_nodes(graph, pos, node_size=300, 
                                  node_color='lightblue', alpha=0.7, ax=ax)
            nx.draw_networkx_edges(graph, pos, alpha=0.3, ax=ax)
            nx.draw_networkx_labels(graph, pos, font_size=8, ax=ax)
            
            ax.set_title(f"{layer_name.upper()} Layer\n({graph.number_of_nodes()} nodes, {graph.number_of_edges()} edges)")
            ax.axis('off')
        
        plt.tight_layout()
        return fig
    
    
    def summary(self):
        """Print summary of multi-layer network"""
        print("=" * 60)
        print("Multi-Layer Financial Network Summary")
        print("=" * 60)
        print(f"Number of Layers: {len(self.layers)}")
        print()
        
        for layer_name, graph in self.layers.items():
            metrics = self.compute_layer_metrics(layer_name)
            print(f"Layer: {layer_name.upper()}")
            print(f"  Nodes: {metrics['n_nodes']}")
            print(f"  Edges: {metrics['n_edges']}")
            print(f"  Density: {metrics['density']:.4f}")
            print(f"  Avg Clustering: {metrics['avg_clustering']:.4f}")
            print()
        
        print("Inter-layer Connections:")
        for key, edges in self.inter_layer_edges.items():
            print(f"  {key}: {len(edges)} edges")
        
        print("=" * 60)


if __name__ == "__main__":
    print("Multi-Layer Network Module - Example")
    
    # Create example multi-layer network
    mln = MultiLayerFinancialNetwork()
    
    # Stock layer (example)
    G_stock = nx.karate_club_graph()
    mln.add_layer('stock', G_stock)
    
    # Sector layer (example)
    G_sector = nx.complete_graph(5)
    mln.add_layer('sector', G_sector)
    
    # Print summary
    mln.summary()
    
    print("\n✅ Multi-layer network module working correctly!")

