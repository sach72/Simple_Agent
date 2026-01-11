from phi.agent import Agent
from phi.model.groq import Groq
from dotenv import load_dotenv
import os



load_dotenv()

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile")
)

print("API KEY:", os.getenv("GROQ_API_KEY"))

agent.print_response("Tell me what is the weather of gandhinagar gujarat")



