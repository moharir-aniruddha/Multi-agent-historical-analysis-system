from crewai import LLM ,Agent , Task , Crew
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.1
)

# defining agent
email_agent = Agent(
    role="Email Assistant Agent",
    goal="Improve emails and make them sound professional and clear",
    backstory="A highly experienced communication expert and skilled in professional email writing",
    verbose=True,
    llm=llm
)

original_email = """
hey team, just wanted to tell you the demo is kind of ready , but there is still stuff left .maybe we can show what is ready and say rest is in WIP.let me know what u think.thanks
"""

#defining task
email_task = Task(
    description=f"""Take the following rouhg email and rewrite it in a professional and polished 
    version.Expand abbreviations:
    '''{original_email}'''""",
    agent = email_agent,
    expected_output="A professional written email with proper formatting and content"
)

#crew
crew = Crew(
    agents=[email_agent],
    tasks=[email_task],
    verbose=True,
)
res = crew.kickoff()
print(res)