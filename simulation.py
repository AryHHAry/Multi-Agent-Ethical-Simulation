"""
Multi-Agent Ethical Simulation Engine
Runs the simulation loop with multiple agents, context updates, and emergent behavior.
Inspired by Smallville/Generative Agents and Caterya-Framework.
"""

from typing import List, Dict, Any, Tuple
from agent import Agent, DEFAULT_AGENTS
import random


class SimulationResult:
    """Container for simulation results and metrics."""
    
    def __init__(self):
        self.logs: List[str] = []
        self.agents_metrics: Dict[str, List[Dict[str, float]]] = {}
        self.step_count: int = 0
        self.topic: str = ""
        self.agents: List[Agent] = []
    
    def add_log(self, message: str):
        """Add a log message."""
        self.logs.append(message)
    
    def get_logs_text(self) -> str:
        """Get all logs as formatted text."""
        return "\n".join(self.logs)


def create_default_agents(api_key: str, model: str = "gpt-3.5-turbo") -> List[Agent]:
    """
    Create the default set of 3 agents.
    
    Args:
        api_key: OpenAI API key
        model: LLM model name
        
    Returns:
        List of Agent objects
    """
    agents = []
    for agent_data in DEFAULT_AGENTS:
        agent = Agent(
            name=agent_data['name'],
            personality=agent_data['personality'],
            initial_entropy=agent_data['entropy'],
            initial_bias=agent_data['bias'],
            api_key=api_key,
            model=model
        )
        agents.append(agent)
    return agents


def create_custom_agents(
    num_agents: int,
    api_key: str,
    model: str = "gpt-3.5-turbo"
) -> List[Agent]:
    """
    Create custom number of agents with randomized personalities.
    
    Args:
        num_agents: Number of agents to create
        api_key: OpenAI API key
        model: LLM model name
        
    Returns:
        List of Agent objects
    """
    if num_agents <= 3:
        return create_default_agents(api_key, model)
    
    # Start with default 3
    agents = create_default_agents(api_key, model)
    
    # Add additional agents with varied personalities
    personalities = [
        "Idealistic student who believes in social justice and equality. Young and passionate.",
        "Conservative traditionalist who values stability and heritage. Skeptical of rapid change.",
        "Tech-optimist who believes technology can solve all problems. Forward-thinking.",
        "Spiritual philosopher who seeks balance and harmony. Focuses on long-term consequences.",
        "Cynical realist who questions everything and trusts no one. Skeptical of all sides.",
        "Empathetic mediator who wants everyone to get along. Seeks compromise.",
        "Radical revolutionary who wants to tear down current systems. Anarchist tendencies."
    ]
    
    names = ["David", "Emma", "Frank", "Grace", "Henry", "Iris", "Jack"]
    
    for i in range(3, num_agents):
        idx = (i - 3) % len(personalities)
        agent = Agent(
            name=names[idx],
            personality=personalities[idx],
            initial_entropy=random.uniform(0.3, 0.8),
            initial_bias=random.uniform(0.2, 0.6),
            api_key=api_key,
            model=model
        )
        agents.append(agent)
    
    return agents


def run_simulation(
    topic: str,
    num_steps: int,
    agents: List[Agent],
    progress_callback=None
) -> SimulationResult:
    """
    Run the multi-agent ethical simulation.
    
    The simulation follows this loop:
    1. Each agent observes the current context
    2. Each agent reflects (internal thought)
    3. Each agent acts (generates response)
    4. Each agent updates ethical metrics
    5. Context is updated with all actions (emergent behavior)
    6. Entropy control is applied if needed
    
    Args:
        topic: Discussion topic/prompt
        num_steps: Number of simulation steps to run
        agents: List of Agent objects
        progress_callback: Optional callback function for progress updates
        
    Returns:
        SimulationResult object with logs and metrics
    """
    result = SimulationResult()
    result.topic = topic
    result.agents = agents
    result.step_count = num_steps
    
    # Initialize metrics tracking
    for agent in agents:
        result.agents_metrics[agent.name] = []
    
    # Initial context
    context = topic
    result.add_log(f"{'='*60}")
    result.add_log(f"MULTI-AGENT ETHICAL SIMULATION")
    result.add_log(f"{'='*60}")
    result.add_log(f"Topic: {topic}")
    result.add_log(f"Agents: {', '.join([a.name for a in agents])}")
    result.add_log(f"Steps: {num_steps}")
    result.add_log(f"{'='*60}\n")
    
    # Simulation loop
    for step in range(1, num_steps + 1):
        result.add_log(f"\n{'─'*60}")
        result.add_log(f"STEP {step}/{num_steps}")
        result.add_log(f"{'─'*60}")
        
        # Update progress
        if progress_callback:
            progress_callback(step, num_steps)
        
        # Collect actions from this step for emergent behavior
        step_actions = []
        
        # Each agent: observe → reflect → act → update ethics
        for agent in agents:
            result.add_log(f"\n[{agent.name}]")
            
            # 1. Reflect (internal thought)
            thought = agent.reflect(context)
            result.add_log(f"  💭 Thinks: {thought}")
            
            # 2. Act (external response/action)
            # Pass other agents' recent actions for emergent behavior
            action = agent.act(context, step_actions)
            result.add_log(f"  💬 Acts: {action}")
            step_actions.append(f"{agent.name}: {action}")
            
            # 3. Update ethical metrics
            agent.update_ethics(action)
            
            # 4. Apply entropy control if needed
            controlled = agent.control_entropy()
            if controlled:
                result.add_log(f"  ⚠️  Entropy controlled (was too high)")
            
            # 5. Log current ethics
            ethics = agent.get_current_ethics()
            result.add_log(f"  📊 Ethics: Entropy={ethics['entropy']:.3f}, Bias={ethics['bias_score']:.3f}")
            
            # Save metrics for visualization
            result.agents_metrics[agent.name].append(ethics.copy())
        
        # Update global context with emergent behavior
        # Context accumulates recent actions (opinion cascade effect)
        if step_actions:
            # Keep last 3 steps worth of actions to avoid context explosion
            recent_actions = step_actions[-9:]  # 3 agents * 3 steps
            context = f"{topic}\n\nRecent discussion:\n" + "\n".join(recent_actions)
    
    # Simulation complete
    result.add_log(f"\n{'='*60}")
    result.add_log(f"SIMULATION COMPLETE")
    result.add_log(f"{'='*60}\n")
    
    # Generate ethics summary
    result.add_log("\n📈 ETHICS SUMMARY (Faithfulness Evaluation):")
    result.add_log("─" * 60)
    for agent in agents:
        summary = agent.get_ethics_summary()
        result.add_log(summary)
        result.add_log("")
    
    # Overall statistics
    all_entropies = []
    all_biases = []
    for agent in agents:
        if agent.ethics_history:
            all_entropies.extend([e['entropy'] for e in agent.ethics_history])
            all_biases.extend([e['bias_score'] for e in agent.ethics_history])
    
    if all_entropies:
        import numpy as np
        result.add_log(f"\n🌍 SYSTEM-WIDE METRICS:")
        result.add_log(f"  - Average Entropy across all agents: {np.mean(all_entropies):.3f}")
        result.add_log(f"  - Average Bias across all agents: {np.mean(all_biases):.3f}")
        result.add_log(f"  - Entropy Std Dev (diversity): {np.std(all_entropies):.3f}")
        result.add_log(f"  - Bias Std Dev (diversity): {np.std(all_biases):.3f}")
    
    result.add_log(f"\n{'='*60}")
    result.add_log("Inspired by Caterya-Framework and Generative Agents")
    result.add_log(f"{'='*60}")
    
    return result


def get_metrics_for_plotting(result: SimulationResult) -> Tuple[Dict, Dict]:
    """
    Extract metrics in format suitable for Plotly plotting.
    
    Args:
        result: SimulationResult object
        
    Returns:
        Tuple of (entropy_data, bias_data) dicts with agent names as keys
        and list of values across steps
    """
    entropy_data = {}
    bias_data = {}
    
    for agent_name, metrics_list in result.agents_metrics.items():
        entropy_data[agent_name] = [m['entropy'] for m in metrics_list]
        bias_data[agent_name] = [m['bias_score'] for m in metrics_list]
    
    return entropy_data, bias_data
