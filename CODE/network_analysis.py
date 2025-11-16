"""
Network Construction from Correlation Matrices
"""

import numpy as np
import pandas as pd
import networkx as nx
from scipy.spatial.distance import squareform, pdist
from scipy.cluster.hierarchy import linkage, dendrogram
import matplotlib.pyplot as plt


class CorrelationNetwork:
    """
    Build and analyze correlation-based financial networks
    """
    
    def __init__(self, threshold=0.3, method='fixed', weighted=True):
        """
        Args:
            threshold: Correlation threshold for edge creation
            method: 'fixed', 'quantile', 'mst', 'mst_plus'
            weighted: Whether to keep edge weights (correlation values)
        """
        self.threshold = threshold
        self.method = method
        self.weighted = weighted
        self.graph = None
        
    
    def build_network(self, corr_matrix):
        """
        Build network from correlation matrix
        
        Args:
            corr_matrix: Correlation matrix (DataFrame or numpy array)
            
        Returns:
            NetworkX graph
        """
        if isinstance(corr_matrix, pd.DataFrame):
            nodes = corr_matrix.columns.tolist()
            corr_array = corr_matrix.values
        else:
            nodes = [f"Node_{i}" for i in range(corr_matrix.shape[0])]
            corr_array = corr_matrix
        
        # Create graph based on method
        if self.method == 'fixed':
            G = self._build_threshold_network(corr_array, nodes)
            
        elif self.method == 'quantile':
            G = self._build_quantile_network(corr_array, nodes)
            
        elif self.method == 'mst':
            G = self._build_mst(corr_array, nodes)
            
        elif self.method == 'mst_plus':
            G = self._build_mst_plus(corr_array, nodes)
            
        else:
            raise ValueError(f"Unknown method: {self.method}")
        
        self.graph = G
        return G
    
    
    def _build_threshold_network(self, corr_array, nodes):
        """Build network using fixed threshold"""
        G = nx.Graph()
        G.add_nodes_from(nodes)
        
        n = len(nodes)
        for i in range(n):
            for j in range(i+1, n):
                corr = corr_array[i, j]
                if abs(corr) >= self.threshold:
                    weight = abs(corr) if self.weighted else 1
                    G.add_edge(nodes[i], nodes[j], 
                             weight=weight, 
                             correlation=corr)
        
        return G
    
    
    def _build_quantile_network(self, corr_array, nodes):
        """Build network using quantile threshold"""
        # Get upper triangle correlations
        upper_triangle = corr_array[np.triu_indices_from(corr_array, k=1)]
        abs_corrs = np.abs(upper_triangle)
        
        # Calculate threshold at specified quantile
        threshold_val = np.quantile(abs_corrs, self.threshold)
        
        # Build network
        self.threshold = threshold_val  # Update threshold
        return self._build_threshold_network(corr_array, nodes)
    
    
    def _build_mst(self, corr_array, nodes):
        """Build Minimum Spanning Tree"""
        # Convert correlation to distance
        # distance = 1 - |correlation|
        n = len(nodes)
        distance_matrix = np.zeros((n, n))
        
        for i in range(n):
            for j in range(n):
                if i != j:
                    distance_matrix[i, j] = 1 - abs(corr_array[i, j])
        
        # Create complete graph with distances
        G_complete = nx.Graph()
        for i in range(n):
            for j in range(i+1, n):
                G_complete.add_edge(nodes[i], nodes[j], 
                                   weight=distance_matrix[i, j],
                                   correlation=corr_array[i, j])
        
        # Compute MST
        mst = nx.minimum_spanning_tree(G_complete, weight='weight')
        
        # Convert distances back to correlations for edge weights
        if self.weighted:
            for u, v in mst.edges():
                corr = corr_array[nodes.index(u), nodes.index(v)]
                mst[u][v]['weight'] = abs(corr)
        
        return mst
    
    
    def _build_mst_plus(self, corr_array, nodes):
        """Build MST + strongest additional edges"""
        # Start with MST
        G = self._build_mst(corr_array, nodes)
        
        # Add edges above threshold that aren't in MST
        n = len(nodes)
        for i in range(n):
            for j in range(i+1, n):
                if not G.has_edge(nodes[i], nodes[j]):
                    corr = corr_array[i, j]
                    if abs(corr) >= self.threshold:
                        weight = abs(corr) if self.weighted else 1
                        G.add_edge(nodes[i], nodes[j],
                                 weight=weight,
                                 correlation=corr)
        
        return G
    
    
    def get_adjacency_matrix(self):
        """Get adjacency matrix as DataFrame"""
        if self.graph is None:
            raise ValueError("Must build network first")
        
        adj_matrix = nx.adjacency_matrix(self.graph, weight='weight')
        nodes = list(self.graph.nodes())
        
        df = pd.DataFrame(
            adj_matrix.todense(),
            index=nodes,
            columns=nodes
        )
        
        return df
    
    
    def compute_metrics(self):
        """
        Compute network metrics
        
        Returns:
            Dictionary of metrics
        """
        if self.graph is None:
            raise ValueError("Must build network first")
        
        G = self.graph
        
        metrics = {}
        
        # Global metrics
        metrics['n_nodes'] = G.number_of_nodes()
        metrics['n_edges'] = G.number_of_edges()
        metrics['density'] = nx.density(G)
        
        # Check if connected
        if nx.is_connected(G):
            metrics['avg_shortest_path'] = nx.average_shortest_path_length(G)
            metrics['diameter'] = nx.diameter(G)
        else:
            metrics['avg_shortest_path'] = np.nan
            metrics['diameter'] = np.nan
            metrics['n_components'] = nx.number_connected_components(G)
        
        # Clustering
        metrics['avg_clustering'] = nx.average_clustering(G, weight='weight')
        
        # Assortativity
        metrics['assortativity'] = nx.degree_assortativity_coefficient(G)
        
        # Modularity (community detection)
        try:
            from community import community_louvain
            partition = community_louvain.best_partition(G, weight='weight')
            metrics['modularity'] = community_louvain.modularity(partition, G, weight='weight')
            metrics['n_communities'] = len(set(partition.values()))
        except ImportError:
            metrics['modularity'] = np.nan
            metrics['n_communities'] = np.nan
        
        # Centrality measures
        degree_centrality = nx.degree_centrality(G)
        betweenness = nx.betweenness_centrality(G, weight='weight')
        eigenvector = nx.eigenvector_centrality(G, weight='weight', max_iter=1000)
        
        metrics['max_degree_centrality'] = max(degree_centrality.values())
        metrics['avg_degree_centrality'] = np.mean(list(degree_centrality.values()))
        metrics['max_betweenness'] = max(betweenness.values())
        metrics['avg_betweenness'] = np.mean(list(betweenness.values()))
        
        # Adjacency matrix eigenvalues
        adj_matrix = nx.adjacency_matrix(G, weight='weight').todense()
        eigenvalues = np.linalg.eigvalsh(adj_matrix)
        eigenvalues = np.sort(eigenvalues)[::-1]
        
        metrics['largest_eigenvalue'] = eigenvalues[0]
        metrics['spectral_gap'] = eigenvalues[0] - eigenvalues[1] if len(eigenvalues) > 1 else 0
        
        return metrics
    
    
    def compute_node_metrics(self):
        """
        Compute node-level metrics
        
        Returns:
            DataFrame with metrics for each node
        """
        if self.graph is None:
            raise ValueError("Must build network first")
        
        G = self.graph
        
        # Centrality measures
        degree_cent = nx.degree_centrality(G)
        betweenness = nx.betweenness_centrality(G, weight='weight')
        closeness = nx.closeness_centrality(G, distance='weight')
        eigenvector = nx.eigenvector_centrality(G, weight='weight', max_iter=1000)
        pagerank = nx.pagerank(G, weight='weight')
        
        # Clustering coefficient
        clustering = nx.clustering(G, weight='weight')
        
        # Create DataFrame
        df = pd.DataFrame({
            'node': list(G.nodes()),
            'degree': [G.degree(node) for node in G.nodes()],
            'degree_centrality': [degree_cent[node] for node in G.nodes()],
            'betweenness_centrality': [betweenness[node] for node in G.nodes()],
            'closeness_centrality': [closeness[node] for node in G.nodes()],
            'eigenvector_centrality': [eigenvector[node] for node in G.nodes()],
            'pagerank': [pagerank[node] for node in G.nodes()],
            'clustering_coefficient': [clustering[node] for node in G.nodes()],
        })
        
        return df
    
    
    def plot_network(self, figsize=(12, 10), layout='spring'):
        """
        Plot network visualization
        """
        if self.graph is None:
            raise ValueError("Must build network first")
        
        fig, ax = plt.subplots(figsize=figsize)
        
        # Choose layout
        if layout == 'spring':
            pos = nx.spring_layout(self.graph, k=0.3, iterations=50, seed=42)
        elif layout == 'circular':
            pos = nx.circular_layout(self.graph)
        elif layout == 'kamada_kawai':
            pos = nx.kamada_kawai_layout(self.graph)
        else:
            pos = nx.spring_layout(self.graph, seed=42)
        
        # Node sizes based on degree
        degrees = dict(self.graph.degree())
        node_sizes = [300 + 50 * degrees[node] for node in self.graph.nodes()]
        
        # Edge widths based on weights
        if self.weighted:
            weights = [self.graph[u][v]['weight'] for u, v in self.graph.edges()]
            edge_widths = [1 + 3 * w for w in weights]
        else:
            edge_widths = 1
        
        # Draw
        nx.draw_networkx_nodes(self.graph, pos, node_size=node_sizes,
                              node_color='lightblue', alpha=0.7, ax=ax)
        nx.draw_networkx_edges(self.graph, pos, width=edge_widths,
                              alpha=0.3, ax=ax)
        nx.draw_networkx_labels(self.graph, pos, font_size=8, ax=ax)
        
        ax.set_title(f"Correlation Network ({self.method}, threshold={self.threshold:.2f})")
        ax.axis('off')
        
        plt.tight_layout()
        return fig
    
    
    def summary(self):
        """Print network summary"""
        if self.graph is None:
            raise ValueError("Must build network first")
        
        metrics = self.compute_metrics()
        
        print("=" * 60)
        print("Network Summary")
        print("=" * 60)
        print(f"Method:              {self.method}")
        print(f"Threshold:           {self.threshold:.3f}")
        print(f"Nodes:               {metrics['n_nodes']}")
        print(f"Edges:               {metrics['n_edges']}")
        print(f"Density:             {metrics['density']:.4f}")
        print(f"Avg Clustering:      {metrics['avg_clustering']:.4f}")
        print(f"Modularity:          {metrics['modularity']:.4f}")
        print(f"Largest Eigenvalue:  {metrics['largest_eigenvalue']:.4f}")
        print("=" * 60)


if __name__ == "__main__":
    # Example usage
    print("Network Builder Module - Example")
    
    # Generate random correlation matrix
    np.random.seed(42)
    n = 30
    random_matrix = np.random.randn(n, n)
    corr_matrix = np.corrcoef(random_matrix)
    
    # Build network
    net = CorrelationNetwork(threshold=0.3, method='fixed')
    G = net.build_network(corr_matrix)
    
    # Print summary
    net.summary()
    
    print("\n✅ Network module working correctly!")

