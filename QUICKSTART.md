# 🚀 Quick Start Guide

Get up and running with Multi-Agent Ethical Simulation in 5 minutes!

## Prerequisites

✅ Python 3.9 or higher installed  
✅ OpenAI API key ([Get one here](https://platform.openai.com/api-keys))  
✅ 5 minutes of your time

---

## Step 1: Download & Extract

Download this project and extract it to a folder on your computer.

```bash
cd multi-agent-ethical-simulation
```

---

## Step 2: Install Dependencies

### Option A: Using Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Option B: Direct Install

```bash
pip install -r requirements.txt
```

---

## Step 3: Run the App

```bash
streamlit run app.py
```

Your browser should automatically open to `http://localhost:8501`

---

## Step 4: Configure & Run

1. **Enter API Key**: Paste your OpenAI API key in the input field
2. **Choose Settings** (or use defaults):
   - Topic: "Diskusi kebijakan lingkungan: Apakah kita harus melarang penggunaan plastik sekali pakai?"
   - Steps: 5
   - Agents: 3 (Alice, Bob, Charlie)
   - Model: gpt-3.5-turbo
3. **Click "🚀 Run Simulation"**
4. **Watch the magic happen!**

---

## Step 5: Explore Results

Navigate through three tabs:

📝 **Logs Tab**
- See step-by-step agent thoughts and actions
- Download logs as text file

📈 **Visualizations Tab**
- Interactive Plotly charts showing entropy and bias over time
- Compare agent metrics

📋 **Summary Tab**
- Overall statistics
- Agent summaries
- Interpretation guide

---

## 💡 Tips for First-Time Users

### Start Small
- Use default settings (3 agents, 5 steps)
- Cost: ~$0.002-0.003 per simulation with GPT-3.5-turbo

### Try Different Topics
```
"Should AI be regulated by government?"
"Universal Basic Income: Good or bad?"
"Remote work vs office: Which is better?"
```

### Watch for Emergent Behavior
- See how Charlie (neutral) gets influenced by Alice and Bob
- Notice opinion cascades and polarization
- Observe how bias scores change

### Understand the Metrics

**Entropy** (Opinion Diversity)
- 0.0-0.4: Consistent opinions
- 0.4-0.7: Balanced diversity
- 0.7-1.0+: High variation/chaos

**Bias Score**
- 0.0-0.3: Open-minded
- 0.3-0.6: Some bias
- 0.6-1.0: Strong bias

---

## ⚠️ Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### "Invalid API key"
- Check that key starts with `sk-`
- Get new key at https://platform.openai.com/api-keys
- Make sure you have credits in your account

### Streamlit won't start
```bash
# Try with full path
python -m streamlit run app.py

# Check Python version (needs 3.9+)
python --version
```

---

## 📚 Next Steps

Once you're comfortable:

1. **Experiment with Settings**
   - Try 7 agents
   - Run 10 steps
   - Test different LLM models

2. **Modify Agent Personalities**
   - Edit `agent.py` → `DEFAULT_AGENTS`
   - Create specialized agents

3. **Analyze Patterns**
   - Look for opinion cascades
   - Study polarization dynamics
   - Export and analyze data

4. **Read Full Documentation**
   - See `README.md` for complete details
   - Learn about extending the system
   - Understand the architecture

---

## 🎯 Example Use Cases

### Education
- Teach students about AI ethics
- Demonstrate emergent behavior
- Explore opinion dynamics

### Research
- Study multi-agent systems
- Test ethical frameworks
- Analyze bias propagation

### Development
- Prototype conversation systems
- Test LLM prompting strategies
- Build agent-based applications

---

## 💰 Cost Estimate

**Typical simulation costs** (GPT-3.5-turbo):
- 3 agents × 5 steps: ~$0.002-0.003
- 5 agents × 5 steps: ~$0.004-0.005
- 7 agents × 10 steps: ~$0.010-0.015

**Budget-friendly testing:**
- Start with 3 agents, 2-3 steps
- Use GPT-3.5-turbo (cheapest)
- Monitor usage at https://platform.openai.com/usage

---

## 🤝 Get Help

Having issues? Try these resources:

1. **README.md** - Full documentation
2. **GitHub Issues** - Report bugs
3. **OpenAI Status** - https://status.openai.com/
4. **Check logs** - Look at error messages in the Logs tab

---

## 🎉 You're Ready!

That's it! You're now ready to explore emergent AI behavior and ethical dynamics.

**Remember:**
- Start small (3 agents, 5 steps)
- Monitor API costs
- Experiment with different topics
- Have fun! 🚀

---

**Author:** @aryhhary  
**Based on:** Caterya-Framework  
**Inspired by:** Smallville/Generative Agents

Happy simulating! 🤖✨
