document.addEventListener('DOMContentLoaded', function() {
    const scroller = document.querySelector('.image-scroller');
    const images = scroller.querySelectorAll('img');
    const prevBtn = document.querySelector('.scroll-btn.prev');
    const nextBtn = document.querySelector('.scroll-btn.next');
    let currentIndex = 0;

    function scrollToImage(index) {
        if (index < 0) index = images.length - 1;
        if (index >= images.length) index = 0;
        scroller.style.transform = `translateX(-${index * 100}%)`;
        currentIndex = index;
    }

    prevBtn.addEventListener('click', () => scrollToImage(currentIndex - 1));
    nextBtn.addEventListener('click', () => scrollToImage(currentIndex + 1));
});