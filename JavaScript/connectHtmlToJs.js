document.getElementById("text").innerHTML = "Let's connect JS to HTML";
document.getElementById("time").innerHTML = "Date:" + Date();
const btn = document.getElementById("btn")
let c = 0;
let fs = 10;
btn.addEventListener("click", onClick);
function onClick() {
    const countEle = document.getElementById("count");
    c = c + 1;
    fs = fs + 1;
    countEle.innerHTML = c;
    countEle.style.fontSize = `${fs}px`;
    c % 2 == 0 ?
        countEle.style.color = "pink" : countEle.style.color = "blue";
}