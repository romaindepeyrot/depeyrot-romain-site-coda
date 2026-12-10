const bouton = document.querySelector("#theme");
bouton.addEventListener("click", () => document.body.classList.toggle("dark"));

const burger = document.querySelector("#burger");
const menu = document.querySelector("#menu");
burger.addEventListener("click", () => menu.classList.toggle("ouverte"));
