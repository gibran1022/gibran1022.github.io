---
layout: page
title: Challenges
permalink: /challenges/
---

Think you can solve these? Submit your flag or answer below!

### Challenge 1: ASCII

```text
105, 126, 108, 81, 108, 102, 107, 109, 117,
99, 121, 117, 105, 101, 101, 102, 87
```

<details class="challenge-box" markdown="1">
<summary>Challenge 2 — Reverse Engineering (IRENE!)</summary>
<div class="challenge-box-content" markdown="1">

### Challenge 2: 3 Layers Encryption (IRENE!)

The provided C source code only reveals the third encryption layer. The remaining encryption logic is hidden within the reference source.

**Your mission:** Reverse-engineer the encryption process, identify all three layers and obtain XOR Key Layer 2, and recover the original flag.

**Objective:** Submit the recovered `CTF{}` flag using the submission form below.

### Concepts Used

| Concept | Category |
|---|---|
| XOR encryption 🔐 | Cryptography |
| Hexadecimal encoding 🔣 | Data Encoding |
| Changing XOR key 🔑 | Symmetric Encryption |
| Password condition ⚙️ | Reverse Engineering |
| Program analysis 🔢 | Binary Analysis |

### Challenge Source Code

```c
#include <stdio.h>
#include <string.h>

int main() {
    unsigned char F[] = {
        0x0a, 0x07, 0x0d, 0x30, 0x03, 0x7b, 0x05, 0x1f,
        0x08, 0x15, 0x2c, 0x7b, 0x2b, 0x00, 0x25, 0x1b,
        0x19, 0x41, 0x20, 0xc2
    };
    char input[32];

    printf("Enter password: ");
    if (scanf("%31s", input) != 1) {
        return 1;
    }

    if (strcmp(input, "A") == 0) {
        printf("Access granted!\n");
        printf("Encrypted payload: ");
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

Below is the full encryption logic, with all three steps combined into one script.

<details markdown="1">
<summary>📄 View encryption reference (C source)</summary>

```c
#include <stdio.h>
#include <string.h>

int main() {
    unsigned char F[] = { // EMPTY ON PURPOSE };
    unsigned char key[] = "";
    int length = sizeof(F);
    int keyLength = strlen((char *)key);

    printf("Encrypted payload [L3]:\n");
    for (int i = 0; i < length; i++) {
        unsigned char layer1 = F[i] + i;
        unsigned char layer2 = layer1 ^ key[i % keyLength];
        unsigned char layer3 = layer2 ^ (0x5A + i * 3);
        printf("%02X", layer3);
        if (i % 4 == 3) printf("-");
    }
    printf("\n");
    printf("Integrity check: UNKNOWN\n");
    return 0;
}
```

</details>

</div>
</details>

---

### Submit Your Flag

{::nomarkdown}
<form id="challenge-form" action="https://formspree.io" method="POST" class="challenge-form">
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
{:/nomarkdown}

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
