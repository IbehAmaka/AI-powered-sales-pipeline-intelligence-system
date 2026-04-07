# AI-Powered Sales Pipeline Intelligence

## Overview
Automated weekly pipeline intelligence system 
that connects to a live SQL Server database, 
generates AI-powered executive narratives via 
the Claude API, and delivers formatted HTML 
email reports every Monday morning.

## Architecture
SQL Server → Python → Claude API → Email + Power BI

## Tech Stack
- Python 3.12
- SQL Server (pyodbc)
- Anthropic Claude API (claude-haiku)
- pandas for data processing
- smtplib for email automation
- schedule for task automation

## Files
- extract_kpis.py → Queries live SQL Server KPIs
- generate_narrative.py → Claude API narrative generation
- send_email.py → HTML email formatting and delivery
- scheduler.py → Monday 8am automation

## Features
- Live SQL Server connection (no manual CSV export)
- AI-generated executive summary with:
  - Pipeline health analysis
  - Key risk identification
  - Opportunity spotting
  - Recommended actions
- Professional HTML email with KPI cards
- Narrative saved to text file for Power BI display
- Fully automated Monday 8am delivery

## Setup
1. Clone repository
2. Install dependencies:
   pip install anthropic pyodbc pandas 
   python-dotenv schedule
3. Create .env file:
   ANTHROPIC_API_KEY=your-key-here
   EMAIL_SENDER=your-email@gmail.com
   EMAIL_PASSWORD=your-app-password
   EMAIL_RECIPIENT=recipient@gmail.com
4. Update SQL Server connection in extract_kpis.py
5. Run: python scheduler.py

## Sample Output
The system generates weekly narratives like:

HEADLINE
Strong revenue achievement of €240.8M is 
offset by concerning pipeline velocity...

PIPELINE HEALTH
The business has delivered solid closed 
revenue demonstrating execution capability...

## Portfolio Context
This project is part of a 4-project data 
analytics portfolio targeting the German 
job market, specifically roles at Deutsche 
Bank, N26, Trade Republic, and Zalando.

Built by: Amaka Ibeh
GitHub: github.com/IbehAmaka