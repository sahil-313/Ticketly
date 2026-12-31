document.getElementById('login-form').addEventListener('submit', async function(event) {
    event.preventDefault();

    const username = document.getElementById('username');
    const password = document.getElementById('password');

    if(!username.value || !password.value) {
        showToast('Username and password fields are mandatory', 'error');
        return;
    }

    const formData = new FormData(this);
    try {
        const response = await fetch(this.action, {
            method: 'POST',
            body: formData,
            headers: {
                'Accept': 'application/json'
            }
        });

        if (response.ok) {
            const data = await response.json();
            showToast('Logged In', 'success');
            setTimeout(() => {
                window.location.href = data.login_page_url;
            }, 600);
        }
        else {
            const errorData = await response.json();
            showToast(errorData.error, 'error');
        }
    }
    catch(error) {
        showToast(error.message, 'error');
    }
});


function showToast(message, type) {
    const toast = document.createElement('div');
    toast.className = 'toast ' + type;
    toast.innerText = message;

    document.body.appendChild(toast);

    setTimeout(() => {
        toast.classList.add('show');
    }, 100);

    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => {
            document.body.removeChild(toast);
        }, 500);
    }, 3000);
}
