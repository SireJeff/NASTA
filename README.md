![Nasta Banner](assets/Nasta_Banner.jpeg)

# Project NASTA & Bots

This repository contains a collection of Python tools for NASA data analysis and Telegram bot automation.

## Structure

- **`nasa_utils/`**: Scripts for interacting with NASA's Near Earth Object API.
- **`telegram_bots/`**: Various Telegram bots for reminders, VPN management, and administration.

## Getting Started

### Prerequisites

- Python 3.9+
- Docker (optional)

### Installation

1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r nasa_utils/requirements.txt
   pip install -r telegram_bots/requirements.txt
   ```

### Configuration

Copy `.env.example` to `.env` and fill in your API keys:
```bash
cp .env.example .env
```

**Required Keys:**
- `NASA_API_KEY`: For NASA utilities.
- `TELEGRAM_BOT_TOKEN`: For Telegram bots.

### Usage

**Run NASA Tool:**
```bash
cd nasa_utils
python nasta.py
```

**Run a Bot:**
```bash
cd telegram_bots
python bot.py
```

## Docker Support

Each directory has its own `Dockerfile`.
- `nasa_utils/Dockerfile`: Runs the NASA scheduler.
- `telegram_bots/Dockerfile`: Runs the bots.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

[MIT](LICENSE)
