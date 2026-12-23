lucide.createIcons();

function copyText(text, btn) {
    navigator.clipboard.writeText(text).then(() => {
        const original = btn.textContent.trim();
        btn.textContent = 'Copied!';
        setTimeout(() => {
            btn.textContent = original;
        }, 1500);
    });
}