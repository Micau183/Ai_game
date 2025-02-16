from openai import OpenAI

def get_ai_response(api, system_prompt, user_prompt):
    try:
        completion = api.chat.completions.create(
            model="mistralai/Mistral-7B-Instruct-v0.2",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.7,
            max_tokens=512,
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {e}"

def main():
    base_url = "https://api.aimlapi.com/v1"
    api_key = "740b93faba5b495382e86876e038156e"
    
    api = OpenAI(api_key=api_key, base_url=base_url)
    
    system_prompt = (
        "You are a code helper, write code only in Python. Do not write a small sentence at the beginning. "
        "Imagine that what you return is directly executed. DO NOT WRITE ANYTHING ELSE THAN CODE"
    )
    user_prompt = "Implement a two-player game in Python."
    
    response = get_ai_response(api, system_prompt, user_prompt)
    
    print(response)

if __name__ == "__main__":
    main()
