let participants = [];
let templateInfo = null;

// Upload files
document.getElementById('upload_btn').addEventListener('click', async () => {
    const templateFile = document.getElementById('template_file').files[0];
    const excelFile = document.getElementById('excel_file').files[0];
    const fontFile = document.getElementById('font_file') ? document.getElementById('font_file').files[0] : null;

    if (!templateFile || !excelFile) {
        showStatus('upload_status', 'Please select both a template and an Excel file', 'error');
        return;
    }

    const formData = new FormData();
    formData.append('template', templateFile);
    formData.append('excel', excelFile);
    if (fontFile) {
        formData.append('font', fontFile);
    }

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

        showStatus('upload_status', `Successfully loaded ${data.participant_count} students from Excel`, 'success');
        
        // Show participants table
        displayParticipants(data.participants);
        
        // Update config defaults
        document.getElementById('name_x').value = Math.round(data.default_x);
        document.getElementById('name_y').value = Math.round(data.default_y);
        document.getElementById('template_size_info').textContent = 
            `Template size: ${Math.round(data.template_width)} x ${Math.round(data.template_height)}`;

        // Show clickable template preview
        const previewWrapper = document.getElementById('preview_image_wrapper');
        const previewImg = document.getElementById('template_preview');
        if (previewWrapper && previewImg) {
            previewImg.src = `/api/template-preview?ts=${Date.now()}`;
            previewWrapper.style.display = 'block';

            previewImg.onclick = (e) => {
                const rect = previewImg.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;

                const pdfX = x / rect.width * templateInfo.width;
                const pdfY = y / rect.height * templateInfo.height;

                document.getElementById('name_x').value = Math.round(pdfX);
                document.getElementById('name_y').value = Math.round(pdfY);
            };
        }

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
    const font_family = document.getElementById('font_family')?.value || 'system-helvetica';
    const font_bold = document.getElementById('font_bold')?.checked || false;
    const font_italic = document.getElementById('font_italic')?.checked || false;
    const font_underline = document.getElementById('font_underline')?.checked || false;

    try {
        const response = await fetch('/api/preview', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name_x, name_y, font_size, font_family, font_bold, font_italic, font_underline })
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

// Generate all certificates (ZIP download)
document.getElementById('send_all_btn').addEventListener('click', async () => {
    if (participants.length === 0) {
        alert('Please upload an Excel file with student names first');
        return;
    }

    const name_x = parseFloat(document.getElementById('name_x').value);
    const name_y = parseFloat(document.getElementById('name_y').value);
    const font_size = parseInt(document.getElementById('font_size').value);
    const font_family = document.getElementById('font_family')?.value || 'system-helvetica';
    const font_bold = document.getElementById('font_bold')?.checked || false;
    const font_italic = document.getElementById('font_italic')?.checked || false;
    const font_underline = document.getElementById('font_underline')?.checked || false;

    const btn = document.getElementById('send_all_btn');
    btn.disabled = true;
    btn.textContent = 'Generating certificates...';

    document.getElementById('progress_container').style.display = 'block';
    document.getElementById('results_container').style.display = 'none';
    document.getElementById('progress_fill').style.width = '30%';
    document.getElementById('progress_status').textContent = 'Generating certificates...';

    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                name_x,
                name_y,
                font_size,
                font_family,
                font_bold,
                font_italic,
                font_underline,
            })
        });

        if (!response.ok) {
            let msg = 'Generation failed';
            try {
                const data = await response.json();
                msg = data.error || msg;
            } catch (_) {}
            alert(msg);
            return;
        }

        // Download ZIP
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'certificates.zip';
        a.click();
        window.URL.revokeObjectURL(url);

        document.getElementById('progress_fill').style.width = '100%';
        document.getElementById('progress_status').textContent = 'Done! ZIP download started.';
        document.getElementById('progress_status').className = 'status-message success';

    } catch (error) {
        alert(`Error: ${error.message}`);
    } finally {
        btn.disabled = false;
        btn.textContent = 'Generate All Certificates (ZIP Download)';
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
    
    if (!data || data.length === 0) {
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
