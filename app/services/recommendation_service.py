import os
import json

from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")

def generate_recommendations(project, risk, swot, feasibility):

    project_data = {
        "project_name" : project.project_name,
        "project_type" : project.project_type,
        "industry_sector" : project.industry_sector,
        "business_model" : project.business_model,
        "budget" : project.budget,
        "target_market" : project.target_market,
        "description" : project.description,
    }


    risk_data = {
        "financial_risk" : risk.financial_risk,
        "market_risk" : risk.market_risk,
        "technical_risk" : risk.technical_risk,
        "operational_risk" : risk.operational_risk,
        "competition_regulatory_risk" : risk.competition_regulatory_risk,
        "overall_risk_score" : risk.overall_risk_score,
        "risk_level" : risk.risk_level,
        "success_probability_indicator" : risk.success_probability_indicator,
    }

    swot_data = {
        "strengths" : swot.strengths,
        "weaknesses" : swot.weaknesses,
        "opportunities" : swot.opportunities,
        "threats" : swot.threats,
    }

    feasibility_data = {
        "feasibility_score" : feasibility.feasibility_score,
        "feasibility_level" : feasibility.feasibility_level,
        "explanation" : feasibility.explanation,
    }



    prompt = f"""
    You are an expert business consultant. Based on the following information, provide a detailed recommendation for the project.

    Project Information:
    {json.dumps(project_data, indent=2)}

    Risk Assessment:
    {json.dumps(risk_data, indent=2)}

    SWOT Analysis:
    {json.dumps(swot_data, indent=2)}

    Feasibility Assessment:
    {json.dumps(feasibility_data, indent=2)}

    Please provide actionable recommendations and insights.


    Return ONLY valid json in this format:
    
    {{
        "summary" : "Overall Strategic summary"

        "recommendations": [
            {{
                "title": "Recommendation",
                "category": "Financial",
                "priority": "High",
                "problem" : "Identified problem",
                "action" : "Recommended action",
                "expected_outcome" : "Expected improvement"
            }}
        ],

    }}
    
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.3,
            response_mime_type="application/json"
        )
    )



    return response.text