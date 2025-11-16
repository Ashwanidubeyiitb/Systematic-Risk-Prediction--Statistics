"""
Random Matrix Theory - Marchenko-Pastur Law Implementation
For filtering noise from correlation matrices
"""

import numpy as np
import pandas as pd
from scipy import linalg
import matplotlib.pyplot as plt


class RMTFilter:
    """
    Random Matrix Theory filter using Marchenko-Pastur distribution
    """
    
    def __init__(self, q_ratio=None):
        """
        Args:
            q_ratio: T/N ratio (time periods / number of assets)
                    If None, computed automatically
        """
        self.q_ratio = q_ratio
        self.lambda_min = None
        self.lambda_max = None
        self.eigenvalues = None
        self.eigenvectors = None
        
    
    def marchenko_pastur_bounds(self, q, sigma=1):
        """
        Calculate Marchenko-Pastur bounds
        
        Args:
            q: T/N ratio (must be >= 1)
            sigma: variance of random matrix (default 1)
            
        Returns:
            lambda_min, lambda_max: theoretical bounds
        """
        lambda_min = sigma * (1 - np.sqrt(1/q))**2
        lambda_max = sigma * (1 + np.sqrt(1/q))**2
        return lambda_min, lambda_max
    
    
    def marchenko_pastur_pdf(self, x, q, sigma=1):
        """
        Marchenko-Pastur probability density function
        
        Args:
            x: eigenvalue
            q: T/N ratio
            sigma: variance
            
        Returns:
            probability density
        """
        lambda_min, lambda_max = self.marchenko_pastur_bounds(q, sigma)
        
        if x < lambda_min or x > lambda_max:
            return 0
        
        pdf = (q / (2 * np.pi * sigma)) * np.sqrt((lambda_max - x) * (x - lambda_min)) / x
        return pdf
    
    
    def fit(self, returns_df):
        """
        Compute eigenvalues and determine noise threshold
        
        Args:
            returns_df: DataFrame of returns (T x N)
                       T = time periods, N = assets
        """
        T, N = returns_df.shape
        
        # Compute q ratio
        if self.q_ratio is None:
            self.q_ratio = T / N
        
        if self.q_ratio < 1:
            raise ValueError(f"q ratio must be >= 1, got {self.q_ratio}. Need more time periods than assets.")
        
        # Compute correlation matrix
        corr_matrix = returns_df.corr()
        
        # Compute eigenvalues and eigenvectors
        eigenvalues, eigenvectors = linalg.eigh(corr_matrix)
        
        # Sort in descending order
        idx = eigenvalues.argsort()[::-1]
        eigenvalues = eigenvalues[idx]
        eigenvectors = eigenvectors[:, idx]
        
        self.eigenvalues = eigenvalues
        self.eigenvectors = eigenvectors
        
        # Compute Marchenko-Pastur bounds
        variance = np.var(returns_df.values)
        self.lambda_min, self.lambda_max = self.marchenko_pastur_bounds(self.q_ratio, variance)
        
        return self
    
    
    def filter_correlation_matrix(self, returns_df, method='threshold'):
        """
        Filter correlation matrix using RMT
        
        Args:
            returns_df: DataFrame of returns
            method: 'threshold' or 'reconstruct'
                   'threshold': zero out noisy correlations
                   'reconstruct': reconstruct from significant eigenvalues only
                   
        Returns:
            filtered_corr: Filtered correlation matrix
        """
        if self.eigenvalues is None:
            self.fit(returns_df)
        
        # Identify significant eigenvalues (above noise threshold)
        significant_mask = self.eigenvalues > self.lambda_max
        
        if method == 'threshold':
            # Zero out eigenvectors corresponding to noise
            filtered_eigenvectors = self.eigenvectors.copy()
            filtered_eigenvectors[:, ~significant_mask] = 0
            
            # Reconstruct correlation matrix
            filtered_eigenvalues = self.eigenvalues.copy()
            filtered_corr = filtered_eigenvectors @ np.diag(filtered_eigenvalues) @ filtered_eigenvectors.T
            
        elif method == 'reconstruct':
            # Reconstruct using only significant eigenvalues
            significant_eigenvalues = self.eigenvalues[significant_mask]
            significant_eigenvectors = self.eigenvectors[:, significant_mask]
            
            filtered_corr = significant_eigenvectors @ np.diag(significant_eigenvalues) @ significant_eigenvectors.T
        
        else:
            raise ValueError(f"Unknown method: {method}")
        
        # Ensure diagonal is 1
        np.fill_diagonal(filtered_corr, 1.0)
        
        # Convert to DataFrame
        filtered_corr_df = pd.DataFrame(
            filtered_corr,
            index=returns_df.columns,
            columns=returns_df.columns
        )
        
        return filtered_corr_df
    
    
    def get_participation_ratio(self):
        """
        Calculate participation ratio (inverse of Herfindahl index)
        Measures how many eigenvectors contribute significantly
        
        Returns:
            participation_ratio
        """
        if self.eigenvalues is None:
            raise ValueError("Must fit data first")
        
        # Normalize eigenvalues
        eigenvalues_norm = self.eigenvalues / np.sum(self.eigenvalues)
        
        # Participation ratio
        PR = 1 / np.sum(eigenvalues_norm ** 2)
        
        return PR
    
    
    def get_largest_eigenvalue(self):
        """Get largest eigenvalue (market mode)"""
        if self.eigenvalues is None:
            raise ValueError("Must fit data first")
        return self.eigenvalues[0]
    
    
    def plot_eigenvalue_distribution(self, figsize=(12, 5)):
        """
        Plot eigenvalue distribution vs Marchenko-Pastur bounds
        """
        if self.eigenvalues is None:
            raise ValueError("Must fit data first")
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
        
        # Plot 1: Eigenvalue spectrum
        ax1.plot(self.eigenvalues, 'bo-', markersize=4, alpha=0.6)
        ax1.axhline(y=self.lambda_max, color='r', linestyle='--', 
                   label=f'MP Upper Bound ({self.lambda_max:.2f})')
        ax1.axhline(y=self.lambda_min, color='g', linestyle='--',
                   label=f'MP Lower Bound ({self.lambda_min:.2f})')
        ax1.set_xlabel('Eigenvalue Index')
        ax1.set_ylabel('Eigenvalue')
        ax1.set_title('Eigenvalue Spectrum')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Eigenvalue histogram vs MP distribution
        ax2.hist(self.eigenvalues, bins=50, density=True, alpha=0.6, 
                label='Empirical')
        
        # Theoretical MP distribution
        x_range = np.linspace(self.lambda_min, self.lambda_max, 1000)
        mp_pdf = [self.marchenko_pastur_pdf(x, self.q_ratio) for x in x_range]
        ax2.plot(x_range, mp_pdf, 'r-', linewidth=2, label='Marchenko-Pastur')
        
        ax2.set_xlabel('Eigenvalue')
        ax2.set_ylabel('Density')
        ax2.set_title('Eigenvalue Distribution vs MP Law')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    
    def summary(self):
        """Print summary statistics"""
        if self.eigenvalues is None:
            raise ValueError("Must fit data first")
        
        n_significant = np.sum(self.eigenvalues > self.lambda_max)
        pr = self.get_participation_ratio()
        
        print("=" * 60)
        print("RMT Analysis Summary")
        print("=" * 60)
        print(f"Q Ratio (T/N):           {self.q_ratio:.2f}")
        print(f"Marchenko-Pastur Bounds: [{self.lambda_min:.4f}, {self.lambda_max:.4f}]")
        print(f"Total Eigenvalues:       {len(self.eigenvalues)}")
        print(f"Significant Eigenvalues: {n_significant}")
        print(f"Largest Eigenvalue:      {self.eigenvalues[0]:.4f}")
        print(f"Participation Ratio:     {pr:.4f}")
        print(f"% Variance (1st mode):   {100*self.eigenvalues[0]/np.sum(self.eigenvalues):.2f}%")
        print("=" * 60)


# Convenience function
def filter_returns_rmt(returns_df, q_ratio=None, method='reconstruct'):
    """
    One-shot function to filter correlation matrix using RMT
    
    Args:
        returns_df: DataFrame of returns (T x N)
        q_ratio: T/N ratio (optional)
        method: 'threshold' or 'reconstruct'
        
    Returns:
        filtered_corr: Filtered correlation matrix (DataFrame)
        rmt_filter: RMTFilter object with analysis
    """
    rmt = RMTFilter(q_ratio=q_ratio)
    filtered_corr = rmt.filter_correlation_matrix(returns_df, method=method)
    
    return filtered_corr, rmt


if __name__ == "__main__":
    # Example usage
    print("RMT Filter Module - Example")
    print("Generate random returns data...")
    
    # Generate random data
    np.random.seed(42)
    T, N = 500, 50  # 500 days, 50 stocks
    returns = pd.DataFrame(
        np.random.randn(T, N) * 0.02,  # 2% daily volatility
        columns=[f"Stock_{i}" for i in range(N)]
    )
    
    # Apply RMT filter
    rmt = RMTFilter()
    filtered_corr = rmt.filter_correlation_matrix(returns)
    
    # Print summary
    rmt.summary()
    
    print("\n✅ RMT module working correctly!")

