"""CodeAlpha Python Programming Internship (M1) - Task 4: Basic Chatbot.

A rule-based console chatbot (AlphaBot) featuring regex intent matching,
session name memory, safe two-operand arithmetic, date/time lookups, and
optional transcript export to TXT.
"""

from __future__ import annotations

import operator
import random
import re
from datetime import datetime
from pathlib import Path

MATH_OPERATORS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}

MATH_PATTERN = re.compile(
    r"^\s*(?:calc(?:ulate)?\s+)?(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)\s*\??\s*$",
    re.IGNORECASE,
)

NAME_PATTERN = re.compile(
    r"\b(?:my name is|call me)\s+([a-zA-Z]+(?:\s+(?!and\b|i\b|from\b|a\b|the\b|in\b)[a-zA-Z]+)?)",
    re.IGNORECASE,
)

EXIT_PATTERN = re.compile(
    r"\b(?:bye|goodbye|exit|quit|see you|farewell)\b",
    re.IGNORECASE,
)

FALLBACK_RESPONSES = [
    "I'm not sure how to respond to that yet. Type 'help' to see what I can do.",
    "Interesting! I'm a rule-based bot—try asking for the time, a joke, math, or 'help'.",
    "I didn't catch that. Try '25 * 4', 'tell me a joke', or 'what is Python'.",
]


def normalize_text(text: str) -> str:
    """Lowercase input and remove punctuation other than apostrophes."""
    cleaned = re.sub(r"[^\w\s']", " ", text.lower())
    return re.sub(r"\s+", " ", cleaned).strip()


def format_number(value: float) -> str:
    """Format numeric results cleanly without trailing zeroes or -0."""
    if value == 0:
        return "0"
    if value.is_integer():
        return str(int(value))
    return f"{value:.6f}".rstrip("0").rstrip(".")


def handle_math(raw_text: str) -> str | None:
    """Safely evaluate basic two-operand arithmetic without using eval()."""
    match = MATH_PATTERN.match(raw_text)
    if not match:
        return None

    left = float(match.group(1))
    op_symbol = match.group(2)
    right = float(match.group(3))

    if op_symbol == "/" and right == 0:
        return "I can't divide by zero."

    result = MATH_OPERATORS[op_symbol](left, right)
    return f"{format_number(left)} {op_symbol} {format_number(right)} = {format_number(result)}"


def get_intent_rules(state: dict[str, str | None]) -> list[tuple[str, list[str]]]:
    """Return ordered (regex_pattern, responses) pairs for intent matching."""
    user_name = state["name"]
    name_suffix = f", {user_name}" if user_name else ""
    now = datetime.now()

    return [
        (
            r"\b(?:what is|what's|whats) my name\b|\bdo you know my name\b|\bwho am i\b",
            [
                f"You told me your name is {user_name}."
                if user_name
                else "You haven't told me your name yet! Say 'my name is <your name>'."
            ],
        ),
        (
            r"\b(?:current time|what time|the time|time is it)\b",
            [f"The current time is {now.strftime('%I:%M %p')}."],
        ),
        (
            r"\b(?:current date|what date|todays date|today's date|what day is it|today)\b",
            [f"Today is {now.strftime('%A, %B %d, %Y')}."],
        ),
        (
            r"\b(?:help|commands|what can you do|menu)\b",
            [
                "Here's what I understand:\n"
                "  - Greetings & small talk ('hello', 'how are you', 'thanks')\n"
                "  - Remembering your name ('my name is Alex', 'what is my name')\n"
                "  - Basic math ('12 * 8', 'calc 45 / 5')\n"
                "  - Date & time ('what time is it', 'today')\n"
                "  - Quick facts ('Python', 'data science', 'tell me a joke')\n"
                "  - Save transcript ('save') or quit ('bye', 'exit', 'quit')"
            ],
        ),
        (
            r"\b(?:who are you|what is your name|what's your name|what are you)\b",
            [
                "I'm AlphaBot, a rule-based Python chatbot built with regex intent matching."
            ],
        ),
        (
            r"\b(?:how are you|how's it going|how do you do|what's up|whats up)\b",
            [
                f"Running smoothly{name_suffix}! What would you like to chat about?",
                f"Doing great{name_suffix}—zero exceptions raised so far!",
            ],
        ),
        (
            r"\b(?:joke|funny|make me laugh)\b",
            [
                "Why do programmers prefer dark mode? Because light attracts bugs.",
                "A SQL query walks into a bar, sees two tables, and asks: 'Can I join you?'",
                "Why did the Python script go to therapy? It had too many unhandled exceptions.",
            ],
        ),
        (
            r"\bpython\b",
            [
                "Python powers automation, backend APIs, data analytics, and AI with libraries like Pandas, NumPy, and scikit-learn."
            ],
        ),
        (
            r"\b(?:data science|machine learning|artificial intelligence|nlp|ai|ml)\b",
            [
                "Rule-based chatbots match fixed patterns, while modern NLP uses ML classifiers and transformers to handle ambiguity and open-ended text."
            ],
        ),
        (
            r"\b(?:thanks|thank you|thx|appreciate)\b",
            [
                f"You're welcome{name_suffix}!",
                f"Happy to help{name_suffix}!",
            ],
        ),
        (
            r"\b(?:hi|hello|hey|greetings|good morning|good afternoon|good evening)\b",
            [
                f"Hello{name_suffix}! How can I help you today?",
                f"Hey{name_suffix}! Type 'help' to see what I can do.",
            ],
        ),
    ]


def generate_response(user_input: str, state: dict[str, str | None]) -> tuple[str, bool]:
    """Return (reply_text, should_exit) for a single user message."""
    normalized = normalize_text(user_input)
    if not normalized:
        return "Please type a message so I can respond.", False

    if EXIT_PATTERN.search(normalized):
        name_suffix = f", {state['name']}" if state["name"] else ""
        return f"Goodbye{name_suffix}! Have a great day.", True

    math_reply = handle_math(user_input)
    if math_reply is not None:
        return math_reply, False

    name_match = NAME_PATTERN.search(normalized)
    if name_match:
        state["name"] = name_match.group(1).title()
        return f"Nice to meet you, {state['name']}! How can I help you today?", False

    for pattern, responses in get_intent_rules(state):
        if re.search(pattern, normalized):
            return random.choice(responses), False

    return random.choice(FALLBACK_RESPONSES), False


def save_transcript(history: list[tuple[str, str]]) -> Path:
    """Save the conversation log to a timestamped TXT file."""
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = Path(f"chat_log_{stamp}.txt")
    lines = [
        "AlphaBot Chat Transcript",
        f"Saved: {datetime.now():%Y-%m-%d %H:%M:%S}",
        "=" * 40,
    ]
    for speaker, message in history:
        lines.append(f"{speaker}: {message}")
    filepath.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return filepath


def main() -> None:
    state: dict[str, str | None] = {"name": None}
    history: list[tuple[str, str]] = []

    print("=== CodeAlpha Basic Chatbot (AlphaBot) ===")
    print("Type 'help' for commands, 'save' to export chat log, or 'bye' to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nAlphaBot: Session ended. Goodbye!")
            break

        if user_input.lower() == "save":
            if not history:
                print("AlphaBot: Nothing to save yet.\n")
            else:
                path = save_transcript(history)
                print(f"AlphaBot: Transcript saved to {path.resolve()}\n")
            continue

        reply, should_exit = generate_response(user_input, state)
        print(f"AlphaBot: {reply}\n")

        if user_input:
            history.append(("You", user_input))
            history.append(("AlphaBot", reply))

        if should_exit:
            if history:
                save_choice = input("Save chat transcript to a .txt file? (y/n): ").strip().lower()
                if save_choice == "y":
                    path = save_transcript(history)
                    print(f"Transcript saved to: {path.resolve()}")
            break


if __name__ == "__main__":
    main()
