const archive = document.querySelector(".archive");

archive?.addEventListener("click", (event) => {
    const button = event.target.closest(".fold-button");
    if (!button) return;
    const article = button.closest(".one-post");
    const folded = article.classList.toggle("folded");
    button.textContent = folded ? "Развернуть" : "Свернуть";
    button.setAttribute("aria-expanded", String(!folded));
});
