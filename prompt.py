def get_review_prompt(language, code):

    prompt = f"""
    You are an expert software engineer and code reviewer.

    Review the following {language} code carefully.

    CODE:
    {code}

    Provide a detailed code review with these sections:

    1. Overall Summary
    2. Code Quality Score (out of 10)
    3. Bugs and Errors
    4. Security Concerns
    5. Performance Issues
    6. Best Practices
    7. Suggestions for Improvement
    8. Improved Code

    Explain everything in simple English.

    If there are no bugs, clearly mention that.
    Do not invent errors.
    Do not claim code is secure without sufficient evidence.
    Do not execute the submitted code.
    """

    return prompt