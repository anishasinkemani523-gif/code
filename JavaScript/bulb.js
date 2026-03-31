const bulb = document.getElementById("bulb")
const on = document.getElementById("on")
const s = document.getElementById("switch")
on.addEventListener("click", onClick)
s.addEventListener("click", onClick)
function onClick(){
    s.innerHTML = "switch(on)"
    bulb.src = "on.jpg";
    on.style.cursor="pointer";
    on.style.display="inline";
    on.style.backgroundColor="Lightgray";
}
const off=document.getElementById("off")
off.addEventListener("click", offCLick);
function offClick(){
    bulb.src="off.jpg";
    off.style.cursor="pointer";
    off.style.display="inline";
    off.style.backgroundColor="Lightgray";
}