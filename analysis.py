import marimo

__generated_with = "0.9.14"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    
    # Email: 24ds2000040@ds.study.iitm.ac.in
    # This cell imports necessary libraries for data analysis
    # Dependencies: None (base cell)
    return mo, np, pd, plt


@app.cell
def __(mo):
    # Interactive slider widget to control sample size
    # This slider will affect data generation in downstream cells
    # Dependencies: mo (marimo)
    
    sample_size_slider = mo.ui.slider(
        start=10,
        stop=200,
        step=10,
        value=50,
        label="Sample Size: ",
        show_value=True
    )
    sample_size_slider
    return sample_size_slider,


@app.cell
def __(sample_size_slider, np, pd):
    # Generate synthetic dataset based on slider value
    # Data flow: sample_size_slider.value -> sample_size -> df
    # Dependencies: sample_size_slider, np, pd
    
    sample_size = sample_size_slider.value
    
    # Generate random data with a linear relationship
    np.random.seed(42)
    x_values = np.linspace(0, 10, sample_size)
    y_values = 2.5 * x_values + np.random.normal(0, 2, sample_size)
    
    # Create DataFrame
    df = pd.DataFrame({
        'X': x_values,
        'Y': y_values
    })
    
    # Calculate correlation
    correlation = df['X'].corr(df['Y'])
    
    return sample_size, x_values, y_values, df, correlation


@app.cell
def __(mo, sample_size, correlation):
    # Dynamic markdown output based on widget state
    # Data flow: sample_size, correlation -> markdown display
    # Dependencies: mo, sample_size, correlation
    
    mo.md(f"""
    ## Data Analysis Results
    
    **Current Configuration:**
    - Sample Size: **{sample_size}** observations
    - Correlation Coefficient: **{correlation:.4f}**
    
    **Interpretation:**
    {"Strong positive correlation detected! The variables are highly related." if correlation > 0.7 
     else "Moderate correlation observed." if correlation > 0.4 
     else "Weak correlation between variables."}
    
    *Adjust the slider above to see how sample size affects the analysis.*
    """)
    return


@app.cell
def __(df, plt, sample_size, correlation):
    # Visualization of the relationship between variables
    # Data flow: df, sample_size, correlation -> plot
    # Dependencies: df, plt, sample_size, correlation
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df['X'], df['Y'], alpha=0.6, s=50, edgecolors='black', linewidth=0.5)
    
    # Add trend line
    z = np.polyfit(df['X'], df['Y'], 1)
    p = np.poly1d(z)
    ax.plot(df['X'], p(df['X']), "r--", linewidth=2, label=f'Trend Line (y = {z[0]:.2f}x + {z[1]:.2f})')
    
    ax.set_xlabel('X Variable', fontsize=12)
    ax.set_ylabel('Y Variable', fontsize=12)
    ax.set_title(f'Scatter Plot: X vs Y (n={sample_size}, r={correlation:.3f})', fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    fig
    return ax, fig, p, z


@app.cell
def __(mo, df):
    # Display summary statistics table
    # Data flow: df -> statistics display
    # Dependencies: mo, df
    
    mo.md(f"""
    ### Summary Statistics
    
    {mo.as_html(df.describe())}
    
    ---
    *This interactive notebook demonstrates variable dependencies in Marimo.*
    *Each cell's output automatically updates when upstream dependencies change.*
    """)
    return


if __name__ == "__main__":
    app.run()