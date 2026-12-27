# Basic Chatbot (AlphaBot)

**CodeAlpha Python Programming Internship (M1) — Task 4**

A modular, rule-based console chatbot written in pure Python using regular-expression intent matching, lightweight session memory, safe arithmetic evaluation, and optional `.txt` chat transcript logging.

## Features

- Ordered regex intent-matching pipeline covering greetings, small talk, help menu, jokes, and Python/Data Science/AI facts
- Session name memory (`"my name is ..."` / `"what is my name?"`)
- Safe two-operand arithmetic (`+`, `-`, `*`, `/`) without `eval()`, including divide-by-zero handling
- Real-time current date and time responses
- On-demand transcript export (`save`) and exit-prompt saving to timestamped `.txt` files
- Zero third-party dependencies (Python standard library only)

## Project Structure

```text
CodeAlpha_BasicChatbot/
├── basic_chatbot.py
├── sample_chat_log.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Requirements

- Python 3.8+ (no external packages required)

## Usage

```bash
gh repo clone RohitxPrajapati/CodeAlpha_BasicChatbot
cd CodeAlpha_BasicChatbot
python basic_chatbot.py
```

### Example Commands

- `hello`, `how are you`, `thanks`
- `my name is Rohit` / `what is my name?`
- `25 * 4` or `calc 45 / 5`
- `what time is it` / `today`
- `what is Python` / `data science` / `tell me a joke`
- `help`, `save`, `bye`

See `sample_chat_log.txt` for a complete sample session transcript.

## Author

**Rohit Prajapati**  
B.Tech CSE (Data Science & Artificial Intelligence) — SRM University Delhi-NCR, Sonepat  
GitHub: @RohitxPrajapati

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
