# Certificate Generator + Email Automation

A Flask web app that generates personalized certificates from a template and Excel participant list, then emails them automatically.

## Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure SMTP** (copy `.env.example` to `.env` and fill in credentials)
   ```bash
   cp .env.example .env
   ```
   - **Gmail**: Enable 2FA, then create an [App Password](https://support.google.com/accounts/answer/185833)
   - **Outlook**: Use app-specific password

## Usage

1. **Install dependencies** (if not already done):
   ```bash
   pip3 install -r requirements.txt
   ```

2. **Run the Flask app**:
   ```bash
   python3 app.py
   ```
   Or use the launcher script:
   ```bash
   python3 run.py
   ```

3. **Open your browser** to `http://127.0.0.1:5000`

### Troubleshooting

If you see an HTTP 403 error:
- Make sure Flask is installed: `pip3 install flask`
- Check that you're running the app from the project directory
- Try: `python3 -m flask run --host=127.0.0.1 --port=5000`
- Verify all files are readable: `chmod -R 644 *.py templates/* static/*`

3. Enter SMTP credentials (or load from `.env`)

4. Upload:
   - **Certificate template**: PDF or PNG/JPG with space for the participant name
   - **Excel file**: Must have `Name` and `Email` columns; optional: `Event`, `Date`, `CustomText`

5. Adjust template position (X, Y coordinates) if needed

6. Map Excel columns to placeholders (defaults: Name→{{NAME}}, Email→{{EMAIL}})

7. Click **Generate & Send All** to create certificates and email each participant

## Excel Format

| Required | Optional |
|----------|----------|
| Name | Event |
| Email | Date |
| | CustomText |

## Placeholders

Template overlays support: `{{NAME}}`, `{{EVENT}}`, `{{DATE}}`, `{{CUSTOM}}`
