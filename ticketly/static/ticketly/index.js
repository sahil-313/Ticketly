let slides = carousel.querySelectorAll('.carousel-item');
let currentIndex = 0;


function showSlide(index) {
    slides.forEach((slide, i) => {
        slide.classList.remove('active');
        if (i === index) {
            slide.classList.add('active');
        }
    });
}


function nextSlide() {
    slides[currentIndex].classList.remove('active');
    currentIndex = (currentIndex + 1) % slides.length;
    slides[currentIndex].classList.add('active');
}


function prevSlide() {
    slides[currentIndex].classList.remove('active');
    currentIndex = (currentIndex - 1 + slides.length) % slides.length;
    slides[currentIndex].classList.add('active');
}


setInterval(nextSlide, 5000);
showSlide(currentIndex);


window.nextSlide = nextSlide;
window.prevSlide = prevSlide;


const $navbarBurgers = Array.prototype.slice.call(document.querySelectorAll('.navbar-burger'), 0);
if ($navbarBurgers.length > 0) {
    $navbarBurgers.forEach(el => {
        el.addEventListener('click', () => {
            const target = el.dataset.target;
            const $target = document.getElementById(target);
            el.classList.toggle('is-active');
            $target.classList.toggle('is-active');

            if (el.classList.contains('is-active')) {
                document.getElementById('menu-profile-pic').style.display = 'none';
                document.getElementById('username').style.display = 'none'
            }
            else {
                document.getElementById('menu-profile-pic').style.display = '';
                document.getElementById('username').style.display = '';
            }
        });
    });
}


const searchInput = document.getElementById('search');
const searchResults = document.getElementById('search-results');
const searchForm = document.getElementById('search-form');

searchInput.addEventListener('input', async function() {
    const query = this.value;

    if (query.length > 0) {
        const response = await fetch(`/search-events/?q=${query}`);
        const results = await response.json();

        if (results.length > 0) {
            searchResults.innerHTML = results.map(result => `
                <div class="search-result-item" data-id="${result.id}">
                    <a href="/event/${result.id}">${result.title} - ${result.date}</a>
                </div>
            `).join('');
            searchResults.style.display = 'block';
        }
        else {
            searchResults.innerHTML = '<div class="search-result-item">No results found</div>';
            searchResults.style.display = 'block';
        }
    }
    else {
        searchResults.style.display = 'none';
    }
});


document.addEventListener('click', function(evevnt) {
    if (!searchForm.contains(event.target)) {
        searchResults.style.display = 'none';
    }
});
