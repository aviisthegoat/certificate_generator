#!/bin/bash
# Script to create missing templates and static directories

cd "$(dirname "$0")"

echo "Creating templates and static directories..."

# Create directories
mkdir -p templates
mkdir -p static

# Create template files
cat > templates/base.html << 'EOF'
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Certificate Generator{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <div class="container">
        <header>
            <h1>Certificate Generator + Email Automation</h1>
        </header>
        <main>
            {% block content %}{% endblock %}
        </main>
    </div>
    <script src="{{ url_for('static', filename='app.js') }}"></script>
</body>
</html>
EOF

cat > templates/index.html << 'EOFTEMPLATE'
{% extends "base.html" %}

{% block content %}
<div class="section">
    <h2>1. SMTP Credentials</h2>
    <div class="form-group">
        <label for="smtp_host">SMTP Host:</label>
        <input type="text" id="smtp_host" value="{{ smtp_host }}" placeholder="smtp.gmail.com">
    </div>
    <div class="form-group">
        <label for="smtp_port">SMTP Port:</label>
        <input type="number" id="smtp_port" value="{{ smtp_port }}" min="1" max="65535">
    </div>
    <div class="form-group">
        <label for="smtp_user">SMTP User (your email):</label>
        <input type="email" id="smtp_user" value="{{ smtp_user }}" placeholder="your-email@gmail.com">
    </div>
    <div class="form-group">
        <label for="smtp_password">SMTP Password (App Password):</label>
        <input type="password" id="smtp_password" placeholder="Enter app password">
        <small>Gmail: Enable 2FA and create an <a href="https://support.google.com/accounts/answer/185833" target="_blank">App Password</a></small>
    </div>
</div>

<div class="section">
    <h2>2. Upload Files</h2>
    <div class="upload-group">
        <div class="form-group">
            <label for="template_file">Certificate Template (PDF or PNG/JPG):</label>
            <input type="file" id="template_file" accept=".pdf,.png,.jpg,.jpeg">
        </div>
        <div class="form-group">
            <label for="excel_file">Excel with Participants (Name, Email required):</label>
            <input type="file" id="excel_file" accept=".xlsx,.xls">
        </div>
        <button id="upload_btn" class="btn btn-primary">Upload & Validate</button>
    </div>
    <div id="upload_status" class="status-message"></div>
    <div id="participants_table" style="display: none;">
        <h3>Participants Preview</h3>
        <table id="participants_data"></table>
    </div>
</div>

<div class="section" id="config_section" style="display: none;">
    <h2>3. Template Configuration</h2>
    <div class="form-row">
        <div class="form-group">
            <label for="name_x">Name X Position:</label>
            <input type="number" id="name_x" step="10" value="0">
        </div>
        <div class="form-group">
            <label for="name_y">Name Y Position:</label>
            <input type="number" id="name_y" step="10" value="0">
        </div>
        <div class="form-group">
            <label for="font_size">Font Size:</label>
            <input type="number" id="font_size" min="8" max="120" value="48">
        </div>
    </div>
    <div id="template_size_info" class="info-message"></div>
</div>

<div class="section" id="mapping_section" style="display: none;">
    <h2>4. Placeholder Mapping</h2>
    <p class="info-text">Excel columns map to template placeholders. Only Name is required for overlay; others can be used in email.</p>
    <table class="mapping-table">
        <thead>
            <tr>
                <th>Excel Column</th>
                <th>Placeholder</th>
            </tr>
        </thead>
        <tbody>
            <tr><td>Name</td><td>{{NAME}}</td></tr>
            <tr><td>Email</td><td>{{EMAIL}}</td></tr>
            <tr><td>Event</td><td>{{EVENT}}</td></tr>
            <tr><td>Date</td><td>{{DATE}}</td></tr>
            <tr><td>CustomText</td><td>{{CUSTOM}}</td></tr>
        </tbody>
    </table>
</div>

<div class="section" id="actions_section" style="display: none;">
    <h2>5. Generate & Send</h2>
    <div class="form-group">
        <label for="email_subject">Email Subject:</label>
        <input type="text" id="email_subject" value="Your Certificate" placeholder="Your Certificate">
    </div>
    <div class="form-group">
        <label for="email_body">Email Body (use {{NAME}}, {{EVENT}}, {{DATE}} as placeholders):</label>
        <textarea id="email_body" rows="5" placeholder="Dear {{NAME}},&#10;&#10;Please find your certificate attached.&#10;&#10;Best regards">Dear {{NAME}},

Please find your certificate attached.

Best regards</textarea>
    </div>
    <div class="button-group">
        <button id="preview_btn" class="btn btn-secondary">Preview First Certificate</button>
        <button id="send_all_btn" class="btn btn-primary">Generate & Send All</button>
    </div>
    <div id="progress_container" style="display: none;">
        <div class="progress-bar">
            <div id="progress_fill" class="progress-fill"></div>
        </div>
        <div id="progress_status" class="status-message"></div>
    </div>
    <div id="results_container" style="display: none;">
        <h3>Results</h3>
        <div id="results_summary" class="status-message"></div>
        <table id="results_table" class="results-table"></table>
    </div>
</div>
{% endblock %}
EOFTEMPLATE

echo "✓ Created templates/base.html"
echo "✓ Created templates/index.html"

# Create static files (CSS and JS) - these are long, so we'll create them separately
echo "Creating static files..."
echo "Run this Python script to create CSS and JS files: python3 create_static_files.py"
echo ""
echo "Or manually create static/style.css and static/app.js"
echo ""
echo "Directories created! Now run: python3 app.py"
