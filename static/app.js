function showTab(id) {
    document.querySelectorAll('.tab').forEach(tab => tab.classList.remove('active'));
    document.querySelectorAll('.nav button').forEach(btn => btn.classList.remove('active'));

    document.getElementById(id).classList.add('active');
    document.getElementById('btn-' + id).classList.add('active');
}

function toggleTheme() {
    document.body.classList.toggle('dark');
}
