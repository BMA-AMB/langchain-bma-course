from dotenv import load_dotenv

load_dotenv()

import os
import sys

print(os.getcwd())
print(sys.path)

from graph.chains.retrieval_grader import GradeDocuments, retrieval_grader
from graph.ingestion import retriever


def test_retrieval_grader_answer_yes() -> None:
    question = "agent memory"
    docs = retriever.invoke(question)
    doc_txt = docs[1].page_content

    res: GradeDocuments =  retrieval_grader.invoke(
        {"question":question, "document": doc_txt}
        )
    
    assert res.binary_score == 'no'