# PCEP Practice Exams

Eight original practice exams for the Python Institute PCEP certification.
Each exam has 35 questions, answer keys, and written solutions.

Hoodtronics LLC — Indianapolis, IN

## Open the app

**Online:** https://trueverbals4.github.io/PCEP_Practice_Exam_1_n_2/

**Offline:**

1. Download or clone this folder.
2. Double-click `index.html`. It runs in any modern browser.
3. No install, server, or internet connection is needed.

## What you get

- Eight exams of 35 questions each, split across the four PCEP blocks.
- Exam mode with an optional 45-minute timer. The pass mark is 70%.
- Practice mode that checks each answer and shows the solution at once.
- A flag tool, a question map, and a review of every missed question.
- Save and exit, then resume later in the same browser.
- Score history for recent attempts, kept in your browser only.
- A printable answer key for each exam.

## Answer keys

- In the app, open an exam card and choose "Answer key".
- As files, see `docs/answer-key-exam-a.md` through `docs/answer-key-exam-h.md`.
- Each answer key links to Edube for more practice: https://edube.org/

## Study more

- Edube hosts Python Institute courses and practice tests: https://edube.org/
- Use these exams as extra practice alongside the Python Institute material.

## Folder layout

- `index.html` is the app page.
- `css/style.css` holds the styles, including dark mode and print rules.
- `js/app.js` holds the app logic.
- `js/exams-data.js` holds the generated questions. Do not edit it by hand.
- `scripts/build_exams.py` holds Exams A and B and the build script.
- `scripts/more_exams.py` holds the questions for Exams C and D.
- `scripts/exams_e_f.py` holds the questions for Exams E and F.
- `scripts/exams_g_h.py` holds the questions for Exams G and H.
- `docs/` holds the generated answer keys.

## Rebuild after editing questions

Edit the questions in `scripts/build_exams.py`, then run:

    python3 scripts/build_exams.py

The script runs every code sample and checks each answer against real output.
It also rejects any sentence longer than 22 words.
It then rewrites `js/exams-data.js` and the files in `docs/`.

## How the exams are made

- Each exam has 35 questions across four blocks.
- The split is 6 on Fundamentals, 10 on Control Flow, 9 on Data Collections, and 10 on Functions and Exceptions.
- The four blocks match the public PCEP-30-0x exam outline from the Python Institute.
- The style follows the Python Institute practice tests: predict the output, spot the exception, or pick the valid code.
- The topics were modeled on those practice tests and the public exam outline.
- Every question is original. No question text is copied from the Python Institute.
- The build script runs each code sample, so every answer matches real Python output.

## License

Released under the MIT License. See `LICENSE`.

## Disclaimer

This is unofficial practice material written by Hoodtronics LLC.
It is not affiliated with or endorsed by the Python Institute.
Real exam content and scoring rules may differ.

For more on the official exam and preparation, visit the Python Institute at https://pythoninstitute.org/
