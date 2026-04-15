// Array of image URLs
const images = [
    "images/1.jpg",
    "images/3.jpg",
    "images/7.jpg",
    "images/19.jpg"
]

let currentIndex = 0;

function nextImage() {
    currentIndex = (currentIndex + 1) % images.length;
    document.getElementById("slider-image").src = images[currentIndex];
}

function prevImage() {
    currentIndex = (currentIndex - 1 + images.length) % images.length;
    document.getElementById("slider-image").src = images[currentIndex];
}