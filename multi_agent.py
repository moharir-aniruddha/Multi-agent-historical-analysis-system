# from crewai import LLM ,Agent , Task , Crew
# from dotenv import load_dotenv
#
# load_dotenv()
#
# llm = LLM(
#     model="groq/llama-3.3-70b-versatile",
#     temperature=0.1
# )
#
# research_agent = Agent(
#     role="Research Specialist",
#     goal="Research interesting facts about the topic : {topic}",
#     backstory="You are an expert at finding relevant and factual data",
#     verbose=True,
#     llm=llm
# )
#
# writer_agent = Agent(
#     role="Creative Writer",
#     goal="Write a short blog summary using the research",
#     backstory="You are skilled at writing engaging summaries based on provided content",
#     verbose=True,
#     llm=llm
# )
#
# task1 = Task(
#     description="Find 3 to 5 interesting and recent facts about {topic}",
#     expected_output="A bullet list of 3 to 5 facts.",
#     agent=research_agent,
# )
# task2 = Task(
#     description="write a 100-word blog post summary about {topic} using the facts from the research",
#     expected_output="A blog post summary",
#     agent=writer_agent,
#     context=[task1],
# )
#
# crew = Crew(
#     agents=[research_agent,writer_agent],
#     tasks=[task1,task2],
#     verbose=True
# )
#
# crew.kickoff(inputs={"topic" : "Rule of Aadilshahi"})



from crewai import Agent, Task, Crew, Process, LLM
from crewai.project import CrewBase, agent, task, crew
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

# Configure LLM
llm = LLM(
    model="groq/llama-3.1-8b-instant",
    temperature=0.3
)


@CrewBase
class HistoricalIntelligenceCrew():
    """
    Multi-Agent Historical Intelligence and Policy Analysis System
    """

    # YAML configuration paths
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # =========================
    # Agents
    # =========================

    @agent
    def historical_research_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["historical_research_specialist"],
            llm=llm,
            verbose=True,
            allow_delegation=False,
            max_iter=3,
            max_rpm=10
        )

    @agent
    def historical_policy_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["historical_policy_analyst"],
            llm=llm,
            verbose=True,
            allow_delegation=False,
            max_iter=3,
            max_rpm=10
        )

    # =========================
    # Tasks
    # =========================

    @task
    def historical_research(self) -> Task:
        return Task(
            config=self.tasks_config["historical_research"],
            agent=self.historical_research_specialist()
        )

    @task
    def historical_policy_analysis(self) -> Task:
        return Task(
            config=self.tasks_config["historical_policy_analysis"],
            agent=self.historical_policy_analyst(),
            context=[self.historical_research()]
        )

    # =========================
    # Crew
    # =========================

    @crew
    def historical_intelligence_crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=False,
            planning=False,
            max_rpm=10
        )


# =========================
# Run Crew
# =========================

if __name__ == "__main__":

    inputs = {
        "topic": "Rise and Fall of the Adilshahi Sultanate",
        "current_date": datetime.now().strftime("%Y-%m-%d")
    }

    crew = HistoricalIntelligenceCrew()

    result = crew.historical_intelligence_crew().kickoff(inputs=inputs)

    print("\n")
    print("=" * 80)
    print("FINAL HISTORICAL INTELLIGENCE REPORT")
    print("=" * 80)
    print(result)