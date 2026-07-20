from sentence_transformers import CrossEncoder


MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"


reranker = CrossEncoder(
    MODEL_NAME
)


def rerank_results(question, documents, top_k=3):
    """
    Re-rank retrieved documents using CrossEncoder.
    """

    pairs = []

    for doc in documents:

        pairs.append(
            [
                question,
                doc
            ]
        )


    scores = reranker.predict(
        pairs
    )


    ranked = sorted(

        zip(documents, scores),

        key=lambda x: x[1],

        reverse=True

    )


    return [
        doc
        for doc, score in ranked[:top_k]
    ]