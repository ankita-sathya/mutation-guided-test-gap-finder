from src.main import simulate_code_mutations, simulate_signal_mutations, measure_fault_detection_strength, demo

def test_simulate_code_mutations():
    assert simulate_code_mutations("def foo(x): return x + 1") == {"mutations": ["def foo(x): return x + 1_mutated"]}

def test_simulate_signal_mutations():
    assert simulate_signal_mutations("signal_1") == {"mutations": ["signal_1_mutated"]}

def test_measure_fault_detection_strength():
    assert measure_fault_detection_strength(["def foo(x): return x + 1_mutated", "signal_1_mutated"]) == {"strength": 2}

def test_demo():
    assert demo() == {"strength": 2}
