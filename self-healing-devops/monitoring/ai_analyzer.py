import openai

openai.api_key="sk-proj-XXX"

def analyze_logs(logs):

    prompt=f"""
    Analyze the following logs and determine root cause:

    {logs}

    Suggest possible fix.
    """

    response=openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    print(response['choices'][0]['message']['content'])
