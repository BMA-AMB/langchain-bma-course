from typing import Any, Dict

from graph.chains.generation import generation_chain
from graph.state import GraphState

def generate(state: GraphState) -> Dict[str, Any]:
    
    print("---GENERATE---")
    question = state["question"]
    documents = state["documents"]

    print(len(documents))
    for i, d in enumerate(documents):
        print(i, len(d.page_content))

    print(type(documents[0]))
    print(repr(documents[0])[:3000])

    context = "\n\n".join(doc.page_content for doc in documents)

    print(len(context))
    print(len(str(documents)))

    generation = generation_chain.invoke({"context":context, "question":question})
    return {"documents":documents, "question":question, "generation":generation}