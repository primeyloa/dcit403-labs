import os
from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")

BUDGET_Q = (
    "I have GHS 1,200. I want 4 bags of rice at GHS 185 each "
    "and 3 gallons of oil at GHS 95 each. How much will I have left?"
)

FACT_QS = [
    "What is the capital of the Bono East Region?",
    "Who was the first Vice-Chancellor of the University of Ghana?",
]

def ask(prompt: str) -> str:
    resp = completion(
        model=MODEL,
        messages=[
            {"role": "system", "content": "Answer clearly and concisely."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.7,
    )
    return resp.choices[0].message.content.strip()

if __name__ == "__main__":
    print("=== BUDGET QUESTION (3 RUNS) ===")
    for i in range(1, 4):
        print(f"\nRun {i}:\n{ask(BUDGET_Q)}")

    print("\n=== FACTUAL QUESTIONS ===")
    for q in FACT_QS:
        print(f"\nQ: {q}\nA: {ask(q)}")