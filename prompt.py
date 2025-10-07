def prepare_context(reranked):
    """
    Join the content of reranked chunks into a single context string.
    """
    context_texts = [doc[0].page_content for doc in reranked]
    context = "\n\n".join(context_texts)
    return context
