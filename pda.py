import json
import os
import sys

BLANK = "Δ"
MAX_STEPS = 100000


def simulate(machine, text):
    """Return (accepted, trace). Tries every path, so nondeterministic PDAs work."""
    nodes = machine["nodes"]
    first = [("START", BLANK, text + BLANK)]
    queue = [(machine["start"], 0, "", first)]
    visited = set()
    longest = first

    for _ in range(MAX_STEPS):
        if not queue:
            return False, longest + [("REJECT", "", "")]
        name, position, stack, trace = queue.pop(0)

        if name == "ACCEPT":
            return True, trace + [("ACCEPT", "", "")]
        if name == "REJECT" or (name, position, stack) in visited:
            continue
        visited.add((name, position, stack))

        node = nodes[name]
        if node["type"] == "READ":
            symbol = text[position] if position < len(text) else BLANK
            position += 1
            targets = node["next"].get(symbol, [])
        elif node["type"] == "POP":
            symbol = stack[0] if stack else BLANK
            stack = stack[1:]
            targets = node["next"].get(symbol, [])
        else:
            stack = node["symbol"] + stack
            targets = node["next"]

        if isinstance(targets, str):
            targets = [targets]
        tape = text[position:] + BLANK if position <= len(text) else BLANK
        trace = trace + [(name, stack + BLANK, tape)]
        if len(trace) > len(longest):
            longest = trace
        for target in targets:
            queue.append((target, position, stack, trace))

    sys.exit("Stopped: too many steps, the machine may loop forever")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    folder = os.path.dirname(os.path.abspath(__file__))
    filename = sys.argv[1] if len(sys.argv) > 1 else os.path.join(folder, "pda.json")
    with open(filename, encoding="utf-8") as file:
        machine = json.load(file)
    text = sys.argv[2] if len(sys.argv) > 2 else machine["test_string"]

    accepted, trace = simulate(machine, text)
    print("Input:", text)
    print(f"{'STATE':<10}{'STACK':<15}TAPE")
    for state, stack, tape in trace:
        print(f"{state:<10}{stack:<15}{tape}".rstrip())
    print("Status:", "ACCEPTED" if accepted else "REJECTED")


if __name__ == "__main__":
    main()
