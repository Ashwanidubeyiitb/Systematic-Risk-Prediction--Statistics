"""
Main Pipeline for Systemic Risk Analysis
Orchestrates data loading, processing, network analysis, and risk indicator computation
"""

import pandas as pd
import numpy as np
import yaml
import os
from datetime import datetime

# Import custom modules
from rmt.marchenko_pastur import RMTFilter
from network.network_builder import CorrelationNetwork
from multilayer.multilayer_network import MultiLayerFinancialNetwork
from knowledge_graph.kg_builder import FinancialKnowledgeGraph, create_sector_macro_template
from risk_indicators.systemic_risk import SystemicRiskIndicators


class SystemicRiskPipeline:
    """
    End-to-end pipeline for systemic risk analysis
    """
    
    def __init__(self, config_path='../config/config.yaml'):
        """
        Initialize pipeline with configuration
        
        Args:
            config_path: Path to configuration file
        """
        self.config = self.load_config(config_path)
        self.data = {}
        self.results = {}
        
        print("=" * 60)
        print("Systemic Risk Analysis Pipeline")
        print("=" * 60)
        print(f"Initialized at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print()
    
    
    def load_config(self, config_path):
        """Load configuration from YAML file"""
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                config = yaml.safe_load(f)
            print(f"✅ Configuration loaded from {config_path}")
            return config
        else:
            print(f"⚠️  Configuration file not found: {config_path}")
            print("Using default configuration")
            return self.default_config()
    
    
    def default_config(self):
        """Default configuration"""
        return {
            'data': {
                'start_date': '2006-01-01',
                'end_date': '2025-10-13',
            },
            'rolling_window': {
                'correlation_window': 120,
                'step_size': 5,
            },
            'network': {
                'correlation_threshold': 0.3,
                'method': 'fixed',
                'weighted': True,
            },
            'rmt': {
                'eigenvalue_threshold': 'marchenko_pastur',
            }
        }
    
    
    def load_data(self, data_dir='../data'):
        """
        Load all required data
        
        Args:
            data_dir: Base data directory
        """
        print("\n📂 Loading Data...")
        
        # Load stock data
        stock_path = f"{data_dir}/raw/stocks/all_stocks_combined.csv"
        if os.path.exists(stock_path):
            self.data['stocks'] = pd.read_csv(stock_path, index_col=0, parse_dates=True)
            print(f"✅ Stocks: {self.data['stocks'].shape}")
        else:
            print(f"❌ Stock data not found: {stock_path}")
        
        # Load sector mapping
        sector_path = f"{data_dir}/sector/sector_mapping.csv"
        if os.path.exists(sector_path):
            self.data['sectors'] = pd.read_csv(sector_path)
            print(f"✅ Sectors: {self.data['sectors'].shape}")
        else:
            print(f"❌ Sector data not found: {sector_path}")
        
        # Load macro data
        macro_path = f"{data_dir}/macro/macro_data.csv"
        if os.path.exists(macro_path):
            self.data['macro'] = pd.read_csv(macro_path, index_col=0, parse_dates=True)
            print(f"✅ Macro: {self.data['macro'].shape}")
        else:
            print(f"⚠️  Macro data not found: {macro_path}")
    
    
    def compute_returns(self):
        """Compute log returns from price data"""
        print("\n📊 Computing Returns...")
        
        if 'stocks' not in self.data:
            print("❌ No stock data loaded")
            return
        
        # Pivot to wide format if needed
        df = self.data['stocks']
        
        if 'Ticker' in df.columns:
            # Pivot to wide format
            price_pivot = df.pivot_table(index=df.index, columns='Ticker', values='Close')
        else:
            price_pivot = df
        
        # Compute log returns
        returns = np.log(price_pivot / price_pivot.shift(1))
        returns = returns.dropna()
        
        self.data['returns'] = returns
        print(f"✅ Returns computed: {returns.shape}")
        print(f"   Date range: {returns.index.min()} to {returns.index.max()}")
    
    
    def run_rmt_analysis(self):
        """Run Random Matrix Theory analysis"""
        print("\n🔬 Running RMT Analysis...")
        
        if 'returns' not in self.data:
            print("❌ No returns data available")
            return
        
        returns = self.data['returns']
        
        # Use a single window for RMT analysis
        window_size = self.config['rolling_window']['correlation_window']
        
        if len(returns) < window_size:
            print(f"⚠️  Not enough data for RMT (need {window_size} days, have {len(returns)})")
            return
        
        # Use recent data
        recent_returns = returns.iloc[-window_size:]
        
        # Apply RMT filter
        rmt = RMTFilter()
        filtered_corr = rmt.filter_correlation_matrix(recent_returns)
        
        self.results['rmt'] = {
            'filter': rmt,
            'filtered_correlation': filtered_corr,
        }
        
        rmt.summary()
    
    
    def build_networks(self):
        """Build correlation networks"""
        print("\n🕸️  Building Correlation Networks...")
        
        if 'returns' not in self.data:
            print("❌ No returns data available")
            return
        
        returns = self.data['returns']
        window = self.config['rolling_window']['correlation_window']
        step = self.config['rolling_window']['step_size']
        
        network_metrics_over_time = []
        
        # Rolling window network construction
        for i in range(window, len(returns), step):
            window_returns = returns.iloc[i-window:i]
            date = returns.index[i]
            
            # Compute correlation
            corr_matrix = window_returns.corr()
            
            # Build network
            net = CorrelationNetwork(
                threshold=self.config['network']['correlation_threshold'],
                method=self.config['network']['method'],
                weighted=self.config['network']['weighted']
            )
            
            G = net.build_network(corr_matrix)
            
            # Compute metrics
            metrics = net.compute_metrics()
            metrics['date'] = date
            network_metrics_over_time.append(metrics)
        
        # Convert to DataFrame
        network_metrics_df = pd.DataFrame(network_metrics_over_time)
        network_metrics_df.set_index('date', inplace=True)
        
        self.results['network_metrics'] = network_metrics_df
        
        print(f"✅ Network analysis complete: {len(network_metrics_df)} time points")
    
    
    def build_multilayer_network(self):
        """Build multi-layer network"""
        print("\n🏗️  Building Multi-Layer Network...")
        
        if 'returns' not in self.data or 'sectors' not in self.data:
            print("❌ Missing data for multi-layer network")
            return
        
        # Use recent data for visualization
        recent_returns = self.data['returns'].iloc[-120:]
        corr_matrix = recent_returns.corr()
        
        # Build multi-layer network
        mln = MultiLayerFinancialNetwork()
        
        # Stock layer
        mln.build_stock_layer(corr_matrix, threshold=0.3)
        
        # Sector layer
        mln.build_sector_layer(self.data['sectors'], mln.layers['stock'])
        
        # Macro layer (if available)
        if 'macro' in self.data:
            macro_vars = self.data['macro'].columns.tolist()
            sector_macro_df = create_sector_macro_template()
            mln.build_macro_layer(macro_vars, sector_macro_df)
        
        self.results['multilayer_network'] = mln
        
        mln.summary()
    
    
    def build_knowledge_graph(self):
        """Build knowledge graph"""
        print("\n🧠 Building Knowledge Graph...")
        
        if 'sectors' not in self.data:
            print("❌ Missing sector data")
            return
        
        kg = FinancialKnowledgeGraph()
        
        # Create stocks DataFrame
        tickers = self.data['returns'].columns.tolist()
        stocks_df = pd.DataFrame({
            'Ticker': tickers,
            'Name': tickers
        })
        
        # Build KG
        recent_corr = self.data['returns'].iloc[-120:].corr()
        
        kg.build_from_financial_data(
            stocks_df=stocks_df,
            sectors_df=self.data['sectors'],
            correlation_matrix=recent_corr,
            threshold=0.5
        )
        
        # Add sector-macro relations
        sector_macro_df = create_sector_macro_template()
        kg.add_sector_macro_relations(sector_macro_df)
        
        # Add crisis events
        for crisis in self.config.get('crisis_periods', []):
            kg.add_event(
                event_id=crisis['name'].replace(' ', '_'),
                event_type='crisis',
                date=crisis['start'],
                description=crisis['name']
            )
        
        self.results['knowledge_graph'] = kg
        
        kg.summary()
    
    
    def compute_risk_indicators(self):
        """Compute systemic risk indicators"""
        print("\n⚠️  Computing Systemic Risk Indicators...")
        
        if 'returns' not in self.data:
            print("❌ No returns data available")
            return
        
        sri = SystemicRiskIndicators()
        
        # Add crisis periods
        for crisis in self.config.get('crisis_periods', []):
            sri.add_crisis_period(crisis['name'], crisis['start'], crisis['end'])
        
        # Compute various indicators
        corr_indicators = sri.compute_correlation_based_indicators(
            self.data['returns'],
            window=self.config['rolling_window']['correlation_window'],
            step=self.config['rolling_window']['step_size']
        )
        
        vol_indicators = sri.compute_volatility_indicators(
            self.data['returns'],
            window=self.config['rolling_window']['correlation_window'],
            step=self.config['rolling_window']['step_size']
        )
        
        tail_indicators = sri.compute_tail_risk_indicators(
            self.data['returns'],
            window=self.config['rolling_window']['correlation_window'],
            step=self.config['rolling_window']['step_size']
        )
        
        # Combine all indicators
        all_indicators = sri.combine_indicators(corr_indicators, vol_indicators, tail_indicators)
        
        # Add network metrics if available
        if 'network_metrics' in self.results:
            all_indicators = pd.concat([all_indicators, self.results['network_metrics']], axis=1)
        
        self.results['risk_indicators'] = all_indicators
        self.results['sri_analyzer'] = sri
        
        sri.summary(all_indicators)
    
    
    def save_results(self, output_dir='../results'):
        """Save all results"""
        print(f"\n💾 Saving Results to {output_dir}/...")
        
        os.makedirs(output_dir, exist_ok=True)
        os.makedirs(f"{output_dir}/figures", exist_ok=True)
        os.makedirs(f"{output_dir}/tables", exist_ok=True)
        
        # Save risk indicators
        if 'risk_indicators' in self.results:
            self.results['risk_indicators'].to_csv(f"{output_dir}/tables/risk_indicators.csv")
            print("✅ Risk indicators saved")
        
        # Save network metrics
        if 'network_metrics' in self.results:
            self.results['network_metrics'].to_csv(f"{output_dir}/tables/network_metrics.csv")
            print("✅ Network metrics saved")
        
        # Export knowledge graph
        if 'knowledge_graph' in self.results:
            self.results['knowledge_graph'].export_to_neo4j_format(f"{output_dir}/knowledge_graph")
            print("✅ Knowledge graph exported")
        
        print("\n✅ All results saved!")
    
    
    def run_full_pipeline(self):
        """Run the complete pipeline"""
        self.load_data()
        self.compute_returns()
        self.run_rmt_analysis()
        self.build_networks()
        self.build_multilayer_network()
        self.build_knowledge_graph()
        self.compute_risk_indicators()
        self.save_results()
        
        print("\n" + "=" * 60)
        print("✅ PIPELINE COMPLETE!")
        print("=" * 60)


if __name__ == "__main__":
    # Run pipeline
    pipeline = SystemicRiskPipeline()
    pipeline.run_full_pipeline()

