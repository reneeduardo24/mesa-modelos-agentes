from mesa.discrete_space import CellAgent


class SchellingAgent(CellAgent):
    """Schelling segregation agent."""

    def __init__(
        self,
        model,
        cell,
        agent_type: int,
        homophily: float = 0.4,
        radius: int = 1,
        mobility: float = 1.0,
        move_threshold: float = 0.0,
    ) -> None:
        """Create a new Schelling agent.
        Args:
            model: The model instance the agent belongs to
            agent_type: Indicator for the agent's type (minority=1, majority=0)
            homophily: Minimum fraction of similar neighbors needed for happiness
            radius: Search radius for checking neighbor similarity
            mobility: Probability that an unhappy agent can move
            move_threshold: Minimum dissatisfaction gap required before moving
        """
        super().__init__(model)
        self.cell = cell
        self.type = agent_type
        self.homophily = homophily
        self.radius = radius
        self.mobility = mobility
        self.move_threshold = move_threshold
        self.happy = False
        self.similarity_fraction = 0.0
        self.unhappiness_gap = 0.0

    def assign_state(self) -> None:
        """Determine if agent is happy and move if necessary."""
        neighbors = list(self.cell.get_neighborhood(radius=self.radius).agents)

        # Count similar neighbors
        similar_neighbors = len([n for n in neighbors if n.type == self.type])

        # Calculate the fraction of similar neighbors
        if (valid_neighbors := len(neighbors)) > 0:
            self.similarity_fraction = similar_neighbors / valid_neighbors
        else:
            # If there are no neighbors, the similarity fraction is 0
            self.similarity_fraction = 0.0

        # Store the satisfaction gap so mobility can depend on dissatisfaction.
        self.unhappiness_gap = max(0.0, self.homophily - self.similarity_fraction)

        if self.similarity_fraction < self.homophily:
            self.happy = False
        else:
            self.happy = True
            self.model.happy += 1

    def step(self) -> None:
        # Movement now depends on dissatisfaction and mobility friction.
        if (
            not self.happy
            and self.unhappiness_gap >= self.move_threshold
            and self.random.random() < self.mobility
        ):
            target_cell = self.model.grid.select_random_empty_cell()
            if target_cell is not None:
                self.cell = target_cell
                self.model.moves_this_step += 1
                self.model.total_moves += 1
