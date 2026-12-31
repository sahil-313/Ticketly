document.getElementById('event-type').addEventListener('change', function() {
    var eventType = this.value;
    var physicalField = document.getElementById('physical-location-field');
    var onlineField = document.getElementById('online-details-field');

    if (eventType === 'physical') {
        physicalField.style.display = '';
        onlineField.style.display = 'none';
    }
    else if (eventType === 'online') {
        physicalField.style.display = 'none';
        onlineField.style.display = '';
    }
});


document.getElementById('thumbnail').addEventListener('change', function() {
    var file = this.files[0];
    var thumbnailName = document.getElementById('thumbnail-name');
    if (file) {
        thumbnailName.textContent = file.name;
    }
    else {
        thumbnailName.textContent = 'No image chosen';
    }
});


document.getElementById('create-event-form').addEventListener('submit', async function(event) {
    event.preventDefault();

    const formData = new FormData(this);
    try {
        const response = await fetch(this.action, {
            method: 'POST',
            body: formData,
        });

        if (response.ok) {
            const data = await response.json();
            showToast('Event created', 'success');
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
