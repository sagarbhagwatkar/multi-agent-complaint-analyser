from typing import Any, Dict

# Supervisor agent: pass-through

def create_supervisor_agent():
    def supervisor(state: Dict[str, Any]) -> Dict[str, Any]:
        return state
    return supervisor

# Extractor agent: extracts fields from complaint text

def create_extractor_agent(llm: Any):
    def extractor(state: Dict[str, Any]) -> Dict[str, Any]:
        # Lazy import to avoid heavy deps at module import time
        from tools.llm import extract_fields
        texts = state.get("texts", [])
        extractions = [extract_fields(text["content"]) for text in texts]
        state["extractions"] = extractions
        return state
    return extractor

# DataFrame agent: builds a DataFrame from extractions

def create_dataframe_agent() -> Any:
    def build_dataframe(state: Dict[str, Any]) -> Dict[str, Any]:
        import pandas as pd
        extractions = state.get("extractions", [])
        df = pd.DataFrame(extractions)
        state["dataframe"] = df
        return state
    return build_dataframe

# Sanity agent: checks data quality

def create_sanity_agent() -> Any:
    def check_data_quality(state: Dict[str, Any]) -> Dict[str, Any]:
        df = state.get("dataframe")
        issues = []
        if df is None or getattr(df, 'empty', True):
            issues.append("Empty dataframe")
        else:
            for field in ["complaint_id", "issue"]:
                if field in df.columns and df[field].isna().any():
                    issues.append(f"Missing {field} values")
            if "complaint_id" in df.columns and df["complaint_id"].duplicated().any():
                issues.append("Duplicate complaint IDs")
        state["data_issues"] = issues
        return state
    return check_data_quality


# Plotter agent removed as requested.
# Responder agent: provides answers based on data analysis

def create_responder_agent(llm: Any) -> Any:
    def responder(state: Dict[str, Any]) -> Dict[str, Any]:
        # Lazy import to avoid heavy deps at module import time
        from tools.llm import analyze_complaints
        data = state.get("extractions", [])
        question = state.get("question", "")
        answer = analyze_complaints(data, question)
        state["answer"] = answer
        return state
    return responder
