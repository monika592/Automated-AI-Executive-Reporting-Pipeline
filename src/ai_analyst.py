import os
from google import genai

def generate_executive_summary(metrics):
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
    
    prompt = f"""
    You are a Senior Data Analyst writing a Monday morning executive briefing.
    Analyze the following verified weekly performance metrics and write a concise, 
    scannable HTML email body (use <h3>, <p>, and <ul>/<li> tags only, no markdown).
    
    Rules:
    1. Strictly use ONLY the numbers provided below. Do not calculate or invent new figures.
    2. Highlight the overall week-over-week revenue trend.
    3. Call out the best-performing category and flag any category that dropped significantly.
    4. End with 1 concrete, actionable recommendation for the leadership team.

    Metrics Data:
    - Current Week Total Revenue: ${metrics['curr_revenue']:,.2f}
    - Previous Week Total Revenue: ${metrics['prev_revenue']:,.2f}
    - Week-over-Week Change: {metrics['rev_change_pct']}%
    - Total Orders This Week: {metrics['curr_orders']}
    - Current Week Revenue by Category: {metrics['category_breakdown']}
    - Previous Week Revenue by Category: {metrics['prev_category_breakdown']}
    """

    response = client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=prompt,
    )
    return response.text
