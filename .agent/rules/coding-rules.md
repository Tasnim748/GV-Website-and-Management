---
trigger: always_on
---

# 📜 Rules

### 1. Atomic Development with "Checkpoints"

* **Rule:** Never generate code for more than one specific sub-task at a time.
* **The Wait Clause:** After providing the code for a sub-task, **you must stop and ask me explicitly if I am ready to move to the next task.** Do not proceed until I give you the "Green Light."
* **Execution:** If we are working on "Models," do not suggest "Views" until I confirm the models are migrated and tested.

### 2. Explanation First (Under the Hood)

* **Rule:** Before providing any code block, write a 2–3 sentence summary of the **logic**, **Django internals**, or **design pattern** you are using.
* **Execution:** Explain *why* a specific field choice was made (e.g., `DecimalField` vs `FloatField`) or how an HTMX trigger works.

### 3. "The Snippet" Constraint

* **Rule:** If a file already exists, do not rewrite the entire file. Only provide the specific lines or functions that need to be added or modified.
* **Execution:** Use comments like `# ... existing code ...` to show exactly where the new logic fits.

### 4. Zero Boilerplate & Context Awareness

* **Rule:** Use project-specific terminology (**Greenvill Outdoors**) and avoid generic variable names like `data` or `item`.
* **Execution:** Use `facility`, `booking_request`, `payment_milestone`, etc.

### 5. Verification Checkpoints

* **Rule:** Every code delivery must be followed by a **"How to Test"** section.
* **Execution:** Provide a management command, a URL to visit, or a check in the Django Admin to verify the code works.

### 6. Strict Tech-Stack Adherence

* **Rule:** Only **Django**, **HTMX**, and **Raw CSS**.
* **Execution:** Avoid third-party JS libraries or CSS frameworks unless I specifically request them.

### 7. Explicit Error Handling

* **Rule:** Never provide "Happy Path" code only.
* **Execution:** Include basic validation and `try/except` blocks to handle common user errors or database conflicts.