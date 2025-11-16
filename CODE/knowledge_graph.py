"""
Knowledge Graph Construction for Financial Systems
Integrates stocks, sectors, macros, and news/events
"""

import pandas as pd
import networkx as nx
from typing import List, Dict, Tuple
import json


class FinancialKnowledgeGraph:
    """
    Knowledge Graph for financial systemic risk
    """
    
    def __init__(self):
        self.graph = nx.MultiDiGraph()  # Directed graph with multiple edge types
        self.node_types = {}
        self.edge_types = {}
        
    
    def add_entity(self, entity_id: str, entity_type: str, attributes: Dict = None):
        """
        Add entity (node) to knowledge graph
        
        Args:
            entity_id: Unique identifier
            entity_type: Type (stock, sector, macro, news, event)
            attributes: Dictionary of attributes
        """
        if attributes is None:
            attributes = {}
        
        self.graph.add_node(entity_id, 
                           entity_type=entity_type,
                           **attributes)
        
        self.node_types[entity_id] = entity_type
    
    
    def add_relation(self, source: str, target: str, relation_type: str, 
                    weight: float = 1.0, attributes: Dict = None):
        """
        Add relation (edge) to knowledge graph
        
        Args:
            source: Source entity ID
            target: Target entity ID
            relation_type: Type of relation (belongs_to, affects, correlates_with, etc.)
            weight: Edge weight
            attributes: Additional attributes
        """
        if attributes is None:
            attributes = {}
        
        self.graph.add_edge(source, target,
                           relation_type=relation_type,
                           weight=weight,
                           **attributes)
        
        edge_key = f"{source}-{relation_type}-{target}"
        self.edge_types[edge_key] = relation_type
    
    
    def build_from_financial_data(self, 
                                  stocks_df: pd.DataFrame,
                                  sectors_df: pd.DataFrame,
                                  macro_df: pd.DataFrame = None,
                                  correlation_matrix: pd.DataFrame = None,
                                  threshold: float = 0.5):
        """
        Build KG from financial data
        
        Args:
            stocks_df: Stock information (columns: ticker, name, ...)
            sectors_df: Sector mapping (columns: ticker, sector, industry)
            macro_df: Macro variables (optional)
            correlation_matrix: Stock correlation matrix (optional)
            threshold: Correlation threshold for edges
        """
        # Add stock entities
        print("Adding stock entities...")
        for _, row in stocks_df.iterrows():
            self.add_entity(
                entity_id=row['Ticker'],
                entity_type='stock',
                attributes={'name': row.get('Name', row['Ticker'])}
            )
        
        # Add sector entities and stock-sector relations
        print("Adding sectors and stock-sector relations...")
        unique_sectors = sectors_df['Sector'].unique()
        for sector in unique_sectors:
            self.add_entity(
                entity_id=sector,
                entity_type='sector'
            )
        
        for _, row in sectors_df.iterrows():
            self.add_relation(
                source=row['Ticker'],
                target=row['Sector'],
                relation_type='belongs_to',
                weight=1.0
            )
        
        # Add macro entities
        if macro_df is not None:
            print("Adding macro entities...")
            for macro_var in macro_df.columns:
                self.add_entity(
                    entity_id=macro_var,
                    entity_type='macro'
                )
        
        # Add stock correlation edges
        if correlation_matrix is not None:
            print("Adding stock correlation edges...")
            stocks = correlation_matrix.columns
            for i, stock1 in enumerate(stocks):
                for stock2 in stocks[i+1:]:
                    corr = correlation_matrix.loc[stock1, stock2]
                    if abs(corr) >= threshold:
                        self.add_relation(
                            source=stock1,
                            target=stock2,
                            relation_type='correlates_with',
                            weight=abs(corr),
                            attributes={'correlation': corr}
                        )
        
        print(f"✅ Knowledge Graph built: {self.graph.number_of_nodes()} nodes, {self.graph.number_of_edges()} edges")
    
    
    def add_sector_macro_relations(self, sector_macro_df: pd.DataFrame):
        """
        Add relations between sectors and macro variables
        
        Args:
            sector_macro_df: DataFrame with columns ['Sector', 'Macro_Var', 'Relation', 'Weight']
        """
        for _, row in sector_macro_df.iterrows():
            self.add_relation(
                source=row['Sector'],
                target=row['Macro_Var'],
                relation_type=row.get('Relation', 'affected_by'),
                weight=row.get('Weight', 1.0)
            )
    
    
    def add_event(self, event_id: str, event_type: str, 
                 date: str, description: str = "",
                 affected_entities: List[Tuple[str, float]] = None):
        """
        Add event node and its impact on entities
        
        Args:
            event_id: Unique event identifier
            event_type: Type (crisis, policy, news, etc.)
            date: Event date
            description: Event description
            affected_entities: List of (entity_id, impact_score) tuples
        """
        self.add_entity(
            entity_id=event_id,
            entity_type='event',
            attributes={
                'event_type': event_type,
                'date': date,
                'description': description
            }
        )
        
        if affected_entities:
            for entity_id, impact in affected_entities:
                self.add_relation(
                    source=event_id,
                    target=entity_id,
                    relation_type='impacts',
                    weight=impact
                )
    
    
    def get_subgraph(self, entity_id: str, radius: int = 1) -> nx.Graph:
        """
        Get subgraph around an entity
        
        Args:
            entity_id: Center entity
            radius: Number of hops
            
        Returns:
            Subgraph
        """
        # Get neighbors within radius
        nodes = {entity_id}
        for _ in range(radius):
            new_nodes = set()
            for node in nodes:
                new_nodes.update(self.graph.predecessors(node))
                new_nodes.update(self.graph.successors(node))
            nodes.update(new_nodes)
        
        return self.graph.subgraph(nodes).copy()
    
    
    def find_paths(self, source: str, target: str, relation_type: str = None) -> List[List[str]]:
        """
        Find paths between two entities
        
        Args:
            source: Source entity
            target: Target entity
            relation_type: Filter by relation type (optional)
            
        Returns:
            List of paths
        """
        if relation_type:
            # Filter edges by type
            filtered_edges = [(u, v) for u, v, d in self.graph.edges(data=True)
                            if d.get('relation_type') == relation_type]
            G = self.graph.edge_subgraph(filtered_edges)
        else:
            G = self.graph
        
        try:
            paths = list(nx.all_simple_paths(G, source, target, cutoff=5))
            return paths
        except nx.NetworkXNoPath:
            return []
    
    
    def compute_entity_importance(self, entity_type: str = None) -> pd.DataFrame:
        """
        Compute importance scores for entities using centrality measures
        
        Args:
            entity_type: Filter by entity type (optional)
            
        Returns:
            DataFrame with importance scores
        """
        # Filter nodes by type if specified
        if entity_type:
            nodes = [n for n, d in self.graph.nodes(data=True) 
                    if d.get('entity_type') == entity_type]
            G = self.graph.subgraph(nodes)
        else:
            G = self.graph
        
        # Compute centrality measures
        degree_cent = nx.degree_centrality(G)
        betweenness = nx.betweenness_centrality(G)
        pagerank = nx.pagerank(G, weight='weight')
        
        df = pd.DataFrame({
            'entity': list(G.nodes()),
            'degree_centrality': [degree_cent[n] for n in G.nodes()],
            'betweenness': [betweenness[n] for n in G.nodes()],
            'pagerank': [pagerank[n] for n in G.nodes()],
        })
        
        # Add entity type
        df['entity_type'] = [self.node_types.get(n, 'unknown') for n in G.nodes()]
        
        # Sort by pagerank
        df = df.sort_values('pagerank', ascending=False)
        
        return df
    
    
    def export_to_neo4j_format(self, output_dir: str):
        """
        Export KG to Neo4j-compatible CSV files
        
        Args:
            output_dir: Output directory
        """
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        # Export nodes
        nodes_data = []
        for node, attrs in self.graph.nodes(data=True):
            node_dict = {'id': node}
            node_dict.update(attrs)
            nodes_data.append(node_dict)
        
        nodes_df = pd.DataFrame(nodes_data)
        nodes_df.to_csv(f"{output_dir}/nodes.csv", index=False)
        
        # Export edges
        edges_data = []
        for u, v, attrs in self.graph.edges(data=True):
            edge_dict = {'source': u, 'target': v}
            edge_dict.update(attrs)
            edges_data.append(edge_dict)
        
        edges_df = pd.DataFrame(edges_data)
        edges_df.to_csv(f"{output_dir}/edges.csv", index=False)
        
        print(f"✅ Exported to {output_dir}/")
        print(f"   nodes.csv: {len(nodes_df)} nodes")
        print(f"   edges.csv: {len(edges_df)} edges")
    
    
    def summary(self):
        """Print KG summary"""
        print("=" * 60)
        print("Knowledge Graph Summary")
        print("=" * 60)
        print(f"Total Nodes: {self.graph.number_of_nodes()}")
        print(f"Total Edges: {self.graph.number_of_edges()}")
        print()
        
        # Count by entity type
        entity_counts = {}
        for node, data in self.graph.nodes(data=True):
            etype = data.get('entity_type', 'unknown')
            entity_counts[etype] = entity_counts.get(etype, 0) + 1
        
        print("Entity Types:")
        for etype, count in sorted(entity_counts.items()):
            print(f"  {etype}: {count}")
        print()
        
        # Count by relation type
        relation_counts = {}
        for u, v, data in self.graph.edges(data=True):
            rtype = data.get('relation_type', 'unknown')
            relation_counts[rtype] = relation_counts.get(rtype, 0) + 1
        
        print("Relation Types:")
        for rtype, count in sorted(relation_counts.items()):
            print(f"  {rtype}: {count}")
        
        print("=" * 60)


def create_sector_macro_template():
    """
    Create template for sector-macro relationships
    """
    relations = [
        # Banking sensitive to rates and credit
        ("Financial Services", "Repo_Rate", "sensitive_to", 0.9),
        ("Financial Services", "GDP_Growth", "sensitive_to", 0.7),
        ("Financial Services", "USD_INR", "sensitive_to", 0.5),
        
        # IT sensitive to USD/INR
        ("Information Technology", "USD_INR", "sensitive_to", 0.9),
        ("Information Technology", "GDP_Growth", "sensitive_to", 0.6),
        
        # Oil & Gas sensitive to crude
        ("Oil & Gas", "Crude_Oil_USD", "sensitive_to", 0.95),
        ("Oil & Gas", "USD_INR", "sensitive_to", 0.7),
        
        # Auto sensitive to rates and IIP
        ("Automobile", "Repo_Rate", "sensitive_to", 0.7),
        ("Automobile", "IIP_Growth", "sensitive_to", 0.8),
        
        # Pharma sensitive to USD
        ("Pharmaceuticals", "USD_INR", "sensitive_to", 0.6),
        
        # Metals sensitive to IIP and global growth
        ("Metals & Mining", "IIP_Growth", "sensitive_to", 0.8),
        ("Metals & Mining", "GDP_Growth", "sensitive_to", 0.7),
        
        # FMCG sensitive to inflation
        ("FMCG", "CPI_Inflation", "sensitive_to", 0.7),
        ("FMCG", "GDP_Growth", "sensitive_to", 0.6),
    ]
    
    df = pd.DataFrame(relations, columns=['Sector', 'Macro_Var', 'Relation', 'Weight'])
    return df


if __name__ == "__main__":
    print("Knowledge Graph Module - Example")
    
    # Create example KG
    kg = FinancialKnowledgeGraph()
    
    # Add sample entities
    kg.add_entity("TCS", "stock", {"name": "Tata Consultancy Services"})
    kg.add_entity("INFY", "stock", {"name": "Infosys"})
    kg.add_entity("Information Technology", "sector")
    kg.add_entity("USD_INR", "macro")
    
    # Add relations
    kg.add_relation("TCS", "Information Technology", "belongs_to")
    kg.add_relation("INFY", "Information Technology", "belongs_to")
    kg.add_relation("TCS", "INFY", "correlates_with", weight=0.8)
    kg.add_relation("Information Technology", "USD_INR", "sensitive_to", weight=0.9)
    
    # Print summary
    kg.summary()
    
    print("\n✅ Knowledge Graph module working correctly!")

