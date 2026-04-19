document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('pptForm');
    const generateBtn = document.getElementById('generateBtn');
    const statusDiv = document.getElementById('status');
    const resultDiv = document.getElementById('result');
    const downloadLink = document.getElementById('downloadLink');

    form.addEventListener('submit', async function(e) {
        e.preventDefault();

        const query = document.getElementById('query').value.trim();
        const pdfFile = document.getElementById('pdf_file').files[0];

        if (!query && !pdfFile) {
            showStatus('请输入查询内容或上传PDF文件', 'error');
            return;
        }

        const formData = new FormData();
        if (query) formData.append('query', query);
        if (pdfFile) formData.append('pdf_file', pdfFile);

        formData.append('bg_color', document.getElementById('bg_color').value);
        formData.append('title_color', document.getElementById('title_color').value);
        formData.append('content_color', document.getElementById('content_color').value);

        generateBtn.disabled = true;
        showStatus('正在生成PPT，请稍候...', 'loading');
        resultDiv.classList.add('hidden');

        try {
            const response = await fetch('/generate', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (response.ok && data.success) {
                statusDiv.classList.add('hidden');
                downloadLink.href = data.download_url;
                resultDiv.classList.remove('hidden');
            } else {
                showStatus(data.error || '生成失败，请重试', 'error');
            }
        } catch (error) {
            showStatus('网络错误：' + error.message, 'error');
        } finally {
            generateBtn.disabled = false;
        }
    });

    function showStatus(message, type) {
        statusDiv.textContent = message;
        statusDiv.className = 'status ' + type;
    }
});
