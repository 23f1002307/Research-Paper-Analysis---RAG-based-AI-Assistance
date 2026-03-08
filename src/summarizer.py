def summarize_section(qa_chain, section):

    query = f"Provide a structured summary of the {section} section of the paper."

    response = qa_chain.invoke(query)

    return response["result"]