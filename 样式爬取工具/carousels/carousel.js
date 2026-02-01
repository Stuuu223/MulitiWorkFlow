
// 轮播图功能
let currentSlide = 0;
const slides = document.querySelectorAll('.carousel-item');
const indicators = document.querySelectorAll('.indicator');
let autoPlayInterval;

function showSlide(index) {
    const inner = document.querySelector('.carousel-inner');
    inner.style.transform = `translateX(-${index * 100}%)`;
    
    indicators.forEach((ind, i) => {
        ind.classList.toggle('active', i === index);
    });
    
    currentSlide = index;
}

function nextSlide() {
    currentSlide = (currentSlide + 1) % slides.length;
    showSlide(currentSlide);
}

function prevSlide() {
    currentSlide = (currentSlide - 1 + slides.length) % slides.length;
    showSlide(currentSlide);
}

function startAutoPlay() {
    autoPlayInterval = setInterval(nextSlide, 5000);
}

function stopAutoPlay() {
    clearInterval(autoPlayInterval);
}

// 事件监听
document.querySelector('.carousel-control.next').addEventListener('click', () => {
    nextSlide();
    stopAutoPlay();
    startAutoPlay();
});

document.querySelector('.carousel-control.prev').addEventListener('click', () => {
    prevSlide();
    stopAutoPlay();
    startAutoPlay();
});

indicators.forEach((ind, index) => {
    ind.addEventListener('click', () => {
        showSlide(index);
        stopAutoPlay();
        startAutoPlay();
    });
});

// 鼠标悬停暂停自动播放
const carousel = document.querySelector('.carousel');
carousel.addEventListener('mouseenter', stopAutoPlay);
carousel.addEventListener('mouseleave', startAutoPlay);

// 启动自动播放
startAutoPlay();
