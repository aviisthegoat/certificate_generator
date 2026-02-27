#!/usr/bin/env python3
"""Create static CSS and JS files for Flask app."""

import os

# Create static directory if it doesn't exist
os.makedirs("static", exist_ok=True)

# CSS content
css_content = """* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
    background: #f5f5f5;
    color: #333;
    line-height: 1.6;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 20px;
}

header {
    background: #2c3e50;
    color: white;
    padding: 20px;
    border-radius: 8px;
    margin-bottom: 30px;
    text-align: center;
}

header h1 {
    font-size: 28px;
    font-weight: 600;
}

.section {
    background: white;
    padding: 25px;
    margin-bottom: 20px;
    border-radius: 8px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.section h2 {
    color: #2c3e50;
    margin-bottom: 20px;
    font-size: 22px;
    border-bottom: 2px solid #3498db;
    padding-bottom: 10px;
}

.form-group {
    margin-bottom: 20px;
}

.form-group label {
    display: block;
    margin-bottom: 5px;
    font-weight: 500;
    color: #555;
}

.form-group input[type="text"],
.form-group input[type="email"],
.form-group input[type="password"],
.form-group input[type="number"],
.form-group textarea,
.form-group select {
    width: 100%;
    padding: 10px;
    border: 1px solid #ddd;
    border-radius: 4px;
    font-size: 14px;
    font-family: inherit;
}

.form-group input[type="file"] {
    padding: 5px;
}

.form-group small {
    display: block;
    margin-top: 5px;
    color: #666;
    font-size: 12px;
}

.form-group small a {
    color: #3498db;
    text-decoration: none;
}

.form-group small a:hover {
    text-decoration: underline;
}

.form-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
}

.upload-group {
    display: grid;
    gap: 15px;
}

.button-group {
    display: flex;
    gap: 10px;
    margin-top: 20px;
}

.btn {
    padding: 12px 24px;
    border: none;
    border-radius: 4px;
    font-size: 16px;
    font-weight: 500;
    cursor: pointer;
    transition: background 0.3s;
}

.btn-primary {
    background: #3498db;
    color: white;
}

.btn-primary:hover:not(:disabled) {
    background: #2980b9;
}

.btn-secondary {
    background: #95a5a6;
    color: white;
}

.btn-secondary:hover:not(:disabled) {
    background: #7f8c8d;
}

.btn:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}

.status-message {
    padding: 12px;
    border-radius: 4px;
    margin: 15px 0;
}

.status-message.success {
    background: #d4edda;
    color: #155724;
    border: 1px solid #c3e6cb;
}

.status-message.error {
    background: #f8d7da;
    color: #721c24;
    border: 1px solid #f5c6cb;
}

.status-message.info {
    background: #d1ecf1;
    color: #0c5460;
    border: 1px solid #bee5eb;
}

.info-message {
    padding: 10px;
    background: #e7f3ff;
    color: #004085;
    border-radius: 4px;
    margin-top: 10px;
    font-size: 14px;
}

.info-text {
    color: #666;
    margin-bottom: 15px;
    font-size: 14px;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 15px;
}

table th,
table td {
    padding: 12px;
    text-align: left;
    border-bottom: 1px solid #ddd;
}

table th {
    background: #f8f9fa;
    font-weight: 600;
    color: #2c3e50;
}

table tr:hover {
    background: #f8f9fa;
}

.mapping-table {
    margin-top: 10px;
}

.results-table {
    margin-top: 15px;
}

.progress-bar {
    width: 100%;
    height: 30px;
    background: #e0e0e0;
    border-radius: 15px;
    overflow: hidden;
    margin: 15px 0;
}

.progress-fill {
    height: 100%;
    background: #3498db;
    width: 0%;
    transition: width 0.3s;
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 12px;
    font-weight: 500;
}

#participants_data {
    max-height: 400px;
    overflow-y: auto;
}

.status-badge {
    padding: 4px 8px;
    border-radius: 4px;
    font-size: 12px;
    font-weight: 500;
    text-transform: uppercase;
}

.status-badge.success {
    background: #d4edda;
    color: #155724;
}

.status-badge.error {
    background: #f8d7da;
    color: #721c24;
}

.status-badge.info {
    background: #d1ecf1;
    color: #0c5460;
}

#email_settings {
    margin-top: 15px;
}
"""

# JavaScript content
js_content = """let participants = [];
let templateInfo = null;

// Upload files
document.getElementById('upload_btn').addEventListener('click', async () => {
    const templateFile = document.getElementById('template_file').files[0];
    const excelFile = document.getElementById('excel_file').files[0];

    if (!templateFile || !excelFile) {
        showStatus('upload_status', 'Please select both files', 'error');
        return;
    }

    const formData = new FormData();
    formData.append('template', templateFile);
    formData.append('excel', excelFile);

    showStatus('upload_status', 'Uploading and validating...', 'info');

    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            showStatus('upload_status', data.error || 'Upload failed', 'error');
            return;
        }

        participants = data.participants;
        templateInfo = {
            width: data.template_width,
            height: data.template_height,
            default_x: data.default_x,
            default_y: data.default_y
        };

        showStatus('upload_status', `Successfully loaded ${data.participant_count} participants`, 'success');
        
        // Show participants table
        displayParticipants(data.participants);
        
        // Update config defaults
        document.getElementById('name_x').value = Math.round(data.default_x);
        document.getElementById('name_y').value = Math.round(data.default_y);
        document.getElementById('template_size_info').textContent = 
            `Template size: ${Math.round(data.template_width)} x ${Math.round(data.template_height)}`;

        // Show hidden sections
        document.getElementById('config_section').style.display = 'block';
        document.getElementById('mapping_section').style.display = 'block';
        document.getElementById('actions_section').style.display = 'block';

    } catch (error) {
        showStatus('upload_status', `Error: ${error.message}`, 'error');
    }
});

// Preview certificate
document.getElementById('preview_btn').addEventListener('click', async () => {
    const name_x = parseFloat(document.getElementById('name_x').value);
    const name_y = parseFloat(document.getElementById('name_y').value);
    const font_size = parseInt(document.getElementById('font_size').value);

    try {
        const response = await fetch('/api/preview', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name_x, name_y, font_size })
        });

        if (!response.ok) {
            const data = await response.json();
            alert(data.error || 'Preview failed');
            return;
        }

        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'preview_certificate.pdf';
        a.click();
        window.URL.revokeObjectURL(url);

    } catch (error) {
        alert(`Error: ${error.message}`);
    }
});

// Toggle email settings visibility
document.getElementById('enable_email').addEventListener('change', (e) => {
    const emailSettings = document.getElementById('email_settings');
    const btn = document.getElementById('send_all_btn');
    if (e.target.checked) {
        emailSettings.style.display = 'block';
        btn.textContent = 'Generate & Send All';
    } else {
        emailSettings.style.display = 'none';
        btn.textContent = 'Generate Certificates Only';
    }
});

// Send all certificates
document.getElementById('send_all_btn').addEventListener('click', async () => {
    const enableEmail = document.getElementById('enable_email').checked;
    const smtp_host = document.getElementById('smtp_host').value;
    const smtp_port = parseInt(document.getElementById('smtp_port').value);
    const smtp_user = document.getElementById('smtp_user').value;
    const smtp_password = document.getElementById('smtp_password').value;
    const name_x = parseFloat(document.getElementById('name_x').value);
    const name_y = parseFloat(document.getElementById('name_y').value);
    const font_size = parseInt(document.getElementById('font_size').value);
    const email_subject = document.getElementById('email_subject').value;
    const email_body = document.getElementById('email_body').value;

    if (enableEmail && (!smtp_user || !smtp_password)) {
        alert('Please enter SMTP credentials to send emails');
        return;
    }

    if (participants.length === 0) {
        alert('Please upload files first');
        return;
    }

    // Disable button
    const btn = document.getElementById('send_all_btn');
    btn.disabled = true;
    btn.textContent = enableEmail ? 'Generating & Sending...' : 'Generating...';

    // Show progress
    document.getElementById('progress_container').style.display = 'block';
    document.getElementById('results_container').style.display = 'none';

    try {
        const response = await fetch('/api/send', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                enable_email: enableEmail,
                smtp_host,
                smtp_port,
                smtp_user,
                smtp_password,
                name_x,
                name_y,
                font_size,
                email_subject,
                email_body
            })
        });

        const data = await response.json();

        if (!response.ok) {
            alert(data.error || 'Send failed');
            return;
        }

        // Show results
        document.getElementById('progress_fill').style.width = '100%';
        document.getElementById('progress_status').textContent = 'Complete!';
        document.getElementById('progress_status').className = 'status-message success';

        displayResults(data);

    } catch (error) {
        alert(`Error: ${error.message}`);
    } finally {
        btn.disabled = false;
        btn.textContent = enableEmail ? 'Generate & Send All' : 'Generate Certificates Only';
    }
});

function showStatus(elementId, message, type) {
    const element = document.getElementById(elementId);
    element.textContent = message;
    element.className = `status-message ${type}`;
    element.style.display = 'block';
}

function displayParticipants(data) {
    const table = document.getElementById('participants_data');
    const container = document.getElementById('participants_table');
    
    if (data.length === 0) {
        container.style.display = 'none';
        return;
    }

    const headers = Object.keys(data[0]);
    let html = '<thead><tr>';
    headers.forEach(h => html += `<th>${h}</th>`);
    html += '</tr></thead><tbody>';

    data.forEach(row => {
        html += '<tr>';
        headers.forEach(h => html += `<td>${row[h] || ''}</td>`);
        html += '</tr>';
    });
    html += '</tbody>';

    table.innerHTML = html;
    container.style.display = 'block';
}

function displayResults(data) {
    const container = document.getElementById('results_container');
    const summary = document.getElementById('results_summary');
    const table = document.getElementById('results_table');

    const generated = data.results.filter(r => r.status === 'generated').length;
    const sent = data.results.filter(r => r.status === 'sent').length;
    const failed = data.results.filter(r => r.status === 'error').length;
    
    if (generated > 0) {
        summary.textContent = `Done. Generated: ${generated}, Sent: ${sent}, Failed: ${failed}`;
    } else {
        summary.textContent = `Done. Sent: ${sent}, Failed: ${failed}`;
    }
    summary.className = `status-message ${failed === 0 ? 'success' : 'info'}`;

    if (data.results.length === 0) {
        container.style.display = 'none';
        return;
    }

    let html = '<thead><tr><th>Name</th><th>Email</th><th>Status</th><th>Message</th></tr></thead><tbody>';
    data.results.forEach(r => {
        let statusClass = 'info';
        if (r.status === 'sent') statusClass = 'success';
        else if (r.status === 'error') statusClass = 'error';
        else if (r.status === 'generated') statusClass = 'info';
        html += `<tr>
            <td>${r.name}</td>
            <td>${r.email}</td>
            <td><span class="status-badge ${statusClass}">${r.status}</span></td>
            <td>${r.message || ''}</td>
        </tr>`;
    });
    html += '</tbody>';

    table.innerHTML = html;
    container.style.display = 'block';
}
"""

# Write files
with open("static/style.css", "w") as f:
    f.write(css_content)
print("✓ Created static/style.css")

with open("static/app.js", "w") as f:
    f.write(js_content)
print("✓ Created static/app.js")

print("\n✓ All static files created!")
print("Now run: python3 app.py")
