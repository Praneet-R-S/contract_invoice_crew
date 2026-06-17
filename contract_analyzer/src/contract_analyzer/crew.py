import os
import yaml

from crewai import Crew, Process, Agent, Task


class ContractAnalyzer:
    """
    Simple wrapper that builds a Crew from agents.yaml and tasks.yaml manually,
    without using CrewBase metaclasses.
    """

    def __init__(self):
        # This file is at .../contract_analyzer/src/contract_analyzer/crew.py
        # So the config folder is at .../contract_analyzer/src/contract_analyzer/config
        here = os.path.realpath(__file__)
        package_root = os.path.dirname(here)  # .../contract_analyzer/src/contract_analyzer

        agents_path = os.path.join(package_root, "config", "agents.yaml")
        tasks_path = os.path.join(package_root, "config", "tasks.yaml")

        with open(agents_path, "r", encoding="utf-8") as f:
            self.agents_config = yaml.safe_load(f)

        with open(tasks_path, "r", encoding="utf-8") as f:
            self.tasks_config = yaml.safe_load(f)

    def crew(self) -> Crew:
        # Build Agent objects from YAML
        agents = {}
        for name, cfg in self.agents_config.items():
            agents[name] = Agent(
                role=cfg.get("role", ""),
                goal=cfg.get("goal", ""),
                backstory=cfg.get("backstory", ""),
                llm=cfg.get("llm", None),
                temperature=cfg.get("temperature", 0.2),
                verbose=True,
            )

        # Build Task objects from YAML
        tasks = []
        for task_name, cfg in self.tasks_config.items():
            agent_name = cfg["agent"]
            task = Task(
                description=cfg.get("description", ""),
                agent=agents[agent_name],
                expected_output=cfg.get("expected_output", ""),
            )
            tasks.append(task)

        return Crew(
            agents=list(agents.values()),
            tasks=tasks,
            process=Process.sequential,
            verbose=True,
        )