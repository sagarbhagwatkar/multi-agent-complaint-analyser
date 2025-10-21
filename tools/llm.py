import os
import json
from typing import Any, Dict, List
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# Initialize LLM
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0,
    api_key=os.getenv("OPENAI_API_KEY")
)

# Extraction prompt
EXTRACT_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are a precise complaint analyzer. Extract the following fields from the text:
    - complaint_id: Any identifier for the complaint
    - customer_name: Name of the complainant
    - region: The Australian region of the customer (e.g., New South Wales, Victoria, etc.)
    - date: Date of the complaint
    - product: Product or service involved
    - issue: Main issue or problem
    - amount: Any monetary amount mentioned
    Return ONLY a JSON object with these fields. Use null for missing fields."""),
    ("user", "{text}")
])

# Analysis prompt
ANALYZE_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are a complaint data analyst. Use the provided dataframe to answer questions.
    Be concise and specific. If the answer involves numbers, include them."""),
    ("user", """Here is the complaints data in JSON format:
    {data}
    
    Question: {question}""")
])


def extract_fields(text: str) -> Dict[str, Any]:
    """Extract structured fields from complaint text using LLM."""
    try:
        chain = EXTRACT_PROMPT | llm
        result = chain.invoke({"text": text})
        # Sanitize LLM output: remove illegal trailing commas before parsing
        import re
        raw = result.content
        # Remove trailing commas before closing braces/brackets
        raw = re.sub(r",(\s*[}\]])", r"\1", raw)
        try:
            return json.loads(raw)
        except Exception as e2:
            print(f"Extraction error after sanitizing: {e2}")
            return {
                "complaint_id": None,
                "customer_name": None,
                "date": None,
                "product": None,
                "issue": None,
                "amount": None
            }
    except Exception as e:
        print(f"Extraction error: {e}")
        return {
            "complaint_id": None,
            "customer_name": None,
            "date": None,
            "product": None,
            "issue": None,
            "amount": None
        }


def analyze_complaints(data: List[Dict[str, Any]], question: str) -> str:
    """Analyze complaints data using LLM to answer questions."""
    try:
        chain = ANALYZE_PROMPT | llm
        result = chain.invoke({
            "data": json.dumps(data),
            "question": question
        })
        return result.content
    except Exception as e:
        return f"Analysis error: {e}"