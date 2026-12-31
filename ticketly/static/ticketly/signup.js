document.getElementById('signup-form').addEventListener('submit', async function(event) {
    event.preventDefault();

    const username = document.getElementById('username');
    const email = document.getElementById('email');
    const password = document.getElementById('password');
    const confirmation = document.getElementById('confirmation');

    if(!username.value || !email.value || !password.value || !confirmation.value) {
        showToast('All fields are mandatory. Please fill them', 'error');
        return;
    }

    if(password.value !== confirmation.value) {
        showToast('Passwords do not match. Passwords must match', 'error');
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
            showToast('Account created', 'success');
            setTimeout(() => {
                window.location.href = data.redirect_url;
            }, 1500);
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
