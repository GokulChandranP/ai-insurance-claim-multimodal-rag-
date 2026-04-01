def generate_report(qa_chain, context):

    prompt = f"""
    Generate a structured insurance claim report:

    - Incident Summary
    - Damage Assessment
    - Estimated Cost
    - Risk Level
    - Recommendation

    Context:
    {context}
    """

    result = qa_chain.run(prompt)
    return result