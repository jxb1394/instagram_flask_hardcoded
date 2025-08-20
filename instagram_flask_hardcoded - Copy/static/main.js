// Dark mode toggle
document.getElementById("darkModeToggle").addEventListener("click", () => {
    document.body.classList.toggle("dark");
    const isDark = document.body.classList.contains("dark");
    document.getElementById("darkModeToggle").textContent = isDark ? "☀️" : "🌙";
});

// Like button alert
document.querySelectorAll(".like-btn").forEach(btn => {
    btn.addEventListener("click", () => {
        alert("You liked this post! ❤️");
    });
});

// Comment button alert
document.querySelectorAll(".comment-btn").forEach(btn => {
    btn.addEventListener("click", () => {
        alert("Comment feature coming soon! 💬");
    });
});