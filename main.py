from dotenv import load_dotenv
load_dotenv()

from src.data_processor import fetch_and_clean_data
from src.chart_generator import create_performance_chart
from src.ai_analyst import generate_executive_summary
from src.email_sender import send_report_email

def run_pipeline():
    print("1. Fetching and cleaning Excel data...")
    _, metrics = fetch_and_clean_data()
    
    print("2. Generating executive chart...")
    chart_path = create_performance_chart(metrics)
    
    print("3. Generating AI narrative...")
    summary = generate_executive_summary(metrics)
    
    print("4. Dispatching email report via Resend...")
    send_report_email(summary, chart_path)
    print("Pipeline completed successfully!")

if __name__ == "__main__":
    run_pipeline()
