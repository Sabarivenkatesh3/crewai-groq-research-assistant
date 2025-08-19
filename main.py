import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM

# Load .env file
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found! Please add it to .env file.")

llm = LLM(model="groq/llama-3.3-70b-versatile", api_key=groq_api_key)


researcher = Agent(
    role="Researcher",
    goal="Gather reliable facts on the given topic",
    backstory="You're a sharp researcher, collect concise facts.",
    llm=llm,
    verbose=True
)

writer = Agent(
    role="Writer",
    goal="Write a clear blog post summarizing findings",
    backstory="You're a clear, engaging blogger.",
    llm=llm,
    verbose=True
)

topic = input("Enter the research topic: ")

t1 = Task(
    description=f"Research {topic}",
    agent=researcher,
    expected_output="A summary of reliable facts on the topic"
)

t2 = Task(
    description=f"Write ~300-word blog post summarizing the findings on {topic}",
    agent=writer,
    dependencies=[t1],
    expected_output="A readable blog post summarizing the research"
)

crew = Crew(agents=[researcher, writer], tasks=[t1, t2], verbose=True)
result = crew.kickoff()

print("\n=== Blog Post Output ===\n")
print(result)
