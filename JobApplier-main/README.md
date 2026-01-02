# Job Search Bot

A Python-based bot that automates job application form filling using Playwright.

## Setup

1. Install Python 3.8 or higher
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Install Playwright browsers:
   ```bash
   playwright install
   ```

## Configuration

1. Update the `resume.json` file with your personal information
2. Create a `.env` file for any sensitive information (if needed)

## Usage

Run the bot:
```bash
python main.py
```

## Features

- Automated form filling using Playwright
- Resume data management through JSON
- Browser automation with error handling
- Configurable for different job boards

## Customization

To customize the bot for specific job boards:
1. Modify the `fill_form` method in `main.py`
2. Add specific selectors and form filling logic for the target website
3. Update the resume data structure in `resume.json` if needed

## Note

Make sure to respect the terms of service of the job boards you're targeting and implement appropriate delays between actions to avoid being blocked. 