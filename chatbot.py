import json 
import urllib.request
def ask_ai(message):
    data ={
        "model":"qwen2.5:3b",
        "messages":message,
        "stream": False
    }
    request = urllib.request.Request(
        "http://127.0.0.1:11434/api/chat",
        data=json.dumps(data).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.loads(response.read())
    return result["message"]["content"]
message = [
    {
        "role":"system",
        "content":"Behave like a placement coordinator and guide me the steps to crack the interviews,provide me a detailed roadmap to crack the interview.",
    }
]
while True:
    question=input("you:")
    if question.lower() =="exit":
        break
    message.append({"role":"user","content":question})
    answer=ask_ai(message)
    print("AI:",answer)
    message.append({"role":"assistant","content":answer})