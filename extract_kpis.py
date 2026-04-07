import pyodbc
import pandas as pd


def extract_kpis():
    # Connect to SQL Server
    conn = pyodbc.connect(
        'DRIVER={SQL Server};'
        'SERVER=localhost\\SQLEXPRESS;'
        'DATABASE=EnterpriseSalesDB;'
        'Trusted_Connection=yes;'
    )
    
    # Query KPIs directly
    open_pipeline = pd.read_sql("""
        SELECT 
            SUM(DealValueEUR)/1000000.0 AS OpenPipelineM
        FROM FactDeal
        WHERE Status = 'Open'
    """, conn).iloc[0,0]

    closed_revenue = pd.read_sql("""
        SELECT 
            SUM(DealValueEUR)/1000000.0 AS ClosedRevenueM
        FROM FactDeal
        WHERE Status = 'Won'
    """, conn).iloc[0,0]

    win_rate = pd.read_sql("""
        SELECT 
            CAST(SUM(CASE WHEN Status='Won' 
                THEN 1 ELSE 0 END) AS FLOAT) /
            NULLIF(SUM(CASE WHEN Status IN ('Won','Lost') 
                THEN 1 ELSE 0 END),0) * 100 AS WinRate
        FROM FactDeal
    """, conn).iloc[0,0]

    weighted_pipeline = pd.read_sql("""
        SELECT 
            SUM(DealValueEUR * BaseWinProbability)/1000000.0 
            AS WeightedM
        FROM FactDeal
        WHERE Status = 'Open'
    """, conn).iloc[0,0]

    open_deals = pd.read_sql("""
        SELECT COUNT(*) AS OpenDeals
        FROM FactDeal
        WHERE Status = 'Open'
    """, conn).iloc[0,0]

    stuck_deals = pd.read_sql("""
        SELECT COUNT(*) AS StuckDeals
        FROM FactDeal
        WHERE Status = 'Open'
        AND DATEDIFF(DAY, 
            CAST(CAST(LastActivityDateKey AS VARCHAR) 
                AS DATE),
            CAST(CAST((
                SELECT MAX(LastActivityDateKey) 
                FROM FactDeal) AS VARCHAR) AS DATE)
            ) >= 90
    """, conn).iloc[0,0]

    at_risk = pd.read_sql("""
        SELECT 
            SUM(DealValueEUR)/1000000.0 AS AtRiskM
        FROM FactDeal
        WHERE Status = 'Open'
        AND DATEDIFF(DAY,
            CAST(CAST(LastActivityDateKey AS VARCHAR) 
                AS DATE),
            CAST(CAST((
                SELECT MAX(LastActivityDateKey) 
                FROM FactDeal) AS VARCHAR) AS DATE)
            ) >= 90
    """, conn).iloc[0,0]

    pipeline_by_region = pd.read_sql("""
        SELECT 
            c.Region,
            SUM(f.DealValueEUR)/1000000.0 AS PipelineM
        FROM FactDeal f
        JOIN DimCompany c ON f.CompanyID = c.CompanyID
        WHERE f.Status = 'Open'
        GROUP BY c.Region
        ORDER BY PipelineM DESC
    """, conn)

    pipeline_by_stage = pd.read_sql("""
        SELECT 
            StageName,
            SUM(DealValueEUR)/1000000.0 AS PipelineM
        FROM FactDeal
        WHERE Status = 'Open'
        GROUP BY StageName, StageOrder
        ORDER BY StageOrder
    """, conn)

    top_categories = pd.read_sql("""
        SELECT TOP 5
            ProductCategory,
            SUM(DealValueEUR)/1000000.0 AS PipelineM
        FROM FactDeal
        WHERE Status = 'Open'
        GROUP BY ProductCategory
        ORDER BY PipelineM DESC
    """, conn)

    total_activities = pd.read_sql("""
        SELECT COUNT(*) AS Total
        FROM FactActivities
    """, conn).iloc[0,0]

    conn.close()

    return {
    "open_pipeline_m":      round(float(open_pipeline), 1),
    "closed_revenue_m":     round(float(closed_revenue), 1),
    "weighted_pipeline_m":  round(float(weighted_pipeline), 1),
    "win_rate_pct":         round(float(win_rate), 1),
    "forecast_gap_m":       round(float(weighted_pipeline - closed_revenue), 1),
    "open_deal_count":      int(open_deals),
    "stuck_deals_count":    int(stuck_deals),
    "at_risk_value_m":      round(float(at_risk), 1),
    "total_activities":     int(total_activities),
    "data_as_of":           "2026-01-31",
    "pipeline_by_region":   dict(zip(
        pipeline_by_region['Region'],
        pipeline_by_region['PipelineM'].round(1)
    )),
    "pipeline_by_stage":    dict(zip(
        pipeline_by_stage['StageName'],
        pipeline_by_stage['PipelineM'].round(1)
    )),
    "pipeline_by_category": dict(zip(
        top_categories['ProductCategory'],
        top_categories['PipelineM'].round(1)
    )),
}
if __name__ == "__main__":
    kpis = extract_kpis()
    for k, v in kpis.items():
        print(f"{k}: {v}")
        
        
        
