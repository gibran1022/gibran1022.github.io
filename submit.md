---
layout: page
title: Submit Your Flag
permalink: /submit/
---

### Submit Your Flag
Hi! This is where you submit you'r CTF Flags.

{::nomarkdown}
<form id="challenge-form" action="https://formspree.io/f/xnpvozny" method="POST" class="challenge-form">
  <label for="name">Your Name</label>
  <input type="text" id="name" name="name" placeholder="e.g., hacker123" required>

  <label for="challenge">Challenge Name</label>
  <select id="challenge" name="challenge">
    <option value="ASCII">Challenge 1: ASCII</option>
    <option value="Multiple layer encryption">Challenge 2: 3 Layer Encryption</option>
  </select>

  <label for="answer">Your Answer</label>
  <input type="text" id="answer" name="answer" placeholder="Your flag" required>

  <button type="submit">Submit Answer</button>
  <div id="flag-status" class="flag-status"></div>
</form>


<script>

const FLAG_HASHES = {
  "ASCII": [
    "1c2052730ef619697569c91c41972a02d2a5b3109a04057f7f38fbfca322a2b70c"
  ],
  "Multiple layer encryption": [
    "6916de7f7a44e3114bcd35ad2b03c047e1409221e7ec1231b556ea6a8ec5c841"
  ]
};

async function sha256(message) {
  const msgBuffer = new TextEncoder().encode(message.trim());
  const hashBuffer = await crypto.subtle.digest("SHA-256", msgBuffer);

  return Array.from(new Uint8Array(hashBuffer))
    .map(b => b.toString(16).padStart(2, "0"))
    .join("");
}

document.addEventListener("DOMContentLoaded", () => {

  const form = document.getElementById("challenge-form");

  if (!form) return;

  const button = form.querySelector('button[type="submit"]');
  const statusBox = document.getElementById("flag-status");

  form.addEventListener("submit", async function(e) {

    e.preventDefault();

    if (button.disabled) return;

    button.disabled = true;

    try {

      const challenge = document.getElementById("challenge").value.trim();
      const answer = document.getElementById("answer").value;

      const userHash = await sha256(answer);
      const validHashes = FLAG_HASHES[challenge] || [];

      const isCorrect = validHashes.includes(userHash);

      if (!isCorrect) {

        statusBox.textContent = "Incorrect flag. Try again!";
        statusBox.className = "flag-status error";

        return;
      }

      statusBox.textContent = "Correct flag! Logging your solve...";
      statusBox.className = "flag-status success";

      const formData = new FormData(form);
      formData.append("status", "SOLVED");

      const response = await fetch(form.action, {
        method: "POST",
        body: formData,
        headers: {
          "Accept": "application/json"
        }
      });

      if (!response.ok) {
        throw new Error("Formspree submission failed.");
      }

      statusBox.textContent = "Correct flag! Your solve has been recorded.";
      statusBox.className = "flag-status success";

      form.reset();

    } catch (err) {

      console.error(err);

      statusBox.textContent = "Something went wrong. Please try again.";
      statusBox.className = "flag-status error";

    } finally {

      button.disabled = false;

    }

  });

});

</script>
{:/nomarkdown}

if i put this entire code in a separte md file for people to submit will it work?
