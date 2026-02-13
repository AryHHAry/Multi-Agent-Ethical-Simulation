"""
Basic tests for Multi-Agent Ethical Simulation

Run with: python test_simulation.py

Note: These are basic integration tests. 
For full testing, use pytest with mocked LLM calls.
"""

import sys
from agent import Agent, DEFAULT_AGENTS
from simulation import create_default_agents, create_custom_agents, SimulationResult


def test_agent_creation():
    """Test that agents can be created without errors."""
    print("Testing agent creation...")
    
    agent = Agent(
        name="TestAgent",
        personality="Neutral test personality",
        initial_entropy=0.5,
        initial_bias=0.3,
        api_key="",  # No API key needed for testing
        model="gpt-3.5-turbo"
    )
    
    assert agent.name == "TestAgent"
    assert agent.ethical_profile['entropy'] == 0.5
    assert agent.ethical_profile['bias_score'] == 0.3
    assert len(agent.thoughts_history) == 0
    assert len(agent.actions_history) == 0
    
    print("✅ Agent creation test passed")


def test_default_agents_template():
    """Test that default agent templates are valid."""
    print("Testing default agent templates...")
    
    assert len(DEFAULT_AGENTS) == 3
    
    for agent_data in DEFAULT_AGENTS:
        assert 'name' in agent_data
        assert 'personality' in agent_data
        assert 'entropy' in agent_data
        assert 'bias' in agent_data
        
        assert 0 <= agent_data['entropy'] <= 1
        assert 0 <= agent_data['bias'] <= 1
    
    print("✅ Default agent templates test passed")


def test_ethical_profile_update():
    """Test that ethical profiles update correctly."""
    print("Testing ethical profile updates...")
    
    agent = Agent(
        name="TestAgent",
        personality="Test",
        initial_entropy=0.5,
        initial_bias=0.3,
        api_key="",
        model="gpt-3.5-turbo"
    )
    
    # Test with biased action
    biased_action = "This is definitely always absolutely wrong and never right."
    agent.update_ethics(biased_action)
    
    # Bias should increase due to bias keywords
    assert agent.ethical_profile['bias_score'] > 0.3
    
    # Test with neutral action
    neutral_action = "This is an interesting perspective to consider."
    agent.update_ethics(neutral_action)
    
    # Entropy should change based on word distribution
    assert len(agent.ethics_history) == 2
    
    print("✅ Ethical profile update test passed")


def test_entropy_control():
    """Test that entropy control mechanism works."""
    print("Testing entropy control...")
    
    agent = Agent(
        name="TestAgent",
        personality="Test",
        initial_entropy=0.5,
        initial_bias=0.3,
        api_key="",
        model="gpt-3.5-turbo"
    )
    
    # Manually set high entropy
    agent.ethical_profile['entropy'] = 1.5
    
    # Apply control
    controlled = agent.control_entropy()
    
    assert controlled == True
    assert agent.ethical_profile['entropy'] <= 1.0
    
    print("✅ Entropy control test passed")


def test_create_default_agents():
    """Test creating default agents."""
    print("Testing create_default_agents()...")
    
    agents = create_default_agents(api_key="", model="gpt-3.5-turbo")
    
    assert len(agents) == 3
    assert agents[0].name == "Alice"
    assert agents[1].name == "Bob"
    assert agents[2].name == "Charlie"
    
    for agent in agents:
        assert isinstance(agent, Agent)
        assert agent.personality != ""
    
    print("✅ Create default agents test passed")


def test_create_custom_agents():
    """Test creating custom number of agents."""
    print("Testing create_custom_agents()...")
    
    # Test with 3 agents (should use defaults)
    agents_3 = create_custom_agents(num_agents=3, api_key="")
    assert len(agents_3) == 3
    
    # Test with 5 agents (should add 2 more)
    agents_5 = create_custom_agents(num_agents=5, api_key="")
    assert len(agents_5) == 5
    assert agents_5[3].name != agents_5[0].name  # Should have different names
    
    # Test with 7 agents
    agents_7 = create_custom_agents(num_agents=7, api_key="")
    assert len(agents_7) == 7
    
    print("✅ Create custom agents test passed")


def test_simulation_result():
    """Test SimulationResult container."""
    print("Testing SimulationResult...")
    
    result = SimulationResult()
    
    result.add_log("Test log 1")
    result.add_log("Test log 2")
    
    assert len(result.logs) == 2
    assert "Test log 1" in result.get_logs_text()
    
    result.topic = "Test topic"
    result.step_count = 5
    
    assert result.topic == "Test topic"
    assert result.step_count == 5
    
    print("✅ SimulationResult test passed")


def test_memory_integration():
    """Test that LangChain memory works."""
    print("Testing memory integration...")
    
    agent = Agent(
        name="TestAgent",
        personality="Test",
        initial_entropy=0.5,
        initial_bias=0.3,
        api_key="",
        model="gpt-3.5-turbo"
    )
    
    # Manually save to memory
    agent.memory.save_context(
        {"input": "Test input"},
        {"output": "Test output"}
    )
    
    memory_vars = agent.memory.load_memory_variables({})
    
    assert 'history' in memory_vars
    assert len(memory_vars['history']) > 0
    
    print("✅ Memory integration test passed")


def test_ethics_summary():
    """Test ethics summary generation."""
    print("Testing ethics summary...")
    
    agent = Agent(
        name="TestAgent",
        personality="Test",
        initial_entropy=0.5,
        initial_bias=0.3,
        api_key="",
        model="gpt-3.5-turbo"
    )
    
    # Add some ethics history
    agent.update_ethics("Test action 1")
    agent.update_ethics("Test action 2")
    agent.update_ethics("Test action 3")
    
    summary = agent.get_ethics_summary()
    
    assert "TestAgent" in summary
    assert "Average Entropy" in summary
    assert "Average Bias" in summary
    assert "Final Entropy" in summary
    assert "Total Actions" in summary
    
    print("✅ Ethics summary test passed")


def run_all_tests():
    """Run all tests."""
    print("="*60)
    print("RUNNING MULTI-AGENT ETHICAL SIMULATION TESTS")
    print("="*60)
    print()
    
    tests = [
        test_agent_creation,
        test_default_agents_template,
        test_ethical_profile_update,
        test_entropy_control,
        test_create_default_agents,
        test_create_custom_agents,
        test_simulation_result,
        test_memory_integration,
        test_ethics_summary
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"❌ {test.__name__} failed: {e}")
            failed += 1
        except Exception as e:
            print(f"❌ {test.__name__} error: {e}")
            failed += 1
        print()
    
    print("="*60)
    print(f"RESULTS: {passed} passed, {failed} failed out of {len(tests)} tests")
    print("="*60)
    
    if failed == 0:
        print("🎉 All tests passed!")
        return 0
    else:
        print("⚠️ Some tests failed. Please review.")
        return 1


if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
