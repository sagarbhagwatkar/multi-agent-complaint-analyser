from typing import TypedDict, Optional

# Define the state schema for the pipeline
from typing import Any
class PipelineState(TypedDict, total=False):
    texts: list[dict[str, str]]
    question: str
    extractions: list[dict[str, Any]]
    dataframe: object
    data_issues: list[str]
    answer: str

from typing import Dict, Any, List
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
import pandas as pd

from agents.agents import (
    create_supervisor_agent,
    create_extractor_agent,
    create_dataframe_agent,
    create_sanity_agent,
    create_responder_agent,
)
from tools.io import list_text_files, read_text_file


def create_pipeline(openai_api_key: str):
    """Create the complaint analysis pipeline."""
    llm = ChatOpenAI(
        model="gpt-4",
        temperature=0,
        api_key=openai_api_key
    )

    graph = StateGraph(state_schema=PipelineState)
    supervisor = create_supervisor_agent()
    extractor = create_extractor_agent(llm)
    dataframe = create_dataframe_agent()
    sanity = create_sanity_agent()
    graph.add_node("supervisor", supervisor)
    graph.add_node("extractor", extractor)
    graph.add_node("dataframe", dataframe)
    graph.add_node("sanity", sanity)
    graph.add_node("responder", create_responder_agent(llm))

    graph.add_edge("supervisor", "extractor")
    graph.add_edge("extractor", "dataframe")
    graph.add_edge("dataframe", "sanity")
    graph.add_edge("sanity", "responder")
    graph.add_edge("responder", END)

    graph.set_entry_point("supervisor")
    return graph.compile()


def process_complaints(data_dir: str, question: str, openai_api_key: str, state_callback=None) -> Dict[str, Any]:
    compiled_graph = create_pipeline(openai_api_key)
    files = list_text_files(data_dir)
    texts = []
    for f in files:
        content = read_text_file(f)
        if content:
            texts.append({"file": f, "content": content})

    initial_state = {
        "texts": texts,
        "question": question,
        "extractions": [],
        "dataframe": None,
        "data_issues": [],
        "answer": ""
    }

    if state_callback is not None:
        # Use stream mode to yield states
        result = None
        for state in compiled_graph.stream(initial_state):
            state_callback(state)
            result = state
        final_state = result
    else:
        final_state = compiled_graph.invoke(initial_state)

    return {
        "files_processed": len(files),
        "extractions": final_state.get("extractions", []),
        "data_issues": final_state.get("data_issues", []),
        "answer": final_state.get("answer", "No answer generated")
    }