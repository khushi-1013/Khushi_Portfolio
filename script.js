// Welcome message
console.log("Welcome to Khushi Patidar's Portfolio!");

// Smooth navigation
document.querySelectorAll('nav a').forEach(link => {
    link.addEventListener('click', function() {
        console.log("Navigation clicked:", this.textContent);
    });
});

// Welcome alert
window.addEventListener('load', function() {
    console.log("Portfolio website loaded successfully!");
});