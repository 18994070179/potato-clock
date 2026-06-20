const hourHand = document.getElementById('hour-hand');
const minuteHand = document.getElementById('minute-hand');
const secondHand = document.getElementById('second-hand');
const digitalClock = document.getElementById('digital-clock');

function pad(num) {
  return num.toString().padStart(2, '0');
}

function updateClock() {
  const now = new Date();
  const hours = now.getHours();
  const minutes = now.getMinutes();
  const seconds = now.getSeconds();

  const hoursForClock = hours % 12;
  const hourDeg = hoursForClock * 30 + minutes * 0.5 + seconds * (0.5 / 60);
  const minuteDeg = minutes * 6 + seconds * 0.1;
  const secondDeg = seconds * 6;

  hourHand.style.transform = `translateX(-50%) rotate(${hourDeg}deg)`;
  minuteHand.style.transform = `translateX(-50%) rotate(${minuteDeg}deg)`;
  secondHand.style.transform = `translateX(-50%) rotate(${secondDeg}deg)`;

  digitalClock.textContent = `${pad(hours)}:${pad(minutes)}:${pad(seconds)}`;
}

updateClock();
setInterval(updateClock, 1000);
