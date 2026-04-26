"""Smoke tests for the modified Mesa models."""

from modelos_modificados.schelling.model import Schelling, SchellingScenario
from modelos_modificados.wolf_sheep.model import WolfSheep, WolfSheepScenario


def run_wolf_sheep() -> None:
    model = WolfSheep(scenario=WolfSheepScenario(rng=42))
    model.step()
    agent_count = len(model.agents)
    columns = model.datacollector.get_model_vars_dataframe().columns

    if agent_count != 533:
        raise AssertionError(f"Expected 533 wolf-sheep agents, got {agent_count}")
    if "SuccessfulHunts" not in columns:
        raise AssertionError("Missing SuccessfulHunts metric")

    print(f"wolf_sheep_ok {agent_count}")


def run_schelling() -> None:
    model = Schelling(scenario=SchellingScenario(rng=42))
    model.step()
    agent_count = len(model.agents)
    columns = model.datacollector.get_model_vars_dataframe().columns

    if agent_count != 310:
        raise AssertionError(f"Expected 310 Schelling agents, got {agent_count}")
    for metric in ("moves_this_step", "mean_similarity", "mean_homophily"):
        if metric not in columns:
            raise AssertionError(f"Missing {metric} metric")

    print(f"schelling_ok {agent_count}")


def main() -> None:
    run_wolf_sheep()
    run_schelling()


if __name__ == "__main__":
    main()
