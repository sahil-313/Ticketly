const ticketQuantity = document.getElementById('selected-tickets');
const ticketPrice = document.getElementById('ticket-price').dataset.price;
const totalPrice = document.getElementById('total-price');
const paymentMethodContainer = document.getElementById('payment-method-container');
const paymentMethodDropdown = document.getElementById('payment-method-dropdown');
const cardNumberContainer = document.getElementById('card-number-container');
const cvvContainer = document.getElementById('cvv-container');
const ticketPurchaseForm = document.getElementById('ticket-purchase-form');
const cardNumber = document.getElementById('card-number');
const cvv = document.getElementById('cvv');


ticketQuantity.addEventListener('input', function() {

    netPrice = ticketQuantity.value * ticketPrice;
    totalPrice.innerHTML = netPrice.toFixed(2);

    paymentMethodContainer.style.display = 'block';

});


paymentMethodDropdown.addEventListener('change', function() {
    if (paymentMethodDropdown.value === 'credit/debit card') {
        cardNumberContainer.style.display = 'block';
        cvvContainer.style.display = 'block';
    }
    else {
        cardNumberContainer.style.display = 'none';
        cvvContainer.style.display = 'none';
    }
});


ticketPurchaseForm.addEventListener('submit', async function(event) {
    event.preventDefault();

    const amount = ticketQuantity.value * ticketPrice;
    const paymentMethod = paymentMethodDropdown.value;
    const eventId = ticketPurchaseForm.dataset.eventid;

    try {
        if (paymentMethod === 'credit/debit card') {
            const response = await fetch('/card_payment', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    amount: amount,
                    quantity: ticketQuantity.value,
                    card_number: cardNumber.value,
                    cvv: cvv.value,
                    event_id: eventId
                })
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
        else if (paymentMethod === 'ticketly wallet') {
            const response = await fetch(`/event/${eventId}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    amount: amount,
                    quantity: ticketQuantity.value
                })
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
    }
    catch (error) {
        showToast('An error occured. Please try again later', 'error');
        console.error('Error:', error);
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
