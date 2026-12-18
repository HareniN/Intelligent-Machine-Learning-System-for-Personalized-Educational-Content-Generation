// Live assessment timer updating hidden time_taken field in seconds
document.addEventListener("DOMContentLoaded", () => {
  const timerBadge = document.getElementById("assessment-timer");
  const timeInput = document.getElementById("time-taken-input");
  if (timerBadge && timeInput) {
    const startTime = Date.now();
    const updateTimer = () => {
      const elapsedSec = ((Date.now() - startTime) / 1000).toFixed(1);
      timerBadge.textContent = `${Math.floor(elapsedSec)}s`;
      timeInput.value = elapsedSec;
    };
    setInterval(updateTimer, 500);
    const form = document.getElementById("assessment-form");
    if (form) {
      form.addEventListener("submit", updateTimer);
    }
  }
});
