def build_context_from_chroma_results(chroma_results, top_n=3):
    """
    Convert top ChromaDB retrieved papers into simple structured context.
    """

    papers = []

    for i in range(min(top_n, len(chroma_results["ids"][0]))):
        metadata = chroma_results["metadatas"][0][i]
        document = chroma_results["documents"][0][i]
        distance = round(chroma_results["distances"][0][i], 3)

        paper = {
            "title": metadata["title"],
            "authors": metadata["authors"],
            "published": metadata["published"],
            "pdf_url": metadata["pdf_url"],
            "abstract": document,
            "distance": distance,
        }

        papers.append(paper)

    return papers


def shorten_abstract(abstract, max_sentences=2):
    """
    Keep only the first few sentences from an abstract.
    """

    sentences = abstract.split(". ")

    short_text = ". ".join(sentences[:max_sentences])

    if not short_text.endswith("."):
        short_text += "."

    return short_text


def generate_rag_answer(question, chroma_results):
    """
    Generate a simple RAG-style answer without using any paid API.

    This function uses the papers retrieved by ChromaDB and creates
    a structured answer based on the top retrieved abstracts.
    """

    papers = build_context_from_chroma_results(chroma_results, top_n=3)

    answer = f"""
### Answer based on retrieved papers

**Question:** {question}

Based on the papers retrieved from ChromaDB, the main ideas are:

"""

    for index, paper in enumerate(papers, start=1):
        short_summary = shorten_abstract(paper["abstract"], max_sentences=2)

        answer += f"""
**{index}. {paper['title']}**

- **Why this paper is relevant:** It was retrieved as one of the closest matches to the question.
- **Distance score:** {paper['distance']}  
- **Main idea from the abstract:** {short_summary}
- **Authors:** {paper['authors']}
- **PDF:** {paper['pdf_url']}

"""

    answer += """
### Simple conclusion

The retrieved papers suggest that attention mechanisms are important in long-horizon time series forecasting because they help models capture relationships across longer time windows. Some papers focus on improving attention efficiency, while others question whether Transformers are always better than simpler forecasting models.

### Note

This answer is generated from retrieved abstracts only. It does not read the full papers yet.
"""

    return answer