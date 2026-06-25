from langgraph.graph import (
    StateGraph,
    END
)
from Services.Agents.Planner_agent import plan
from Services.Agents.Retriever_agent import retrieve
from Services.Agents.Reranker_agent import rerank
from Services.Agents.Response_agent import generate_answer
from Services.Agents.Citation_agent import create_citations
from typing import List, Dict
from typing_extensions import TypedDict


class GraphState(TypedDict):
    question: str
    username: str

    plan: str

    docs: List[Dict]

    sources: List[str]

    citations: List[str]

    answer: str


def planner_node(state):

    state["plan"] = plan(
        state["question"]
    )

    return state


def retrieve_node(state):

    result = retrieve(
        state["question"],
        state["username"]
    )

    state["docs"] = result["chunks"]

    state["sources"] = result["sources"]

    return state

def rerank_node(state):

    docs = state["docs"]

    state["docs"] = rerank(
        state["question"],
        docs
    )

    return state


def answer_node(state):

    if not state["docs"]:

        state["answer"] = (
            "I could not find that information "
            "in the uploaded documents."
        )

        return state

    context = "\n\n".join(
        [
            chunk["text"]
            for chunk in state["docs"]
        ]
    )

    answer = generate_answer(
        state["question"],
        context
    )

    state["answer"] = answer

    return state

def citation_node(state):

    state["citations"] = create_citations(
        state["docs"]
    )

    return state



graph = StateGraph(
    GraphState
)

graph.add_node(
    "planner",
    planner_node
)

graph.add_node(
    "retrieve",
    retrieve_node
)

graph.add_node(
    "rerank",
    rerank_node
)

graph.add_node(
    "answer",
    answer_node
)

graph.add_node(
    "citation",
    citation_node
)

graph.set_entry_point(
    "planner"
)

graph.add_edge(
    "planner",
    "retrieve"
)

graph.add_edge(
    "retrieve",
    "rerank"
)

graph.add_edge(
    "rerank",
    "answer"
)

graph.add_edge(
    "answer",
    "citation"
)

graph.add_edge(
    "citation",
    END
)

# agent downside compiles the graph
agent = graph.compile()

print("Graph Loaded")