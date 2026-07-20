import json
import os
import sys
import time


sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)


from app.rag import ask_agent


# -------------------------------------
# Load Evaluation Questions
# -------------------------------------

with open(
    "evaluation/evaluation_questions.json",
    "r",
    encoding="utf-8"
) as f:

    questions = json.load(f)


results = []


# -------------------------------------
# Evaluate
# -------------------------------------

for item in questions:

    print("=" * 70)
    print("Question:", item["question"])

    start = time.time()

    answer, sources = ask_agent(
        user_id="evaluation_user",
        question=item["question"]
    )

    response_time = round(
        time.time() - start,
        2
    )

    print("\nGenerated Answer:")
    print(answer)

    print("\nExpected Answer:")
    print(item["expected_answer"])

    print("\nRetrieved Sources:")

    for s in sources:
        print("-", s)

    expected_source = item["expected_source"]

    source_match = any(
        expected_source.lower() in source.lower()
        for source in sources
    )

    answer_match = (
        item["expected_answer"].lower()
        in answer.lower()
    )

    print("\nSource Match :", source_match)
    print("Answer Match :", answer_match)

    results.append({

        "id": item["id"],

        "question": item["question"],

        "expected_answer": item["expected_answer"],

        "generated_answer": answer,

        "expected_source": expected_source,

        "retrieved_sources": sources,

        "source_match": source_match,

        "answer_match": answer_match,

        "response_time_seconds": response_time

    })


# -------------------------------------
# Save Results
# -------------------------------------

with open(
    "evaluation/evaluation_results.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        results,
        f,
        indent=4,
        ensure_ascii=False
    )


print("\n" + "=" * 70)
print("Evaluation completed.")
print(f"Questions Evaluated : {len(results)}")

correct_answers = sum(
    item["answer_match"]
    for item in results
)

correct_sources = sum(
    item["source_match"]
    for item in results
)

print(
    f"Answer Accuracy : {correct_answers}/{len(results)} "
    f"({correct_answers/len(results)*100:.2f}%)"
)

print(
    f"Source Accuracy : {correct_sources}/{len(results)} "
    f"({correct_sources/len(results)*100:.2f}%)"
)

avg_time = sum(
    item["response_time_seconds"]
    for item in results
) / len(results)

print(f"Average Response Time : {avg_time:.2f} seconds")

print("\nResults saved to evaluation/evaluation_results.json")
