# main.py

from config import NUM_STEPS
from core.environment import TrafficEnvironment
from core.models import IntersectionState
from agents.intersection_agent import IntersectionAgent
from metrics.metrics_collector import MetricsCollector


def build_intersections():
    return {
        "I00": IntersectionState(intersection_id="I00"),
        "I01": IntersectionState(intersection_id="I01"),
        "I10": IntersectionState(intersection_id="I10"),
        "I11": IntersectionState(intersection_id="I11"),
    }


def build_agents():
    return {
        "I00": IntersectionAgent("I00"),
        "I01": IntersectionAgent("I01"),
        "I10": IntersectionAgent("I10"),
        "I11": IntersectionAgent("I11"),
    }


def main():
    intersections = build_intersections()
    agents = build_agents()
    metrics = MetricsCollector()

    environment = TrafficEnvironment(
        intersections=intersections,
        agents=agents,
        metrics_collector=metrics
    )

    print("Starting simulation...")
    environment.run(NUM_STEPS)
    metrics.print_summary()


if __name__ == "__main__":
    main()