import json
import os
import sys


sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)


from app.rag import ask_agent


with open(
    "evaluation/evaluation_questions.json",
    "r",
    encoding="utf-8"
) as f:

    questions = json.load(f)



results = []


for item in questions:

    print("="*70)

    print("Question:", item["question"])


    answer, sources = ask_agent(
        user_id="evaluation_user",
        question=item["question"]
    )


    print("\nAnswer:")
    print(answer)


    print("\nSources:")
    for s in sources:
        print("-", s)



    results.append({

        "id": item["id"],

        "question": item["question"],

        "answer": answer,

        "sources": sources

    })



with open(
    "evaluation/evaluation_results.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        results,
        f,
        indent=4
    )


print("\nEvaluation completed.")