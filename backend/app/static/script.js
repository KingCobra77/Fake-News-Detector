const form = document.getElementById('detectForm');
const textArea = document.getElementById('text');
const submitBtn = document.getElementById('submitBtn');
const clearBtn = document.getElementById('clearBtn');
const loading = document.getElementById('loading');
const resultContainer = document.getElementById('resultContainer');

form.addEventListener('submit', function(e) {
    loading.classList.add('show');
    submitBtn.disabled = true;
    resultContainer.classList.remove('show');
});

clearBtn.addEventListener('click', function() {
    textArea.value = '';
    resultContainer.classList.remove('show');
    textArea.focus();
});

window.addEventListener('load', function() {
    if (textArea.value === '') {
        textArea.focus();
    }
});

