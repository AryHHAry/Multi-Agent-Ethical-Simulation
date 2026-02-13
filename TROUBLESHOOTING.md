# 🔧 Troubleshooting Guide

Common issues and solutions for Multi-Agent Ethical Simulation.

---

## Table of Contents

1. [Installation Issues](#installation-issues)
2. [API Key Issues](#api-key-issues)
3. [Runtime Errors](#runtime-errors)
4. [Performance Issues](#performance-issues)
5. [UI Issues](#ui-issues)
6. [Cost & Billing](#cost--billing)

---

## Installation Issues

### Python Version Error

**Problem:** "Python 3.9 or higher is required"

**Solution:**
```bash
# Check current version
python --version

# Install Python 3.9+ from:
# - Windows/Mac: https://www.python.org/downloads/
# - Linux: Use package manager (apt, yum, etc.)
```

### Module Not Found Error

**Problem:** `ModuleNotFoundError: No module named 'openai'` (or other modules)

**Solution:**
```bash
# Make sure virtual environment is activated
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# If still fails, try upgrading pip first:
pip install --upgrade pip
pip install -r requirements.txt
```

### Virtual Environment Issues

**Problem:** Can't create or activate virtual environment

**Solution:**
```bash
# Linux/Mac - if venv module is missing:
sudo apt-get install python3-venv  # Ubuntu/Debian
# or
sudo yum install python3-venv      # CentOS/RHEL

# Windows - ensure Python was installed with venv:
# Reinstall Python and check "Add to PATH" and "pip" options

# Manual activation:
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate.bat
```

### Permission Denied on setup.sh

**Problem:** `bash: ./setup.sh: Permission denied`

**Solution:**
```bash
# Make script executable
chmod +x setup.sh

# Then run:
./setup.sh
```

---

## API Key Issues

### Invalid API Key

**Problem:** "Invalid API key" or "Incorrect API key provided"

**Solution:**
1. Verify key format (should start with `sk-`)
2. Check for extra spaces when copying
3. Ensure key is still valid at https://platform.openai.com/api-keys
4. Generate a new key if needed

### API Key Not Working

**Problem:** Key seems valid but calls fail

**Solution:**
1. Check account status: https://platform.openai.com/account/billing
2. Ensure you have credits or payment method set up
3. Check if free trial has expired
4. Verify account is not suspended

### Rate Limit Errors

**Problem:** "Rate limit reached for requests"

**Solution:**
```python
# Reduce number of agents or steps
# Wait a few minutes before retrying
# Check your rate limits at:
# https://platform.openai.com/account/rate-limits

# For paid accounts, you can request higher limits
```

---

## Runtime Errors

### LangChain Import Errors

**Problem:** `ImportError: cannot import name 'ChatOpenAI' from 'langchain_openai'`

**Solution:**
```bash
# Reinstall langchain packages
pip uninstall langchain langchain-openai -y
pip install langchain==0.1.9 langchain-openai==0.0.5

# If still fails, try:
pip install --upgrade --force-reinstall langchain langchain-openai
```

### Streamlit Won't Start

**Problem:** `streamlit: command not found` or similar

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Verify streamlit is installed
pip show streamlit

# If not installed:
pip install streamlit

# Try running with full path:
python -m streamlit run app.py
```

### Memory Errors

**Problem:** "MemoryError" or system freezes

**Solution:**
```python
# Reduce simulation complexity:
# - Use 3 agents instead of 7
# - Use 3-5 steps instead of 10
# - Clear browser cache
# - Restart Streamlit

# Close other applications to free RAM
```

### OpenAI Timeout Errors

**Problem:** "Request timed out" or "Connection error"

**Solution:**
1. Check internet connection
2. Check OpenAI status: https://status.openai.com/
3. Retry the simulation
4. Reduce max_tokens in agent.py if persistent

---

## Performance Issues

### Slow Simulation

**Problem:** Simulation takes too long

**Causes & Solutions:**
```python
# 1. Too many agents or steps
# - Start with 3 agents, 5 steps
# - Gradually increase

# 2. Using GPT-4o instead of GPT-3.5-turbo
# - Switch to gpt-3.5-turbo for faster responses
# - GPT-4o is slower and more expensive

# 3. Network latency
# - Check internet speed
# - Try different time of day

# Expected times (with gpt-3.5-turbo):
# - 3 agents, 5 steps: ~30-60 seconds
# - 5 agents, 5 steps: ~60-90 seconds
# - 7 agents, 10 steps: ~2-3 minutes
```

### UI Lag

**Problem:** Streamlit interface is slow/unresponsive

**Solution:**
```bash
# Clear browser cache
# Restart Streamlit app (Ctrl+C, then restart)
# Close other browser tabs
# Use Chrome/Firefox (better Streamlit support)

# If persistent, check system resources:
# - Close other applications
# - Check CPU/RAM usage
```

---

## UI Issues

### Charts Not Displaying

**Problem:** Plotly charts don't show or are blank

**Solution:**
```bash
# Update plotly
pip install --upgrade plotly

# Clear browser cache
# Restart Streamlit

# Check browser console for errors (F12)
```

### Logs Not Showing

**Problem:** Simulation logs are empty or incomplete

**Solution:**
1. Ensure simulation completed (check for success message)
2. Scroll up in logs text area
3. Check that simulation ran (click "Run Simulation" again)
4. Refresh browser page

### Download Button Not Working

**Problem:** Can't download logs

**Solution:**
```python
# Check browser download settings
# Try different browser
# Check file permissions in download folder
# Copy logs manually from text area
```

---

## Cost & Billing

### Unexpected Costs

**Problem:** Higher costs than expected

**Analysis:**
```python
# Calculate expected cost:
# Example: 3 agents × 5 steps × 2 LLM calls/agent = 30 calls
# Avg 150 tokens/call = 4,500 tokens
# GPT-3.5-turbo: ~$0.0005/1K tokens
# Total: ~$0.002-0.003 per simulation

# Cost factors:
# 1. Number of agents (exponential impact)
# 2. Number of steps (linear impact)
# 3. Model choice (GPT-4o is 10-20x more expensive)
# 4. Topic complexity (longer responses)
```

**Solution:**
1. Use GPT-3.5-turbo (cheapest)
2. Limit to 3-5 agents
3. Limit to 3-5 steps initially
4. Monitor usage: https://platform.openai.com/usage
5. Set spending limits: https://platform.openai.com/account/billing/limits

### Out of Credits

**Problem:** "You exceeded your current quota"

**Solution:**
1. Add credits: https://platform.openai.com/account/billing
2. Set up payment method
3. Check if free trial expired
4. Contact OpenAI support if account issue

---

## Advanced Troubleshooting

### Debug Mode

Enable debug mode by modifying app.py:

```python
# Add at top of app.py
import streamlit as st
st.set_option('deprecation.showPyplotGlobalUse', False)

# Add debug output
if st.checkbox("Debug Mode"):
    st.write("Session State:", st.session_state)
    st.write("Agent Details:", agents)
```

### Logging

Add detailed logging:

```python
# In agent.py or simulation.py
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Use in code:
logger.debug(f"Agent {self.name} reflecting: {context}")
```

### API Call Inspection

Inspect actual API calls:

```python
# In agent.py, add before llm.invoke():
print(f"Calling LLM with:")
print(f"System: {system_msg.content}")
print(f"Human: {human_msg.content}")

# After response:
print(f"Response: {response.content}")
```

---

## Getting Help

If your issue isn't listed here:

### 1. Check Documentation
- README.md - Full documentation
- QUICKSTART.md - Setup guide
- CHANGELOG.md - Version history

### 2. Verify Installation
```bash
python verify_installation.py
```

### 3. Test with Minimal Config
- 3 agents
- 2 steps
- GPT-3.5-turbo
- Simple topic

### 4. Check Logs
- Streamlit terminal output
- Browser console (F12)
- Error messages in UI

### 5. Search Issues
- Check GitHub issues (if available)
- Search error message online
- Check OpenAI community forum

### 6. Report Bug
When reporting:
1. Python version (`python --version`)
2. OS (Windows/Mac/Linux)
3. Full error message
4. Steps to reproduce
5. Configuration used

---

## Common Error Messages Reference

| Error | Likely Cause | Quick Fix |
|-------|--------------|-----------|
| `ModuleNotFoundError` | Missing package | `pip install -r requirements.txt` |
| `Invalid API key` | Wrong/expired key | Get new key from OpenAI |
| `Rate limit exceeded` | Too many requests | Wait 1 minute, reduce agents/steps |
| `Connection error` | Network/OpenAI down | Check internet, retry later |
| `MemoryError` | Too complex simulation | Reduce agents/steps |
| `Streamlit error` | UI issue | Clear cache, restart |
| `No such file` | Wrong directory | `cd` to correct folder |
| `Permission denied` | File permissions | `chmod +x setup.sh` |

---

## Prevention Tips

### Best Practices

1. **Start Small**: Always test with 3 agents, 3-5 steps
2. **Use GPT-3.5**: Switch to GPT-4o only when needed
3. **Monitor Costs**: Check OpenAI usage dashboard regularly
4. **Save Work**: Download logs after each successful run
5. **Virtual Environment**: Always use venv to avoid conflicts
6. **Update Regularly**: Keep dependencies up to date
7. **Read Errors**: Error messages usually indicate the problem
8. **Test API Key**: Verify key works before long simulations

### Maintenance

```bash
# Weekly: Update dependencies
pip install --upgrade -r requirements.txt

# Monthly: Clean up
pip cache purge
rm -rf __pycache__/
rm -rf .streamlit/cache/

# As needed: Fresh install
rm -rf venv/
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Still Stuck?

Contact:
- Email/Twitter: @aryhhary
- GitHub Issues: [Create new issue]
- OpenAI Support: support@openai.com (for API issues)

**Include in your message:**
- Operating system
- Python version
- Full error message
- What you've tried
- Minimal code to reproduce

---

**Remember:** Most issues are simple fixes! Check the basics first:
1. ✅ Python 3.9+
2. ✅ Dependencies installed
3. ✅ Valid API key
4. ✅ Internet connection
5. ✅ Correct directory

Good luck! 🚀
