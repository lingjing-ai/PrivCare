document.addEventListener('DOMContentLoaded', () => {
    const fileInput = document.getElementById('fileInput');
    const uploadArea = document.getElementById('dropZone');
    const previewSection = document.getElementById('previewSection');
    const previewImage = document.getElementById('previewImage');
    const removeBtn = document.getElementById('removeBtn');
    const uploadBtn = document.getElementById('uploadBtn');
    const loadingSection = document.getElementById('loadingSection');
    const resultSection = document.getElementById('resultSection');
    const resultText = document.getElementById('resultText');
    const riskLevelText = document.getElementById('riskLevelText');
    const resetBtn = document.getElementById('resetBtn');

    let selectedFile = null;

    // Purpose: handle file selection.
    fileInput.addEventListener('change', handleFileSelect);

    // Purpose: handle drag-and-drop upload.
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = 'var(--primary-color)';
        uploadArea.style.backgroundColor = '#eef2ff';
    });

    uploadArea.addEventListener('dragleave', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#e5e7eb';
        uploadArea.style.backgroundColor = 'transparent';
    });

    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#e5e7eb';
        uploadArea.style.backgroundColor = 'transparent';
        
        if (e.dataTransfer.files.length > 0) {
            handleFiles(e.dataTransfer.files);
        }
    });

    function handleFileSelect(e) {
        if (e.target.files.length > 0) {
            handleFiles(e.target.files);
        }
    }

    function handleFiles(files) {
        const file = files[0];
        if (file && file.type.startsWith('image/')) {
            selectedFile = file;
            const reader = new FileReader();
            reader.onload = (e) => {
                previewImage.src = e.target.result;
                showPreview();
            };
            reader.readAsDataURL(file);
        } else {
            alert('Please select a valid image file');
        }
    }

    function showPreview() {
        uploadArea.classList.add('hidden');
        previewSection.classList.remove('hidden');
        resultSection.classList.add('hidden');
    }

    function resetUI() {
        selectedFile = null;
        fileInput.value = '';
        previewImage.src = '';
        uploadArea.classList.remove('hidden');
        previewSection.classList.add('hidden');
        loadingSection.classList.add('hidden');
        resultSection.classList.add('hidden');
        if (riskLevelText) {
            riskLevelText.textContent = '';
            riskLevelText.className = 'risk-value';
        }
    }

    removeBtn.addEventListener('click', resetUI);
    resetBtn.addEventListener('click', resetUI);

    uploadBtn.addEventListener('click', async () => {
        if (!selectedFile) return;

    // Purpose: show loading state.
        previewSection.classList.add('hidden');
        loadingSection.classList.remove('hidden');

        const formData = new FormData();
        formData.append('file', selectedFile);

        try {
        // Purpose: call backend with a relative URL.
            const url = '/upload';

            const response = await fetch(url, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                throw new Error('Upload failed');
            }

            const data = await response.json();

            const riskLabel = parseRiskLevel(data.std_risk_level);
            if (riskLevelText) {
                riskLevelText.textContent = riskLabel.label;
                riskLevelText.className = `risk-value ${riskLabel.level}`;
            }

            const adviceText = data.professional_advice || data.analysis || '';
            if (window.showdown && typeof window.showdown.Converter === 'function') {
                const converter = new showdown.Converter();
                const html = converter.makeHtml(adviceText);
                resultText.innerHTML = html;
            } else {
                resultText.textContent = adviceText;
            }

            // Purpose: show analysis results.
            loadingSection.classList.add('hidden');
            resultSection.classList.remove('hidden');
        } catch (error) {
            console.error('Error:', error);
            alert('Upload failed, please try again');
            loadingSection.classList.add('hidden');
            previewSection.classList.remove('hidden');
        }
    });

    function parseRiskLevel(text) {
        const value = (text || '').trim();
        const normalized = value.toLowerCase();

        if (/(^|[\s:])a\b|high\s*risk/.test(normalized)) {
            return { label: 'A: high risk STD', level: 'high' };
        }
        if (/(^|[\s:])b\b|low\s*risk/.test(normalized)) {
            return { label: 'B: low risk STD', level: 'low' };
        }
        if (/(^|[\s:])c\b|health|other disease/.test(normalized)) {
            return { label: 'C: health or other disease', level: 'healthy' };
        }
        return { label: value || 'Unknown', level: '' };
    }
});
