const textarea = document.getElementById("news_text");
const counter = document.getElementById("char-count");
const clearButton = document.getElementById("clear-btn");

function updateCount() {
  if (textarea && counter) {
    const count = textarea.value.length;
    counter.textContent = `${count.toLocaleString()} ${count === 1 ? "character" : "characters"}`;
  }
}
if (textarea) {
  textarea.addEventListener("input", updateCount);
  updateCount();
}
if (clearButton && textarea) {
  clearButton.addEventListener("click", () => {
    textarea.value = "";
    updateCount();
    textarea.focus();
  });
}

