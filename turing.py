import json
import os
import sys

BLANK = "Δ"
MAX_STEPS = 100000


def show(tape, head):
    return "".join(f"[{c}]" if i == head else c for i, c in enumerate(tape))


def simulate(machine, text):
    """Return (accepted, trace)."""
    transitions = machine["transitions"]
    state = machine["start_state"]
    tape = list(text) or [BLANK]
    head = 0
    trace = [(state, show(tape, head))]

    for _ in range(MAX_STEPS):
        if state in machine["halt_states"]:
            return True, trace
        rule = transitions.get(state, {}).get(tape[head])
        if rule is None:
            return False, trace

        tape[head] = rule["write"]
        head += 1 if rule["move"] == "R" else -1
        state = rule["next_state"]
        if head < 0:
            return False, trace
        if head == len(tape):
            tape.append(BLANK)
        trace.append((state, show(tape, head)))

    sys.exit("Stopped: too many steps, the machine may loop forever")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    folder = os.path.dirname(os.path.abspath(__file__))
    filename = sys.argv[1] if len(sys.argv) > 1 else os.path.join(folder, "turing.json")
    with open(filename, encoding="utf-8") as file:
        machine = json.load(file)
    text = sys.argv[2] if len(sys.argv) > 2 else machine["test_string"]

    accepted, trace = simulate(machine, text)
    print("Input:", text)
    print(f"{'STATE':<10}TAPE")
    for state, tape in trace:
        print(f"{state:<10}{tape}")
    print("Status:", "ACCEPTED (HALT)" if accepted else "REJECTED")


if __name__ == "__main__":
    main()
