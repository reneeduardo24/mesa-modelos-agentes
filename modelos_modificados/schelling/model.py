from mesa import Model
from mesa.datacollection import DataCollector
from mesa.discrete_space import OrthogonalMooreGrid
from modelos_modificados.schelling.agents import SchellingAgent
from mesa.experimental.scenarios import Scenario


class SchellingScenario(Scenario):
    """Scenario for the Schelling model.

    Args:
        width: Width of the grid
        height: Height of the grid
        density: Initial chance for a cell to be populated (0-1)
        minority_pc: Chance for an agent to be in minority class (0-1)
        homophily: Minimum number of similar neighbors needed for happiness
        homophily_mean: Mean individual homophily value
        homophily_std: Standard deviation for individual homophily
        mobility: Probability that an unhappy agent can move
        move_threshold: Minimum dissatisfaction gap required before moving
        radius: Search radius for checking neighbor similarity
        rng: Seed for reproducibility
    """

    height: int = 20
    width: int = 20
    density: float = 0.8
    minority_pc: float = 0.5
    homophily: float = 0.4
    homophily_mean: float = 0.4
    homophily_std: float = 0.1
    mobility: float = 0.8
    move_threshold: float = 0.0
    radius: int = 1


class Schelling(Model):
    """Model class for the Schelling segregation model."""

    def __init__(self, scenario: SchellingScenario = SchellingScenario):
        """Create a new Schelling model.

        Args:
            scenario: SchellingScenario containing model parameters.
        """
        super().__init__(scenario=scenario)

        # Model parameters
        self.density = scenario.density
        self.minority_pc = scenario.minority_pc

        # Initialize grid
        self.grid = OrthogonalMooreGrid(
            (scenario.width, scenario.height), random=self.random, capacity=1
        )

        # Track happiness
        self.happy = 0
        self.moves_this_step = 0
        self.total_moves = 0

        # Set up data collection
        self.datacollector = DataCollector(
            model_reporters={
                "happy": "happy",
                "pct_happy": lambda m: (
                    (m.happy / len(m.agents)) * 100 if len(m.agents) > 0 else 0
                ),
                "population": lambda m: len(m.agents),
                "minority_pct": lambda m: (
                    sum(1 for agent in m.agents if agent.type == 1)
                    / len(m.agents)
                    * 100
                    if len(m.agents) > 0
                    else 0
                ),
                "moves_this_step": "moves_this_step",
                "total_moves": "total_moves",
                "mean_similarity": lambda m: (
                    sum(agent.similarity_fraction for agent in m.agents)
                    / len(m.agents)
                    if len(m.agents) > 0
                    else 0
                ),
                "mean_homophily": lambda m: (
                    sum(agent.homophily for agent in m.agents) / len(m.agents)
                    if len(m.agents) > 0
                    else 0
                ),
            },
            agent_reporters={
                "agent_type": "type",
                "homophily": "homophily",
                "similarity_fraction": "similarity_fraction",
            },
        )

        # Create agents and place them on the grid
        for cell in self.grid.all_cells:
            if self.random.random() < self.density:
                agent_type = 1 if self.random.random() < scenario.minority_pc else 0
                # Each agent receives its own tolerance drawn from a bounded distribution.
                agent_homophily = float(
                    max(
                        0.0,
                        min(
                            1.0,
                            self.rng.normal(
                                scenario.homophily_mean,
                                max(0.0, scenario.homophily_std),
                            ),
                        ),
                    )
                )
                SchellingAgent(
                    self,
                    cell,
                    agent_type,
                    homophily=agent_homophily,
                    radius=scenario.radius,
                    mobility=scenario.mobility,
                    move_threshold=scenario.move_threshold,
                )

        # Collect initial state
        self.agents.do("assign_state")
        self.datacollector.collect(self)

    def step(self):
        """Run one step of the model."""
        self.happy = 0  # Reset counter of happy agents
        self.moves_this_step = 0
        self.agents.shuffle_do("step")  # Activate all agents in random order
        self.agents.do("assign_state")
        self.datacollector.collect(self)  # Collect data
        self.running = self.happy < len(self.agents)  # Continue until everyone is happy
