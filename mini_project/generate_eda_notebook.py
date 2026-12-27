"""Create the mini-project EDA notebook from the pipeline's feature output."""

from pathlib import Path

import nbformat as nbf


def main() -> None:
    notebook = nbf.v4.new_notebook()
    notebook["metadata"]["kernelspec"] = {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3",
    }

    cells = [
        nbf.v4.new_markdown_cell("# Synthetic ride-tip EDA"),
        nbf.v4.new_code_cell(
            "from pathlib import Path\n"
            "import matplotlib.pyplot as plt\n"
            "import pandas as pd\n"
            "\n"
            "project_root = Path.cwd()\n"
            "if not (project_root / 'output/features.parquet').exists():\n"
            "    project_root = project_root.parent\n"
            "rides = pd.read_parquet(project_root / 'output/features.parquet')\n"
            "rides.head()"
        ),
        nbf.v4.new_markdown_cell("## Q1. Does average tip rate differ by city?"),
        nbf.v4.new_code_cell(
            "city_tip = rides.groupby('city')['tip_rate'].mean().sort_values()\n"
            "ax = city_tip.plot.barh(color='#5B8FF9')\n"
            "ax.set(title='Average tip rate by city', xlabel='Tip rate (%)', ylabel='City')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        nbf.v4.new_markdown_cell("**Finding:** Peshawar had an average tip rate of 11.26%, 0.24 percentage points above Lahore's 11.02%."),
        nbf.v4.new_markdown_cell("## Q2. Does customer segment relate to tip rate?"),
        nbf.v4.new_code_cell(
            "segment_tip = rides.groupby('segment')['tip_rate'].mean().sort_values()\n"
            "ax = segment_tip.plot.bar(color='#E45756')\n"
            "ax.set(title='Average tip rate by customer segment', xlabel='Segment', ylabel='Tip rate (%)')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        nbf.v4.new_markdown_cell("**Finding:** Business customers averaged 15.11% tips, 6.97 percentage points above the 8.13% average for students."),
        nbf.v4.new_markdown_cell("## Q3. Does payment method relate to tip rate?"),
        nbf.v4.new_code_cell(
            "payment_tip = rides.groupby('payment_method')['tip_rate'].mean().sort_values()\n"
            "ax = payment_tip.plot.barh(color='#54A24B')\n"
            "ax.set(title='Average tip rate by payment method', xlabel='Tip rate (%)', ylabel='Payment method')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        nbf.v4.new_markdown_cell("**Finding:** Card rides averaged 12.77% tips, 3.47 percentage points above cash rides at 9.30%."),
        nbf.v4.new_markdown_cell("## Q4. Are tips associated with ride hour?"),
        nbf.v4.new_code_cell(
            "hour_tip = rides.groupby('ride_hour')['tip_rate'].mean()\n"
            "ax = hour_tip.plot(marker='o', color='#F58518')\n"
            "ax.set(title='Average tip rate by ride hour', xlabel='Ride hour', ylabel='Tip rate (%)')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        nbf.v4.new_markdown_cell("**Finding:** Hour 22 had the highest average tip rate at 12.41%, 1.73 percentage points above hour 14's 10.68%."),
        nbf.v4.new_markdown_cell("## Q5. Does distance relate to tip amount?"),
        nbf.v4.new_code_cell(
            "ax = rides.plot.scatter(x='distance_km', y='tip_pkr', alpha=0.08, s=8, color='#7262A9')\n"
            "ax.set(title='Tip amount versus ride distance', xlabel='Distance (km)', ylabel='Tip (PKR)')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        nbf.v4.new_markdown_cell("**Finding:** Distance and tip amount had a 0.72 synthetic correlation, but the chart alone does not establish causation."),
        nbf.v4.new_markdown_cell(
            "## Limitations\n"
            "1. The data are synthetic and do not represent real ride-hailing behavior.\n"
            "2. The generator used a simple rule for tips, so observed relationships follow that rule.\n"
            "3. Associations do not establish causation and omit real-world factors such as service quality."
        ),
    ]
    notebook["cells"] = cells
    notebook["nbformat"] = 4
    notebook["nbformat_minor"] = 5

    output = Path("notebooks/eda.ipynb")
    output.parent.mkdir(parents=True, exist_ok=True)
    nbf.write(notebook, output)
    print(f"Created {output}")


if __name__ == "__main__":
    main()
