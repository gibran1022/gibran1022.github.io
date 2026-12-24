---
layout: page
title: Challenges
permalink: /challenges/
---

Think you can solve these? Submit your flag or answer below!  
Remember it's CTF style😉

### Challenge 1: ASCII

```text
105, 126, 108, 81, 108, 102, 107, 109, 117, 
99, 121, 117, 105, 101, 101, 102, 87
```

<details class="challenge-box">
  <summary>Challenge 2: Multiple layer encryption (Click to view code)</summary>
  <div class="challenge-box-content" markdown="1">

Analyze the C source code below to recover the hidden flag:

```c
#include <stdio.h>
#include <string.h>

int main() {

    unsigned char F[] = {
        0x0a, 0x07, 0x0d, 0x30, 0x03, 0x7b,
        0x05, 0x1f, 0x08, 0x15, 0x2c, 0x7b,
        0x2b, 0x00, 0x25, 0x1b, 0x19, 0x41,
        0x20, 0xc2
    };

    char input[32];
    //IRENE!
    printf("Enter password: ");

    if (scanf("%31s", input) != 1) {
        return 1;
    }

    if (strcmp(input, "") == 0) {

        printf("Access granted!\n");
        printf("Encrypted payload [L2]: ");

        for (int i = 0; i < sizeof(F); i++) {
            unsigned char encoded = F[i] ^ (0x5A + i * 3);

            printf("%02X", encoded);

            if (i % 4 == 3) {
                printf("-");
            }
        }

        printf("\n");
        printf("Integrity check: UNKNOWN\n");
    } else {
        printf("Access denied.\n");
    }

    return 0;
}
```

  </div>
</details>

<form id="challenge-form" action="https://formspree.io" method="POST" class="challenge-form">
  <label for="name">Your Name</label>
  <input type="text" id="name" name="name" placeholder="e.g., hacker123" required>

  <label for="challenge">Challenge Name</label>
  <select id="challenge" name="challenge">
    <option value="ASCII">Challenge 1: ASCII</option>
    <option value="Multiple layer encryption">Challenge 2: Multiple layer encryption</option>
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
    ],
    "Multiple layer encryption": [
      "b99878e91068a73d7c3f991878570e1a86259899d62297791b819741f6c78137",
      "45d72d6e5210c8480523c979873d058601b2c79a41686741e773e154c19a473a"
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
      const isCorrect = validHashes.includes(userHash);

      if (isCorrect) {
        statusBox.textContent = "Correct flag! Logging your solve...";
        statusBox.className = "flag-status success";
      } else {
        statusBox.textContent = "Incorrect flag. Try again!";
        statusBox.className = "flag-status error";
      }

      const formData = new FormData(form);
      formData.append("status", isCorrect ? "SOLVED" : "WRONG");

      try {
        await fetch(form.action, {
          method: "POST",
          body: formData,
          headers: { "Accept": "application/json" }
        });

        if (isCorrect) {
          statusBox.textContent = "Correct flag! Your solve has been recorded.";
          form.reset();
        }
      } catch (err) {
        console.error("Formspree error:", err);
      }
    });
  });
</script>
{:/nomarkdown}
