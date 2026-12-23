---
layout: page
title: Challenges
permalink: /challenges/
---

Think you can solve these? Submit your flag or answer below!  
Remember it's CTF style😉

### Challenge 1: ASCII

105, 126, 108, 81, 108, 102, 107, 109, 117, 
99, 121, 117, 105, 101, 101, 102, 87

<form id="challenge-form" action="https://formspree.io/f/xnpvozny" method="POST" class="challenge-form">
  <label for="name">Your Name</label>
  <input type="text" id="name" name="name" placeholder="e.g., hacker123" required>

  <label for="challenge">Challenge Name</label>
  <select id="challenge" name="challenge">
    <option value="ASCII">ASCII</option>
  </select>

  <label for="answer">Your Answer</label>
  <input type="text" id="answer" name="answer" placeholder="Your flag" required>

  <button type="submit">Submit Answer</button>
  <div id="flag-status" class="flag-status"></div>
</form>

{::nomarkdown}
<script>
  const FLAG_HASHES = {
    "ASCII": [
      "1c2052730ef619697569c91c41972a02d2a5b3109a04057f38fbfca322a2b70c",
      "cb44c0d382d545c83a53f0ca2871b6e96a820cfe415191c19f2c6ff61b5b80ad",
      "74606f5d59b03bdf87fdbd68594e52976bcdf119d7225be90fed0b7fc9f956c3",
      "e8d7699a7b5f0562a45ef23902b2b294e6659279382d33d35f8a71d20fd27185"
    ]
  };

  async function sha256(message) {
    const msgBuffer = new TextEncoder().encode(message.trim());
    const hashBuffer = await crypto.subtle.digest("SHA-256", msgBuffer);
    const hashArray = Array.from(new Uint8Array(hashBuffer));
    return hashArray.map(b => b.toString(16).padStart(2, "0")).join("");
  }

  document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("challenge-form");
    if (!form) return;

    form.addEventListener("submit", async function(e) {
      e.preventDefault();
      const challenge = document.getElementById("challenge").value.trim();
      const answer = document.getElementById("answer").value;
      const statusBox = document.getElementById("flag-status");

      const userHash = await sha256(answer);
      const validHashes = FLAG_HASHES[challenge] || [];

      if (validHashes.includes(userHash)) {
        statusBox.textContent = "Correct flag! Logging your solve...";
        statusBox.className = "flag-status success";

        await fetch(form.action, {
          method: "POST",
          body: new FormData(form),
          headers: { "Accept": "application/json" }
        });

        statusBox.textContent = "Correct flag! Your solve has been recorded.";
      } else {
        statusBox.textContent = "Incorrect flag. Try again!";
        statusBox.className = "flag-status error";
      }
    });
  });
</script>
{:/nomarkdown}
