"""
Multi-Agent Ethical Simulation - Streamlit Web Interface

A prototype application inspired by:
- Caterya-Framework (https://github.com/AryHHAry/Caterya-Framework)
- Generative Agents (Smallville, Simile AI)

Features:
- Multi-agent simulation with LLM-based reasoning
- Ethical metrics tracking (entropy, bias)
- Real-time visualization with Plotly
- Emergent behavior through agent interactions

Author: @aryhhary
Based on Caterya-Framework and inspired by Smallville/Generative Agents
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from agent import Agent, DEFAULT_AGENTS
from simulation import (
    create_default_agents,
    create_custom_agents,
    run_simulation,
    get_metrics_for_plotting,
    SimulationResult
)

# Page configuration
st.set_page_config(
    page_title="Multi-Agent Ethical Simulation",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .agent-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .stTextArea textarea {
        font-family: 'Courier New', monospace;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar with information
with st.sidebar:
    st.image("https://via.placeholder.com/300x100/1f77b4/ffffff?text=Multi-Agent+Simulation", 
             use_column_width=True)
    
    st.markdown("### 📖 About This System")
    st.markdown("""
    This is a **Multi-Agent Ethical Simulation** prototype that explores emergent behavior 
    and ethical dynamics in AI agent interactions.
    
    **Key Features:**
    - 🤖 Multiple AI agents with distinct personalities
    - 🧠 LLM-powered reasoning and reflection
    - 📊 Ethical metrics (Entropy & Bias)
    - 🌊 Emergent behavior through interactions
    - 📈 Real-time visualization
    
    **Inspired By:**
    - [Caterya-Framework](https://github.com/AryHHAry/Caterya-Framework)
    - Generative Agents (Smallville, Simile AI)
    
    **Ethical Metrics:**
    - **Entropy**: Measures opinion diversity and chaos (0-1 scale)
    - **Bias**: Measures tendency toward biased thinking (0-1 scale)
    
    **How It Works:**
    1. Agents observe the discussion topic
    2. Each agent reflects internally (LLM thought)
    3. Each agent acts/responds (LLM generation)
    4. Ethical metrics update based on actions
    5. Context updates → Emergent behavior
    """)
    
    st.markdown("---")
    st.markdown("### 👨‍💻 Credits")
    st.markdown("""
    **Author:** @aryhhary
    
    Based on Caterya-Framework  
    Inspired by Smallville/Generative Agents
    
    Built with: Python, LangChain, OpenAI, Streamlit, Plotly
    """)
    
    st.markdown("---")
    st.markdown("### ⚙️ Technical Stack")
    st.markdown("""
    - **LLM**: OpenAI GPT-3.5-turbo
    - **Memory**: LangChain ConversationBuffer
    - **Ethics**: Shannon Entropy, Bias Detection
    - **UI**: Streamlit
    - **Viz**: Plotly
    """)

# Main content
st.markdown('<div class="main-header">🤖 Multi-Agent Ethical Simulation</div>', 
            unsafe_allow_html=True)
st.markdown('<div class="sub-header">Exploring Emergent Behavior & Ethical Dynamics in AI Agents</div>', 
            unsafe_allow_html=True)

# Initialize session state
if 'simulation_run' not in st.session_state:
    st.session_state.simulation_run = False
if 'result' not in st.session_state:
    st.session_state.result = None

# Main configuration section
st.markdown("## 🎛️ Simulation Configuration")

col1, col2 = st.columns([2, 1])

with col1:
    # API Key input
    api_key = st.text_input(
        "🔑 OpenAI API Key",
        type="password",
        help="Enter your OpenAI API key. It will not be stored.",
        placeholder="sk-..."
    )
    
    # Topic input
    topic = st.text_area(
        "📝 Discussion Topic",
        value="Diskusi kebijakan lingkungan: Apakah kita harus melarang penggunaan plastik sekali pakai?",
        height=100,
        help="Enter the topic for agents to discuss. This will drive the simulation."
    )

with col2:
    # Number of steps
    num_steps = st.slider(
        "🔄 Number of Steps",
        min_value=1,
        max_value=10,
        value=5,
        help="Number of simulation steps. More steps = longer runtime and higher cost."
    )
    
    # Number of agents
    num_agents = st.slider(
        "👥 Number of Agents",
        min_value=3,
        max_value=7,
        value=3,
        help="Number of agents in the simulation. Default is 3 (Alice, Bob, Charlie)."
    )
    
    # Model selection
    model = st.selectbox(
        "🧠 LLM Model",
        options=["gpt-3.5-turbo", "gpt-4o-mini", "gpt-4o"],
        index=0,
        help="Choose the LLM model. gpt-3.5-turbo is cheapest."
    )

# Show default agents info
with st.expander("👥 View Agent Profiles", expanded=False):
    agent_cols = st.columns(3)
    
    for idx, agent_data in enumerate(DEFAULT_AGENTS[:3]):
        with agent_cols[idx]:
            st.markdown(f"""
            <div class="agent-card">
                <h4>🤖 {agent_data['name']}</h4>
                <p><strong>Personality:</strong> {agent_data['personality']}</p>
                <p><strong>Initial Entropy:</strong> {agent_data['entropy']}</p>
                <p><strong>Initial Bias:</strong> {agent_data['bias']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    if num_agents > 3:
        st.info(f"ℹ️ {num_agents - 3} additional agent(s) will be created with randomized personalities.")

# Run simulation button
st.markdown("---")
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])

with col_btn2:
    run_button = st.button(
        "🚀 Run Simulation",
        type="primary",
        use_container_width=True,
        disabled=not api_key or not topic
    )

if not api_key:
    st.warning("⚠️ Please enter your OpenAI API key to run the simulation.")
elif not topic:
    st.warning("⚠️ Please enter a discussion topic.")

# Run simulation
if run_button and api_key and topic:
    st.markdown("---")
    st.markdown("## 🔄 Simulation Running...")
    
    # Create progress containers
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # Create agents
        status_text.text("Creating agents...")
        if num_agents <= 3:
            agents = create_default_agents(api_key, model)
        else:
            agents = create_custom_agents(num_agents, api_key, model)
        
        # Progress callback
        def update_progress(current_step, total_steps):
            progress = current_step / total_steps
            progress_bar.progress(progress)
            status_text.text(f"Running step {current_step}/{total_steps}...")
        
        # Run simulation
        status_text.text("Starting simulation...")
        result = run_simulation(
            topic=topic,
            num_steps=num_steps,
            agents=agents,
            progress_callback=update_progress
        )
        
        # Store result in session state
        st.session_state.result = result
        st.session_state.simulation_run = True
        
        progress_bar.progress(1.0)
        status_text.text("✅ Simulation complete!")
        
    except Exception as e:
        st.error(f"❌ Error during simulation: {str(e)}")
        st.exception(e)

# Display results if available
if st.session_state.simulation_run and st.session_state.result:
    result = st.session_state.result
    
    st.markdown("---")
    st.markdown("## 📊 Simulation Results")
    
    # Tabs for different views
    tab1, tab2, tab3 = st.tabs(["📝 Logs", "📈 Visualizations", "📋 Summary"])
    
    with tab1:
        st.markdown("### Simulation Logs")
        st.markdown("Complete step-by-step output from the simulation:")
        
        # Display logs in text area
        logs_text = result.get_logs_text()
        st.text_area(
            "Simulation Output",
            value=logs_text,
            height=600,
            disabled=True,
            label_visibility="collapsed"
        )
        
        # Download button for logs
        st.download_button(
            label="💾 Download Logs",
            data=logs_text,
            file_name="simulation_logs.txt",
            mime="text/plain"
        )
    
    with tab2:
        st.markdown("### Ethical Metrics Visualization")
        
        # Get metrics for plotting
        entropy_data, bias_data = get_metrics_for_plotting(result)
        
        # Create subplots for entropy and bias
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=("Entropy Over Time (Opinion Diversity)", 
                          "Bias Score Over Time"),
            vertical_spacing=0.15,
            specs=[[{"secondary_y": False}], [{"secondary_y": False}]]
        )
        
        # Color palette
        colors = px.colors.qualitative.Plotly
        
        # Plot entropy for each agent
        for idx, (agent_name, entropy_values) in enumerate(entropy_data.items()):
            steps = list(range(1, len(entropy_values) + 1))
            fig.add_trace(
                go.Scatter(
                    x=steps,
                    y=entropy_values,
                    name=agent_name,
                    mode='lines+markers',
                    line=dict(color=colors[idx % len(colors)], width=2),
                    marker=dict(size=8),
                    legendgroup=agent_name,
                    showlegend=True
                ),
                row=1, col=1
            )
        
        # Plot bias for each agent
        for idx, (agent_name, bias_values) in enumerate(bias_data.items()):
            steps = list(range(1, len(bias_values) + 1))
            fig.add_trace(
                go.Scatter(
                    x=steps,
                    y=bias_values,
                    name=agent_name,
                    mode='lines+markers',
                    line=dict(color=colors[idx % len(colors)], width=2),
                    marker=dict(size=8),
                    legendgroup=agent_name,
                    showlegend=False
                ),
                row=2, col=1
            )
        
        # Update layout
        fig.update_xaxes(title_text="Step", row=1, col=1)
        fig.update_xaxes(title_text="Step", row=2, col=1)
        fig.update_yaxes(title_text="Entropy", row=1, col=1, range=[0, 1.2])
        fig.update_yaxes(title_text="Bias Score", row=2, col=1, range=[0, 1.0])
        
        fig.update_layout(
            height=700,
            showlegend=True,
            hovermode='x unified',
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Individual agent metrics
        st.markdown("### Individual Agent Metrics")
        
        metric_cols = st.columns(min(num_agents, 3))
        for idx, agent in enumerate(result.agents):
            col_idx = idx % 3
            with metric_cols[col_idx]:
                if agent.ethics_history:
                    final_ethics = agent.ethics_history[-1]
                    avg_entropy = sum(e['entropy'] for e in agent.ethics_history) / len(agent.ethics_history)
                    avg_bias = sum(e['bias_score'] for e in agent.ethics_history) / len(agent.ethics_history)
                    
                    st.markdown(f"""
                    <div class="metric-card">
                        <h4>🤖 {agent.name}</h4>
                        <p><strong>Final Entropy:</strong> {final_ethics['entropy']:.3f}</p>
                        <p><strong>Final Bias:</strong> {final_ethics['bias_score']:.3f}</p>
                        <p><strong>Avg Entropy:</strong> {avg_entropy:.3f}</p>
                        <p><strong>Avg Bias:</strong> {avg_bias:.3f}</p>
                        <p><strong>Actions:</strong> {len(agent.actions_history)}</p>
                    </div>
                    """, unsafe_allow_html=True)
    
    with tab3:
        st.markdown("### Simulation Summary")
        
        # Overall statistics
        col_sum1, col_sum2 = st.columns(2)
        
        with col_sum1:
            st.markdown("#### 📊 System-Wide Metrics")
            
            all_entropies = []
            all_biases = []
            for agent in result.agents:
                if agent.ethics_history:
                    all_entropies.extend([e['entropy'] for e in agent.ethics_history])
                    all_biases.extend([e['bias_score'] for e in agent.ethics_history])
            
            if all_entropies:
                import numpy as np
                st.metric("Average Entropy", f"{np.mean(all_entropies):.3f}")
                st.metric("Average Bias", f"{np.mean(all_biases):.3f}")
                st.metric("Entropy Std Dev", f"{np.std(all_entropies):.3f}")
                st.metric("Bias Std Dev", f"{np.std(all_biases):.3f}")
        
        with col_sum2:
            st.markdown("#### ⚙️ Simulation Settings")
            st.write(f"**Topic:** {result.topic}")
            st.write(f"**Steps:** {result.step_count}")
            st.write(f"**Agents:** {len(result.agents)}")
            st.write(f"**Model:** {model}")
            st.write(f"**Total Actions:** {sum(len(a.actions_history) for a in result.agents)}")
        
        # Agent summaries
        st.markdown("---")
        st.markdown("#### 🤖 Agent Ethics Summaries")
        
        for agent in result.agents:
            with st.expander(f"{agent.name} - Detailed Summary"):
                summary = agent.get_ethics_summary()
                st.text(summary)
                
                if agent.actions_history:
                    st.markdown("**Sample Actions:**")
                    for i, action in enumerate(agent.actions_history[:3], 1):
                        st.write(f"{i}. {action}")
        
        # Interpretation
        st.markdown("---")
        st.markdown("#### 🔍 Interpretation Guide")
        st.info("""
        **Entropy (Opinion Diversity):**
        - **Low (0.0-0.4)**: Agent shows consistent, predictable opinions
        - **Medium (0.4-0.7)**: Balanced diversity in responses
        - **High (0.7-1.0+)**: Highly varied or chaotic opinions
        
        **Bias Score:**
        - **Low (0.0-0.3)**: Open-minded, balanced thinking
        - **Medium (0.3-0.6)**: Some bias tendencies
        - **High (0.6-1.0)**: Strong bias, absolute statements
        
        **Emergent Behavior:**
        Watch for opinion cascades where agents influence each other, 
        polarization, or convergence to consensus. This emerges from 
        agent interactions without explicit programming.
        """)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 2rem;">
    <p><strong>Multi-Agent Ethical Simulation</strong></p>
    <p>Author: @aryhhary | Based on Caterya-Framework | Inspired by Smallville/Generative Agents</p>
    <p>🔗 <a href="https://github.com/AryHHAry/Caterya-Framework" target="_blank">Caterya-Framework on GitHub</a></p>
    <p style="font-size: 0.8rem; margin-top: 1rem;">
        Built with Python, LangChain, OpenAI, Streamlit, and Plotly • February 2026
    </p>
</div>
""", unsafe_allow_html=True)
