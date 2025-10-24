const balloons = document.querySelectorAll('.balloon');

balloons.forEach(balloon => {
    balloon.addEventListener('click', () => {
        balloon.style.backgroundColor = '#' + Math.floor(Math.random()*16777215).toString(16);
    });
});