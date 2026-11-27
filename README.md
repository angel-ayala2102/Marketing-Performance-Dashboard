# Marketing Performance Dashboard | Power BI

An interactive business intelligence dashboard designed to monitor digital marketing performance, compare advertising channels, and evaluate campaign efficiency using synthetic data.

**Tools:** Power BI Desktop · DAX · Power Query · Python (synthetic data generation)

## Dashboard preview

![Marketing Performance Dashboard — Executive Overview](dashboard_preview.png)

## Business objective

The dashboard brings marketing metrics into a single executive overview to help analysts and marketing teams answer questions such as:

- Which channels generate the most impressions and conversions?
- How efficiently is advertising budget being spent?
- Which campaigns and data sources have stronger engagement?
- How does channel performance evolve over time?

## Dataset

The dataset contains **4,015 daily campaign-level records** covering January 1 through December 31, 2023, across four marketing channels, nine data sources, and eleven campaigns. All performance data are synthetic; platform names are illustrative and do not represent actual customer or platform data.

A Python script generated with AI assistance simulates campaign performance using a fixed random seed, channel-specific cost models, seasonal patterns, weekday effects, and daily variation. The CSV contains ten fields, including dates, campaign identifiers, impressions, clicks, advertising spend, video views, conversions, and revenue.

## Dashboard features

- **Executive KPIs:** eight summary cards with sparklines.
- **Interactive filters:** data source, channel, campaign, ad set, and date range.
- **Time-series analysis:** monthly impressions by marketing channel.
- **Performance breakdowns:** tables at channel, data source, and campaign level with conditional formatting and comparison indicators for impressions and CTR.
- **Data modeling:** marketing data and a calendar table, with DAX measures for KPI calculations and performance comparisons.

## Key performance indicators

The following values represent the full simulated year, as displayed in the dashboard.

| KPI | Value | Definition |
| --- | ---: | --- |
| Spend | $1.02M | Total advertising spend (USD) |
| CPM | $15.54 | Spend per 1,000 paid impressions |
| CTR | 1.89% | Clicks divided by impressions |
| CPC | $0.92 | Spend divided by paid clicks |
| Video Views | 17M | Total video views |
| Impressions | 70M | Total impressions |
| Conversions | 64K | Total conversions |
| Conversion Rate | 4.83% | Conversions divided by clicks |

## Key findings

- **Programmatic drives reach:** approximately 35.1 million impressions, or half of all impressions, but with a CTR of 0.78%. This illustrates the distinction between reach and engagement.
- **Paid Search delivers strong engagement and conversions:** a CTR of 5.91% and 31,104 conversions, approximately 49% of total conversions across all channels.
- **Paid Social shows a midyear peak:** monthly impressions rise to approximately 2.46 million in July before declining in September, reflecting seasonality embedded in the synthetic dataset.

These findings demonstrate how the dashboard can support channel comparisons and marketing decisions. They describe simulated behavior, not actual commercial outcomes or evidence of real-world campaign effectiveness.

## Repository contents

| File | Description |
| --- | --- |
| `Marketing_Performance_Dashboard.pbix` | Interactive Power BI report and data model |
| `marketing_data.csv` | Synthetic marketing dataset |
| `generate_synthetic_data.py` | AI-assisted Python data generation script |
| `dashboard_preview.png` | Screenshot of the executive overview |
| `README.md` | Project documentation |

## How to use the dashboard

1. Download or clone the repository and keep the files in the same folder.
2. Open `Marketing_Performance_Dashboard.pbix` in Power BI Desktop.
3. Explore the dashboard using the available filters. The report contains imported data, so the existing visuals can be explored without refreshing the CSV.
4. To refresh the data, go to **Home → Transform data → Data source settings**, select the CSV source, choose **Change Source**, and browse to your local copy of `marketing_data.csv`. Confirm the change, refresh the report, and save.

To regenerate the dataset, optionally run the following command from the project folder (Python 3; no third-party packages required). It overwrites the existing `marketing_data.csv` with reproducible synthetic data.

```bash
python generate_synthetic_data.py
```

## Project background and contribution

This project originated from a publicly accessible [Technical Customer Success dashboard recreation challenge](https://github.com/ej29-r3d/Marketing-Analytics-Assignments/tree/main/tcs-assignment). The portfolio version adapts the reference layout with personalized visual styling and removes the original company branding. It is an independent portfolio exercise, not an official company dashboard or client engagement.

My contribution focuses on implementing the Power BI report, configuring its data model, measures, interactive filters and visualizations, and adapting its visual presentation. AI assistance was used during development, including generating the synthetic dataset and its Python script. The original reference materials are not included in this repository.

---
**Ángel Luis Ayala Guzmán** · Data Analytics & Business Intelligence Portfolio
