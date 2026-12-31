const editProfileButton = document.getElementById('edit-profile-btn');
const profileEditor = document.getElementById('profile-editor');
const profilePic = document.getElementById('profile-pic-upload');
const profilePicName = document.getElementById('profile-pic-name');
const editProfileForm = document.getElementById('edit-profile-form');
const myEventsTab = document.getElementById('my-events-tab');
const myTicketsTab = document.getElementById('my-tickets-tab');
const myEvents = document.getElementById('my-events');
const myTickets = document.getElementById('my-tickets');


editProfileButton.addEventListener('click', function() {
    if (profileEditor.style.display === 'none') {
        profileEditor.style.display = 'block';
    }
    else {
        profileEditor.style.display = 'none';
    }
});


profilePic.addEventListener('change', function() {
    const file = this.files[0];
    if (file) {
        profilePicName.textContent = file.name;
    }
    else {
        profilePicName.textContent = 'No image chosen';
    }
});


editProfileForm.addEventListener('submit', async function(event) {
    event.preventDefault();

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
            showToast(data.message, 'success');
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


myEventsTab.addEventListener('click', function() {
    myEventsTab.classList.add('is-active');
    myTicketsTab.classList.remove('is-active');
    myEvents.classList.remove('is-hidden');
    myTickets.classList.add('is-hidden');
});
myTicketsTab.addEventListener('click', function() {
    myEventsTab.classList.remove('is-active');
    myTicketsTab.classList.add('is-active');
    myEvents.classList.add('is-hidden');
    myTickets.classList.remove('is-hidden');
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
