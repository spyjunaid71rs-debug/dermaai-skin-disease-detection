def map_query(
    predicted_disease,
    question
):

    query_lower = (
        question.lower()
    )

    if any(word in query_lower for word in [
        "cure",
        "treat",
        "treatment",
        "medicine"
    ]):
        return (
            f"What is treatment of "
            f"{predicted_disease}?"
        )

    elif any(word in query_lower for word in [
        "symptom",
        "sign"
    ]):
        return (
            f"What are symptoms of "
            f"{predicted_disease}?"
        )

    elif any(word in query_lower for word in [
        "cause",
        "why"
    ]):
        return (
            f"What causes "
            f"{predicted_disease}?"
        )

    elif query_lower in [
        "what is this",
        "what is that"
    ]:
        return (
            f"What is "
            f"{predicted_disease}?"
        )

    return question
