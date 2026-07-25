import json
l = [
{
    "question":"What is 2+2",
    "options":[10, 4, 7, 2],
    "answer":4
},
{
    "question":"What is 4+2",
    "options":[6, 4, 7, 2],
    "answer":6
}]
fake_response = '[{"question": "What is 2+2", "options": [10,4,7,2], "answer": 4}]'
c_response = json.loads(fake_response)
count = 0
for q in c_response:
    print(q["question"])
    print(q["options"])
    a = int(input("Answer:"))
    if a == q["answer"]:
        print("correct")
        count = count + 1
    else:
        print("incorrect")
print(f"{count}/{len(c_response)}")