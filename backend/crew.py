from crewai import Agent, Task, Crew, Process, LLM
from crewai.project import CrewBase, agent, task, crew
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

# Configure LLM
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.3
)


@CrewBase
class HistoricalIntelligenceCrew:
    """
    Multi-Agent Historical Intelligence Crew
    """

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
            verbose=True,
            planning=False,
            max_rpm=10
        )


# =========================
# Reusable Function
# =========================

def run_historical_analysis(topic: str):

    inputs = {
        "topic": topic,
        "current_date": datetime.now().strftime("%Y-%m-%d")
    }

    crew = HistoricalIntelligenceCrew()

    result = crew.historical_intelligence_crew().kickoff(inputs=inputs)

    return str(result)