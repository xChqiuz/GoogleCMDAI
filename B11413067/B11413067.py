from google import genai

key = open("key.txt","r").read()
client = genai.Client(api_key = key)

G = client.models.generate_content_stream(
    model="gemini-3.1-flash-lite",
    contents = "Nvidia的執行長跟AMD的執行長誰比較厲害 20自內簡答"
    )
for i in G: print(i.text)