from dotenv import load_dotenv
import anthropic

load_dotenv()  # reads ANTHROPIC_API_KEY from .env
client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1000,
    messages=[{"role": "user", "content": "In three bullet points, what does a solution architect need to learn to design LLM systems?"}],
)

for block in message.content:
    if block.type == "text":
        print(block.text)
print(message.usage)  # tokens in and out: the basis of every cost model