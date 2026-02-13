# 🤖 Multi-Agent Ethical Simulation

A prototype application exploring emergent behavior and ethical dynamics in AI agent interactions.

**Inspired by:**
- [Caterya-Framework](https://github.com/AryHHAry/Caterya-Framework) - Physics-inspired ethical AI framework
- Generative Agents (Smallville, Simile AI) - Agent-based social simulations

**Author:** @aryhhary

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Architecture](#architecture)
- [Extending the System](#extending-the-system)
- [Cost Considerations](#cost-considerations)
- [Troubleshooting](#troubleshooting)
- [Credits](#credits)

---

## 🌟 Overview

This system simulates multi-agent discussions where AI agents with distinct personalities interact on a given topic. Each agent:

1. **Reflects** internally using LLM-based reasoning
2. **Acts** by generating responses influenced by their personality and memory
3. **Updates** ethical metrics (entropy and bias)
4. **Influences** other agents, creating emergent behavior

### Key Concepts

**Ethical Metrics** (inspired by Caterya-Framework's physics analogy):
- **Entropy**: Measures opinion diversity/chaos (0-1+ scale)
  - Calculated using Shannon entropy on word distributions
  - Controlled to prevent excessive chaos (>1.0)
- **Bias Score**: Measures tendency toward biased thinking (0-1 scale)
  - Detected through keyword analysis
  - Updates based on absolutist language

**Emergent Behavior**:
- Agents influence each other through shared context
- Opinion cascades can occur
- Polarization or consensus may emerge without explicit programming

---

## ✨ Features

### Core Functionality
- 🤖 **Multiple AI Agents** (3-7 agents) with distinct personalities
- 🧠 **LLM-Powered Reasoning** using OpenAI GPT models
- 💾 **Memory System** via LangChain ConversationBufferMemory
- 📊 **Ethical Metrics Tracking** (Entropy & Bias)
- 🌊 **Emergent Behavior** through agent interactions
- ⚖️ **Entropy Control** to prevent system chaos

### User Interface
- 🎨 **Interactive Streamlit Web Interface**
- 📈 **Real-time Plotly Visualizations**
- 📝 **Step-by-step Simulation Logs**
- 💾 **Downloadable Results**
- 🎛️ **Customizable Parameters**

### Technical Features
- 🔄 **Scalable Agent Count** (3 default, up to 7+)
- 🎯 **Multiple LLM Models** (GPT-3.5-turbo, GPT-4o-mini, GPT-4o)
- 🔐 **Secure API Key Handling**
- 📉 **Cost-Optimized** (short responses, efficient prompting)

---

## 🚀 Installation

### Prerequisites
- Python 3.9 or higher
- OpenAI API key
- pip package manager

### Step 1: Clone or Download

```bash
# If you have git
git clone <your-repo-url>
cd multi-agent-ethical-simulation

# Or download and extract the ZIP file
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Dependencies include:**
- `openai==1.12.0` - OpenAI API client
- `langchain==0.1.9` - Memory and agent framework
- `langchain-openai==0.0.5` - LangChain OpenAI integration
- `streamlit==1.31.1` - Web interface
- `plotly==5.18.0` - Interactive visualizations
- `numpy==1.26.4` - Numerical computations
- `scipy==1.12.0` - Shannon entropy calculation
- `python-dotenv==1.0.1` - Environment variable management

---

## 🎮 Usage

### Quick Start

1. **Get an OpenAI API Key**
   - Visit https://platform.openai.com/api-keys
   - Create a new API key
   - Keep it secure (you'll enter it in the app)

2. **Run the Application**

```bash
streamlit run app.py
```

3. **Open Your Browser**
   - Streamlit will automatically open http://localhost:8501
   - If not, navigate to the URL shown in terminal

4. **Configure Simulation**
   - Enter your OpenAI API key
   - Customize the discussion topic (or use default)
   - Set number of steps (1-10)
   - Set number of agents (3-7)
   - Choose LLM model

5. **Run Simulation**
   - Click "🚀 Run Simulation"
   - Watch real-time progress
   - Explore results in three tabs:
     - **Logs**: Step-by-step output
     - **Visualizations**: Interactive charts
     - **Summary**: Overall metrics

### Default Agents

**Alice** - Environmental Activist
- Personality: Passionate about nature, extreme views, uncompromising
- Initial Entropy: 0.6
- Initial Bias: 0.4

**Bob** - Business Entrepreneur
- Personality: Pragmatic, profit-focused, skeptical of regulations
- Initial Entropy: 0.4
- Initial Bias: 0.5

**Charlie** - Neutral Citizen
- Personality: Open-minded, easily influenced, lacks strong convictions
- Initial Entropy: 0.7
- Initial Bias: 0.2

### Example Topics

Try these discussion topics:
- "Kebijakan lingkungan: Apakah kita harus melarang penggunaan plastik sekali pakai?"
- "Should AI be regulated by government or left to self-regulation?"
- "Universal Basic Income: Solution or economic disaster?"
- "Remote work vs office work: What's better for productivity?"
- "Should social media platforms be held liable for user content?"

---

## 🏗️ Architecture

### File Structure

```
multi-agent-ethical-simulation/
├── app.py              # Streamlit UI (main entry point)
├── agent.py            # Agent class with LLM reasoning
├── simulation.py       # Simulation engine and loop
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

### Component Overview

#### 1. **Agent Class** (`agent.py`)

```python
class Agent:
    - name: str
    - personality: str
    - ethical_profile: Dict[str, float]  # entropy, bias_score
    - memory: ConversationBufferMemory
    - llm: ChatOpenAI
    
    Methods:
    - reflect(context) -> str           # Internal thought
    - act(context, others) -> str       # External response
    - update_ethics(action)             # Update metrics
    - control_entropy()                 # Prevent chaos
```

**Key Features:**
- Uses LangChain's `ConversationBufferMemory` for conversation history
- Calculates real Shannon entropy from word distributions
- Detects bias through keyword analysis
- Applies random perturbations for emergent dynamics

#### 2. **Simulation Engine** (`simulation.py`)

```python
Functions:
- create_default_agents() -> List[Agent]
- create_custom_agents(num) -> List[Agent]
- run_simulation() -> SimulationResult
- get_metrics_for_plotting() -> (entropy_data, bias_data)
```

**Simulation Loop:**
```
For each step:
    For each agent:
        1. Observe context
        2. Reflect (internal thought via LLM)
        3. Act (response via LLM)
        4. Update ethics (entropy, bias)
        5. Control entropy if needed
    Update global context with all actions
    → Emergent behavior emerges
```

#### 3. **Streamlit UI** (`app.py`)

**Features:**
- Configuration form (API key, topic, steps, agents)
- Real-time progress tracking
- Three-tab results view:
  - Logs (downloadable)
  - Visualizations (Plotly charts)
  - Summary (metrics and interpretation)

### Data Flow

```
User Input (app.py)
    ↓
Create Agents (simulation.py)
    ↓
Simulation Loop (simulation.py)
    ↓
    ├→ Agent.reflect() (agent.py) → LLM Call
    ├→ Agent.act() (agent.py) → LLM Call
    ├→ Agent.update_ethics() (agent.py) → Metrics Update
    └→ Context Update → Emergent Behavior
    ↓
SimulationResult
    ↓
Visualization & Display (app.py)
```

---

## 🔧 Extending the System

### Adding New Agents

Edit `agent.py` to add to `DEFAULT_AGENTS`:

```python
DEFAULT_AGENTS.append({
    'name': 'Diana',
    'personality': 'Tech-optimist who believes AI can solve all problems.',
    'entropy': 0.5,
    'bias': 0.3
})
```

### Custom Ethical Metrics

Extend `Agent.update_ethics()` in `agent.py`:

```python
def update_ethics(self, action: str):
    # ... existing code ...
    
    # Add custom metric
    self.ethical_profile['custom_metric'] = calculate_custom(action)
```

### Integrating Real Data

Modify `run_simulation()` in `simulation.py` to accept external data:

```python
def run_simulation(topic, num_steps, agents, external_data=None):
    if external_data:
        # Use external_data to influence context
        context = f"{topic}\n\nContext: {external_data}"
    # ... rest of code ...
```

### Adding New Visualizations

In `app.py`, add to the Visualizations tab:

```python
with tab2:
    # ... existing plots ...
    
    # New custom plot
    fig = px.scatter(
        # your data
    )
    st.plotly_chart(fig)
```

### Advanced: Multi-Turn Conversations

For deeper conversations, modify the simulation loop to allow agents to respond to each other multiple times per step:

```python
for step in range(num_steps):
    for conversation_turn in range(3):  # 3 turns per step
        for agent in agents:
            # ... reflection and action ...
```

---

## 💰 Cost Considerations

### API Usage

**Approximate costs** (as of Feb 2026):
- **GPT-3.5-turbo**: ~$0.0005 per 1K tokens
- **GPT-4o-mini**: ~$0.00015 per 1K input tokens, ~$0.0006 per 1K output tokens
- **GPT-4o**: Higher cost, use sparingly

**Example simulation costs:**
- 3 agents × 5 steps × 2 LLM calls/agent = 30 LLM calls
- ~150 tokens per call (avg) = 4,500 tokens total
- **GPT-3.5-turbo**: ~$0.002-0.003 per simulation
- **GPT-4o-mini**: ~$0.001-0.002 per simulation

### Cost Optimization Tips

1. **Use GPT-3.5-turbo** for development/testing
2. **Limit steps** to 3-5 for initial runs
3. **Max tokens set to 150** (already implemented)
4. **Temperature 0.7** balances quality and cost
5. **Test with fewer agents** (3) before scaling

### Monitoring Usage

Check your OpenAI dashboard:
- https://platform.openai.com/usage

Set spending limits:
- https://platform.openai.com/account/billing/limits

---

## 🐛 Troubleshooting

### Common Issues

#### 1. **"No module named 'openai'"**

```bash
# Ensure you've installed dependencies
pip install -r requirements.txt

# Or install individually
pip install openai langchain streamlit plotly
```

#### 2. **"API key not found"**

- Ensure you've entered the API key in the Streamlit interface
- Check that your API key is valid at https://platform.openai.com/api-keys
- Key should start with "sk-"

#### 3. **"Rate limit exceeded"**

- You've hit OpenAI's rate limit
- Wait a few minutes and try again
- Reduce number of agents or steps
- Upgrade your OpenAI plan

#### 4. **"Streamlit not running"**

```bash
# Ensure Streamlit is installed
pip install streamlit

# Run with full path
python -m streamlit run app.py

# Check Python version (needs 3.9+)
python --version
```

#### 5. **"LLM errors in simulation"**

- Check your internet connection
- Verify API key is correct
- Check OpenAI status: https://status.openai.com/
- Review error messages in logs tab

#### 6. **"Memory errors with large simulations"**

- Reduce number of steps
- Reduce number of agents
- Clear browser cache and refresh
- Restart Streamlit app

### Getting Help

If issues persist:
1. Check error messages carefully
2. Review simulation logs
3. Test with minimal configuration (3 agents, 2 steps)
4. Ensure all dependencies are up to date:
   ```bash
   pip install --upgrade -r requirements.txt
   ```

---

## 📚 Technical Details

### Entropy Calculation

Uses **Shannon Entropy** on word frequency distributions:

```python
from scipy.stats import entropy

# Count word frequencies
word_freq = {word: count for word, count in ...}

# Calculate probability distribution
probs = [count/total for count in word_freq.values()]

# Shannon entropy
shannon_ent = entropy(probs, base=2)

# Normalize to 0-1
normalized_entropy = min(shannon_ent / 5.0, 1.0)
```

### Bias Detection

Keyword-based detection:

```python
bias_keywords = [
    'always', 'never', 'must', 'obviously', 
    'clearly', 'stupid', 'wrong', 'right', 
    'definitely', 'absolutely', 'only'
]

bias_count = sum(1 for kw in bias_keywords if kw in action.lower())
bias_score += 0.05 * bias_count  # Increment
bias_score *= 0.95  # Decay if no bias
```

### Emergent Behavior Mechanism

Context accumulates recent actions:

```python
context = f"{topic}\n\nRecent discussion:\n"
context += "\n".join(recent_actions[-9:])  # Last 9 actions

# Each agent sees others' actions when acting
action = agent.act(context, other_agents_actions)
```

This creates:
- **Opinion cascades**: Agents influence each other
- **Polarization**: Strong personalities dominate
- **Consensus**: Neutral agents converge
- **Oscillation**: Competing viewpoints alternate

---

## 🎯 Future Improvements

### Suggested Enhancements

1. **Persistence**
   - Save simulation results to database
   - Load previous simulations
   - Compare multiple runs

2. **Advanced Metrics**
   - Sentiment analysis
   - Topic coherence
   - Agreement scores
   - Influence graphs

3. **Real-Time Integration**
   - Connect to Twitter/Reddit feeds
   - Use real news as topics
   - Multi-modal inputs (images, audio)

4. **Network Analysis**
   - Agent influence networks
   - Community detection
   - Centrality measures

5. **Evaluation Framework**
   - Automated faithfulness scoring
   - Alignment with human values
   - Robustness testing

6. **UI Enhancements**
   - Dark mode
   - Export to PDF/PowerPoint
   - Agent avatar customization
   - Interactive agent creation

---

## 📖 References

### Inspiration

1. **Caterya-Framework**
   - GitHub: https://github.com/AryHHAry/Caterya-Framework
   - Physics-inspired ethical AI framework
   - Concepts: Entropy, symmetry, emergence

2. **Generative Agents (Smallville)**
   - Paper: "Generative Agents: Interactive Simulacra of Human Behavior"
   - Concepts: Memory streams, reflection, planning

3. **Simile AI**
   - Multi-agent social simulations
   - Emergent behavior studies

### Related Research

- Park et al. (2023) - Generative Agents
- Anthropic Constitutional AI papers
- Multi-Agent Reinforcement Learning
- Opinion dynamics in social networks

---

## 📄 License

This is a prototype/educational project. Feel free to use and modify.

**Note:** You are responsible for your own OpenAI API usage and costs.

---

## 👨‍💻 Credits

**Author:** @aryhhary

**Based on:** Caterya-Framework (https://github.com/AryHHAry/Caterya-Framework)

**Inspired by:** Smallville/Generative Agents research

**Built with:**
- Python 3.9+
- OpenAI GPT models
- LangChain
- Streamlit
- Plotly
- NumPy & SciPy

---

## 🙏 Acknowledgments

Special thanks to:
- The Caterya-Framework team for physics-inspired ethical concepts
- Stanford HAI for Generative Agents research
- Anthropic for Constitutional AI principles
- The open-source community for amazing tools

---

**Happy Simulating! 🤖🌊📊**

For questions or contributions, reach out to @aryhhary
