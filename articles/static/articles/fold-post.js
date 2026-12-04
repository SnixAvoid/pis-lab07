const buttons = document.querySelectorAll(".fold-button");

for (const button of buttons) {
    button.addEventListener("click", function () {
        const post = button.closest(".one-post");
        const folded = post.classList.toggle("folded");
        button.textContent = folded ? "Развернуть" : "Свернуть";
        button.setAttribute("aria-expanded", String(!folded));
    });
}
