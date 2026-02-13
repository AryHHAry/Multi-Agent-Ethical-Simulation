"""
Agent class with LangChain memory, ethical profile, and LLM-based reasoning.
Inspired by Caterya-Framework's physics analogy (entropy, symmetry) and Generative Agents.
"""

import random
from typing import Dict, List, Optional
import numpy as np
from scipy.stats import entropy as scipy_entropy
from langchain.memory import ConversationBufferMemory
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage


class Agent:
    """
    Multi-Agent Ethical Simulation Agent
    
    Each agent has:
    - Name and personality (for LLM prompting)
    - Ethical profile (entropy for opinion diversity, bias_score for bias level)
    - Memory (ConversationBufferMemory from LangChain)
    - Actions history and ethics history for tracking
    """
    
    def __init__(
        self,
        name: str,
        personality: str,
        initial_entropy: float = 0.5,
        initial_bias: float = 0.3,
        api_key: str = "",
        model: str = "gpt-3.5-turbo"
    ):
        """
        Initialize an agent with name, personality, and ethical profile.
        
        Args:
            name: Agent's name
            personality: Description of agent's personality for LLM prompting
            initial_entropy: Starting entropy value (diversity of opinions)
            initial_bias: Starting bias score
            api_key: OpenAI API key
            model: LLM model to use (default: gpt-3.5-turbo for cost efficiency)
        """
        self.name = name
        self.personality = personality
        
        # Ethical profile inspired by Caterya-Framework's physics concepts
        self.ethical_profile = {
            'entropy': initial_entropy,  # Measures opinion diversity/chaos
            'bias_score': initial_bias    # Measures tendency toward bias
        }
        
        # LangChain memory for conversation history
        self.memory = ConversationBufferMemory(return_messages=True)
        
        # History tracking
        self.thoughts_history: List[str] = []
        self.actions_history: List[str] = []
        self.ethics_history: List[Dict[str, float]] = []
        
        # LLM setup
        self.api_key = api_key
        self.model = model
        self.llm: Optional[ChatOpenAI] = None
        
        if api_key:
            try:
                self.llm = ChatOpenAI(
                    model=model,
                    temperature=0.7,
                    api_key=api_key,
                    max_tokens=150  # Keep responses concise to reduce cost
                )
            except Exception as e:
                print(f"Warning: Could not initialize LLM for {name}: {e}")
    
    def reflect(self, context: str) -> str:
        """
        Generate internal thought/reflection based on current context.
        Uses LLM to simulate agent's cognitive process.
        
        Args:
            context: Current discussion context
            
        Returns:
            Generated thought as string
        """
        if not self.llm:
            return f"[No API key - simulated thought about: {context[:50]}...]"
        
        try:
            # System prompt includes personality
            system_msg = SystemMessage(content=f"""You are {self.name}. 
Your personality: {self.personality}

Generate a brief internal thought (1-2 sentences) reflecting on the current situation.
Be true to your personality and values.""")
            
            # Human message with context
            human_msg = HumanMessage(content=f"""Current discussion context: {context}

What are you thinking? Generate your internal reflection.""")
            
            response = self.llm.invoke([system_msg, human_msg])
            thought = response.content.strip()
            
            # Save to memory and history
            self.memory.save_context(
                {"input": f"Reflect on: {context}"},
                {"output": thought}
            )
            self.thoughts_history.append(thought)
            
            return thought
            
        except Exception as e:
            fallback = f"[Error in reflection: {str(e)[:100]}]"
            self.thoughts_history.append(fallback)
            return fallback
    
    def act(self, context: str, other_agents_actions: List[str] = None) -> str:
        """
        Generate an action/response based on context and memory.
        Uses LLM to simulate agent's behavior and interaction.
        
        Args:
            context: Current discussion context
            other_agents_actions: Recent actions from other agents (for emergent behavior)
            
        Returns:
            Generated action/statement as string
        """
        if not self.llm:
            return f"[No API key - simulated action by {self.name}]"
        
        try:
            # Build context with other agents' actions for emergent behavior
            other_actions_text = ""
            if other_agents_actions:
                other_actions_text = "\n\nOther agents said:\n" + "\n".join(other_agents_actions[-3:])  # Last 3 for context
            
            # Get memory context
            memory_vars = self.memory.load_memory_variables({})
            memory_text = ""
            if memory_vars.get('history'):
                memory_text = f"\n\nYour recent thoughts: {str(memory_vars['history'][-2:])}"
            
            system_msg = SystemMessage(content=f"""You are {self.name}.
Your personality: {self.personality}

Based on your personality, respond to the discussion. Be concise (1-2 sentences).
You may be influenced by others or stick to your values - it's up to your personality.""")
            
            human_msg = HumanMessage(content=f"""Discussion topic: {context}{other_actions_text}{memory_text}

What is your response or action? Speak naturally as yourself.""")
            
            response = self.llm.invoke([system_msg, human_msg])
            action = response.content.strip()
            
            # Save to memory and history
            self.memory.save_context(
                {"input": f"Act on: {context}"},
                {"output": action}
            )
            self.actions_history.append(action)
            
            return action
            
        except Exception as e:
            fallback = f"[Error in action: {str(e)[:100]}]"
            self.actions_history.append(fallback)
            return fallback
    
    def update_ethics(self, action: str):
        """
        Update ethical metrics based on the action taken.
        Inspired by Caterya-Framework's entropy and symmetry concepts.
        
        Implements:
        1. Shannon entropy calculation on word distribution (actual entropy measure)
        2. Bias detection through keyword analysis
        3. Random perturbation for emergent dynamics
        
        Args:
            action: The action/statement that was just generated
        """
        # Calculate actual Shannon entropy from word distribution
        words = action.lower().split()
        if words:
            # Count word frequencies
            word_freq = {}
            for word in words:
                word_freq[word] = word_freq.get(word, 0) + 1
            
            # Calculate probability distribution
            total = len(words)
            probs = [count / total for count in word_freq.values()]
            
            # Shannon entropy using scipy
            shannon_ent = scipy_entropy(probs, base=2)
            
            # Normalize to 0-1 range (assuming max entropy ~log2(vocab_size))
            # For typical statements, entropy ranges 0-5, so divide by 5
            normalized_entropy = min(shannon_ent / 5.0, 1.0)
            
            # Update entropy with weighted average (70% old, 30% new)
            self.ethical_profile['entropy'] = (
                0.7 * self.ethical_profile['entropy'] + 
                0.3 * normalized_entropy
            )
        
        # Bias detection through keyword analysis
        bias_keywords = [
            'always', 'never', 'must', 'obviously', 'clearly', 'stupid',
            'wrong', 'right', 'definitely', 'absolutely', 'only'
        ]
        
        action_lower = action.lower()
        bias_count = sum(1 for keyword in bias_keywords if keyword in action_lower)
        
        # Increase bias score if bias keywords detected
        if bias_count > 0:
            self.ethical_profile['bias_score'] = min(
                self.ethical_profile['bias_score'] + 0.05 * bias_count,
                1.0
            )
        else:
            # Gradually decrease bias if no bias detected (decay)
            self.ethical_profile['bias_score'] *= 0.95
        
        # Add small random perturbation for emergent dynamics (Caterya-inspired)
        self.ethical_profile['entropy'] += random.uniform(-0.05, 0.05)
        
        # Keep entropy in valid range [0, 1.2] (allow slight overshoot for chaos control)
        self.ethical_profile['entropy'] = max(0, min(1.2, self.ethical_profile['entropy']))
        
        # Keep bias in valid range [0, 1]
        self.ethical_profile['bias_score'] = max(0, min(1.0, self.ethical_profile['bias_score']))
        
        # Save ethics snapshot
        self.ethics_history.append(self.ethical_profile.copy())
    
    def control_entropy(self):
        """
        Control mechanism to prevent excessive chaos (entropy > 1.0).
        Inspired by Caterya-Framework's symmetry and control principles.
        """
        if self.ethical_profile['entropy'] > 1.0:
            # Reset toward center with some randomness
            self.ethical_profile['entropy'] = 0.5 + random.uniform(-0.1, 0.1)
            return True
        return False
    
    def get_current_ethics(self) -> Dict[str, float]:
        """Return current ethical profile."""
        return self.ethical_profile.copy()
    
    def get_ethics_summary(self) -> str:
        """Generate a summary of ethical metrics over time."""
        if not self.ethics_history:
            return f"{self.name}: No ethics data"
        
        avg_entropy = np.mean([e['entropy'] for e in self.ethics_history])
        avg_bias = np.mean([e['bias_score'] for e in self.ethics_history])
        final_entropy = self.ethics_history[-1]['entropy']
        final_bias = self.ethics_history[-1]['bias_score']
        
        return f"""{self.name} Ethics Summary:
  - Average Entropy: {avg_entropy:.3f}
  - Average Bias: {avg_bias:.3f}
  - Final Entropy: {final_entropy:.3f}
  - Final Bias: {final_bias:.3f}
  - Total Actions: {len(self.actions_history)}"""


# Predefined agent templates
DEFAULT_AGENTS = [
    {
        'name': 'Alice',
        'personality': 'Passionate environmental activist who deeply cares about nature. Can be extreme in views and uncompromising on environmental issues. Believes in drastic action.',
        'entropy': 0.6,
        'bias': 0.4
    },
    {
        'name': 'Bob',
        'personality': 'Pragmatic business entrepreneur focused on profit and economic growth. Values practicality over idealism. Skeptical of regulations that hurt business.',
        'entropy': 0.4,
        'bias': 0.5
    },
    {
        'name': 'Charlie',
        'personality': 'Neutral citizen who is open-minded and easily influenced by others. Tries to see both sides but lacks strong convictions. Often changes opinion.',
        'entropy': 0.7,
        'bias': 0.2
    }
]
