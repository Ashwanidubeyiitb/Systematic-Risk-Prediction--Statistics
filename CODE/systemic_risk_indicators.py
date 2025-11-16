"""
Systemic Risk Indicators
Compute various measures of financial fragility and contagion
"""

import numpy as np
import pandas as pd
from typing import Dict, List
import matplotlib.pyplot as plt
import seaborn as sns


class SystemicRiskIndicators:
    """
    Compute and track systemic risk indicators over time
    """
    
    def __init__(self):
        self.indicators = pd.DataFrame()
        self.crisis_periods = []
        
    
    def add_crisis_period(self, name: str, start_date: str, end_date: str):
        """
        Add crisis period for validation
        
        Args:
            name: Crisis name
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
        """
        self.crisis_periods.append({
            'name': name,
            'start': pd.to_datetime(start_date),
            'end': pd.to_datetime(end_date)
        })
    
    
    def compute_correlation_based_indicators(self, 
                                            returns_df: pd.DataFrame,
                                            window: int = 120,
                                            step: int = 5) -> pd.DataFrame:
        """
        Compute rolling correlation-based indicators
        
        Args:
            returns_df: Stock returns DataFrame (T x N)
            window: Rolling window size
            step: Step size for rolling window
            
        Returns:
            DataFrame with time series of indicators
        """
        results = []
        
        # Rolling window computation
        for i in range(window, len(returns_df), step):
            window_data = returns_df.iloc[i-window:i]
            date = returns_df.index[i]
            
            # Compute correlation matrix
            corr_matrix = window_data.corr()
            
            # Average correlation
            n = len(corr_matrix)
            avg_corr = (corr_matrix.sum().sum() - n) / (n * (n - 1))
            
            # Correlation dispersion
            upper_triangle = corr_matrix.values[np.triu_indices_from(corr_matrix.values, k=1)]
            corr_std = np.std(upper_triangle)
            
            # Eigenvalues
            eigenvalues = np.linalg.eigvalsh(corr_matrix.values)
            eigenvalues = np.sort(eigenvalues)[::-1]
            
            largest_eigenvalue = eigenvalues[0]
            
            # Participation ratio
            eigenvalues_norm = eigenvalues / np.sum(eigenvalues)
            participation_ratio = 1 / np.sum(eigenvalues_norm ** 2)
            
            # Absorption ratio (fraction of variance in first k eigenvalues)
            k = min(5, len(eigenvalues))
            absorption_ratio = np.sum(eigenvalues[:k]) / np.sum(eigenvalues)
            
            results.append({
                'date': date,
                'avg_correlation': avg_corr,
                'correlation_std': corr_std,
                'largest_eigenvalue': largest_eigenvalue,
                'participation_ratio': participation_ratio,
                'absorption_ratio': absorption_ratio,
            })
        
        df = pd.DataFrame(results)
        df.set_index('date', inplace=True)
        
        return df
    
    
    def compute_network_indicators(self, 
                                   network_metrics_df: pd.DataFrame) -> pd.DataFrame:
        """
        Extract systemic risk signals from network metrics
        
        Args:
            network_metrics_df: DataFrame with network metrics time series
            
        Returns:
            DataFrame with risk indicators
        """
        df = network_metrics_df.copy()
        
        # Normalize indicators (z-scores)
        for col in df.columns:
            if df[col].dtype in [np.float64, np.int64]:
                mean = df[col].mean()
                std = df[col].std()
                df[f'{col}_zscore'] = (df[col] - mean) / std
        
        # Composite risk score (simple average of z-scores)
        zscore_cols = [col for col in df.columns if col.endswith('_zscore')]
        if zscore_cols:
            df['composite_risk_score'] = df[zscore_cols].mean(axis=1)
        
        return df
    
    
    def compute_volatility_indicators(self, 
                                     returns_df: pd.DataFrame,
                                     window: int = 120,
                                     step: int = 5) -> pd.DataFrame:
        """
        Compute volatility-based indicators
        
        Args:
            returns_df: Stock returns
            window: Rolling window
            step: Step size
            
        Returns:
            DataFrame with volatility indicators
        """
        results = []
        
        for i in range(window, len(returns_df), step):
            window_data = returns_df.iloc[i-window:i]
            date = returns_df.index[i]
            
            # Average volatility
            volatilities = window_data.std()
            avg_volatility = volatilities.mean()
            
            # Cross-sectional volatility dispersion
            vol_dispersion = volatilities.std()
            
            # Turbulence (Mahalanobis distance)
            if len(window_data) > window_data.shape[1]:
                try:
                    cov_matrix = window_data.cov()
                    mean_returns = window_data.mean()
                    recent_returns = window_data.iloc[-1]
                    
                    diff = recent_returns - mean_returns
                    turbulence = np.dot(np.dot(diff, np.linalg.pinv(cov_matrix)), diff.T)
                except:
                    turbulence = np.nan
            else:
                turbulence = np.nan
            
            results.append({
                'date': date,
                'avg_volatility': avg_volatility,
                'volatility_dispersion': vol_dispersion,
                'turbulence': turbulence,
            })
        
        df = pd.DataFrame(results)
        df.set_index('date', inplace=True)
        
        return df
    
    
    def compute_tail_risk_indicators(self,
                                    returns_df: pd.DataFrame,
                                    window: int = 120,
                                    step: int = 5,
                                    quantile: float = 0.05) -> pd.DataFrame:
        """
        Compute tail risk indicators (VaR, CVaR)
        
        Args:
            returns_df: Stock returns
            window: Rolling window
            step: Step size
            quantile: VaR quantile (default 5%)
            
        Returns:
            DataFrame with tail risk indicators
        """
        results = []
        
        for i in range(window, len(returns_df), step):
            window_data = returns_df.iloc[i-window:i]
            date = returns_df.index[i]
            
            # Portfolio returns (equal weighted)
            portfolio_returns = window_data.mean(axis=1)
            
            # VaR
            var = np.quantile(portfolio_returns, quantile)
            
            # CVaR (Expected Shortfall)
            cvar = portfolio_returns[portfolio_returns <= var].mean()
            
            # Skewness
            skewness = portfolio_returns.skew()
            
            # Kurtosis (excess)
            kurtosis = portfolio_returns.kurtosis()
            
            results.append({
                'date': date,
                'var_5pct': var,
                'cvar_5pct': cvar,
                'skewness': skewness,
                'excess_kurtosis': kurtosis,
            })
        
        df = pd.DataFrame(results)
        df.set_index('date', inplace=True)
        
        return df
    
    
    def combine_indicators(self, *indicator_dfs) -> pd.DataFrame:
        """
        Combine multiple indicator DataFrames
        
        Args:
            *indicator_dfs: Variable number of indicator DataFrames
            
        Returns:
            Combined DataFrame
        """
        combined = pd.concat(indicator_dfs, axis=1)
        combined = combined.loc[:, ~combined.columns.duplicated()]  # Remove duplicate columns
        return combined
    
    
    def detect_regime_changes(self, indicator_series: pd.Series, 
                             threshold_percentile: float = 95) -> pd.DataFrame:
        """
        Detect regime changes (warning signals)
        
        Args:
            indicator_series: Time series of an indicator
            threshold_percentile: Percentile for threshold
            
        Returns:
            DataFrame with signals
        """
        threshold = np.percentile(indicator_series.dropna(), threshold_percentile)
        
        signals = pd.DataFrame({
            'value': indicator_series,
            'threshold': threshold,
            'signal': indicator_series > threshold
        })
        
        return signals
    
    
    def evaluate_early_warning(self, 
                              indicator_series: pd.Series,
                              lead_time_days: int = 60) -> Dict:
        """
        Evaluate early warning performance
        
        Args:
            indicator_series: Time series of risk indicator
            lead_time_days: Days before crisis to check for signals
            
        Returns:
            Dictionary with evaluation metrics
        """
        if not self.crisis_periods:
            print("⚠️  No crisis periods defined. Use add_crisis_period() first.")
            return {}
        
        results = {
            'true_positives': 0,
            'false_positives': 0,
            'true_negatives': 0,
            'false_negatives': 0,
            'crisis_detections': []
        }
        
        # Get signals
        signals = self.detect_regime_changes(indicator_series)
        
        # Check each crisis
        for crisis in self.crisis_periods:
            crisis_start = crisis['start']
            warning_period_start = crisis_start - pd.Timedelta(days=lead_time_days)
            
            # Check if signal occurred in warning period
            warning_signals = signals.loc[warning_period_start:crisis_start, 'signal']
            
            if warning_signals.any():
                results['true_positives'] += 1
                results['crisis_detections'].append({
                    'crisis': crisis['name'],
                    'detected': True,
                    'first_signal': warning_signals[warning_signals].index[0]
                })
            else:
                results['false_negatives'] += 1
                results['crisis_detections'].append({
                    'crisis': crisis['name'],
                    'detected': False
                })
        
        # Calculate metrics
        tp = results['true_positives']
        fn = results['false_negatives']
        
        results['sensitivity'] = tp / (tp + fn) if (tp + fn) > 0 else 0
        results['total_signals'] = signals['signal'].sum()
        
        return results
    
    
    def plot_indicators(self, indicators_df: pd.DataFrame, 
                       cols_to_plot: List[str] = None,
                       figsize=(15, 10)):
        """
        Plot systemic risk indicators over time
        
        Args:
            indicators_df: DataFrame with indicators
            cols_to_plot: Columns to plot (if None, plot all)
            figsize: Figure size
        """
        if cols_to_plot is None:
            cols_to_plot = indicators_df.columns.tolist()
        
        n_plots = len(cols_to_plot)
        fig, axes = plt.subplots(n_plots, 1, figsize=figsize, sharex=True)
        
        if n_plots == 1:
            axes = [axes]
        
        for idx, col in enumerate(cols_to_plot):
            ax = axes[idx]
            
            # Plot indicator
            indicators_df[col].plot(ax=ax, color='blue', linewidth=1.5)
            
            # Shade crisis periods
            for crisis in self.crisis_periods:
                ax.axvspan(crisis['start'], crisis['end'], 
                          alpha=0.2, color='red', label=crisis['name'])
            
            ax.set_ylabel(col.replace('_', ' ').title())
            ax.grid(True, alpha=0.3)
            
            if idx == 0:
                ax.legend(loc='upper left', fontsize=8)
        
        axes[-1].set_xlabel('Date')
        plt.tight_layout()
        
        return fig
    
    
    def summary(self, indicators_df: pd.DataFrame):
        """Print summary of indicators"""
        print("=" * 60)
        print("Systemic Risk Indicators Summary")
        print("=" * 60)
        print(f"Date Range: {indicators_df.index.min()} to {indicators_df.index.max()}")
        print(f"Total Observations: {len(indicators_df)}")
        print(f"Number of Indicators: {len(indicators_df.columns)}")
        print()
        
        print("Indicator Statistics:")
        print(indicators_df.describe().T[['mean', 'std', 'min', 'max']])
        
        print("\n" + "=" * 60)


if __name__ == "__main__":
    print("Systemic Risk Indicators Module - Example")
    
    # Generate random returns
    np.random.seed(42)
    dates = pd.date_range('2010-01-01', '2023-12-31', freq='D')
    returns = pd.DataFrame(
        np.random.randn(len(dates), 50) * 0.02,
        index=dates,
        columns=[f"Stock_{i}" for i in range(50)]
    )
    
    # Compute indicators
    sri = SystemicRiskIndicators()
    
    # Add crisis periods
    sri.add_crisis_period("Test Crisis", "2020-03-01", "2020-05-31")
    
    # Compute correlation indicators
    corr_indicators = sri.compute_correlation_based_indicators(returns)
    
    print("Correlation-based indicators computed:")
    print(corr_indicators.head())
    
    print("\n✅ Systemic risk indicators module working correctly!")

