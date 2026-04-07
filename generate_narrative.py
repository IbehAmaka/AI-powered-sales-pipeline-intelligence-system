import anthropic
from config import ANTHROPIC_API_KEY
from extract_kpis import extract_kpis

def generate_narrative(kpis):
    client = anthropic.Anthropic(
        api_key=ANTHROPIC_API_KEY
    )

    prompt = f"""
You are a senior sales analytics consultant 
preparing a weekly executive briefing for 
a global B2B SaaS company.

Here are the current pipeline KPIs:

PIPELINE OVERVIEW:
- Open Pipeline: €{kpis['open_pipeline_m']}M
- Closed Revenue (Won): €{kpis['closed_revenue_m']}M
- Weighted Pipeline: €{kpis['weighted_pipeline_m']}M
- Forecast Gap: €{kpis['forecast_gap_m']}M

DEAL PERFORMANCE:
- Win Rate: {kpis['win_rate_pct']}%
- Open Deals: {kpis['open_deal_count']}
- Stuck Deals (90+ days): {kpis['stuck_deals_count']}
- At Risk Pipeline: €{kpis['at_risk_value_m']}M

ACTIVITY METRICS:
- Total Activities: {kpis['total_activities']}

PIPELINE BY REGION:
{chr(10).join([f'- {k}: €{v}M' 
    for k,v in kpis['pipeline_by_region'].items()])}

PIPELINE BY STAGE:
{chr(10).join([f'- {k}: €{v}M' 
    for k,v in kpis['pipeline_by_stage'].items()])}

TOP PRODUCT CATEGORIES:
{chr(10).join([f'- {k}: €{v}M' 
    for k,v in kpis['pipeline_by_category'].items()])}

Write a professional executive summary with 
these exact sections:

HEADLINE
(one powerful sentence)

PIPELINE HEALTH
(2-3 sentences)

KEY RISKS
- point 1
- point 2
- point 3

OPPORTUNITIES
- point 1
- point 2
- point 3

RECOMMENDED ACTIONS
1. action 1
2. action 2
3. action 3

IMPORTANT FORMATTING RULES:
- Do NOT use markdown symbols like ##, **, or *
- Use plain text only
- Use CAPS for section headings
- Use - for bullet points
- Use numbers for recommended actions
- Keep it concise and data-driven
- Professional C-suite tone
"""

    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1000,
        messages=[
            {
                "role": "user", 
                "content": prompt
            }
        ]
    )

    return message.content[0].text

if __name__ == "__main__":
    kpis = extract_kpis()
    narrative = generate_narrative(kpis)
    print(narrative)
    
    with open(
        "ai_narrative.txt", "w", 
        encoding="utf-8"
    ) as f:
        f.write(narrative)
    
    print("\n✅ Narrative saved to ai_narrative.txt")