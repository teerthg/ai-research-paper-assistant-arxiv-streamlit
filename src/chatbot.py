def get_retrieved_papers(chroma_results, top_n = 5):
    """
    Convert ChromaDB results into a clean list of retrieved papers.
    """
    papers = []

    for i in range(min(top_n, len(chroma_results["ids"][0]))):
        metadata = chroma_results["metadatas"][0][i]
        document = chroma_results["documents"][0][i]
        distance = round(chroma_results["distances"][0][i], 3)

        papers.append(
            {
                "title": metadata["title"],
                "authors": metadata["authors"],
                "published": metadata["published"],
                "pdf_url": metadata["pdf_url"],
                "abstract": document,
                "distance": distance,
            }
        )

    return papers

def simple_sentence_match(question, text):
    """
    Select sentences from an abstract that overlap with words in the user's question.
    """

    question_words = set(question.lower().split())
    sentences = text.split(".")

    matched_sentences = []

    for sentence in sentences:
        sentence_words = set(sentence.lower().split())
        overlap = question_words.intersection(sentence_words)

        if len(overlap)>=2:
            matched_sentences.append(sentence)

    if matched_sentences:
        return ".".join(matched_sentences[:2]) + "."

    return ".".join(sentences[:2]) + "."

def generate_chatbot_response(user_question, chroma_results):
    """
    Generate a simple chatbot response using retrieved paper abstracts.
    This is basically API free and does not use paid LLMs.
    """

    papers = get_retrieved_papers(chroma_results, top_n = 5)

    response = f"""
### Chatbot Response based on retrieved papers
**Question:** {user_question}

Based on the retrieved papers, here are some relevant insights:

"""

    for index, paper in enumerate(papers[:3], start = 1):
        matched_text = simple_sentence_match(user_question, paper["abstract"])

        response += f"""
**{index}. {paper["title"]}**

- **Relevant idea:** {matched_text}
- **Distance score:** {paper["distance"]}
- **Authors:** {paper['authors']}
- **PDF:** {paper['pdf_url']}
"""

    response += """

### Short takeaway

This answer is based only on the retrieved abstracts. It is useful for quick understanding, but it does not replace reading the full papers.
"""

    return response