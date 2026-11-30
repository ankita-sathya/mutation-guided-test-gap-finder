import json

def simulate_code_mutations(code: str) -> dict:
    """Simulate code mutations."""
    return {"mutations": [code + "_mutated"]}

def simulate_signal_mutations(signal: str) -> dict:
    """Simulate signal mutations."""
    return {"mutations": [signal + "_mutated"]}

def measure_fault_detection_strength(mutations: list) -> dict:
    """Measure fault detection strength."""
    return {"strength": len(mutations)}

def demo() -> dict:
    """Run demo functions on small built-in realistic sample data."""
    code = "def foo(x): return x + 1"
    signal = "signal_1"
    mutations = simulate_code_mutations(code)["mutations"] + simulate_signal_mutations(signal)["mutations"]
    return measure_fault_detection_strength(mutations)

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
