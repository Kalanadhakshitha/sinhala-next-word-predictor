# Sinhala Next-Word Predictor

මේ Project එකේදි Sinhala භාෂාව සඳහා Next-Word Prediction System එකක් නිර්මාණය කර ඇත. මෙහිදී N-gram (Trigram) සංකල්පය සහ CustomTkinter GUI එක භාවිතා කර ඇත.

## Features

- **Trigram & Bigram Fallback Logic:** Prediction Accuracy වැඩි කිරීමට Trigram Logic
- **Optimized Performance:** Model Persistence (Pickle) භාවිතා කර, Data Load කරන වේගය වැඩි කර ඇත.
- **CustomTkinter GUI:** ලස්සන, Modern Dark/Light Mode Interface එකක් ඇත.
- **Data Cleaning:** ඉංග්‍රීසි අකුරු, ඉලක්කම් සහ අනවශ්‍ය symbols ඉවත් කර Model එක Train කරයි.

## Setup සහ Run කරන විදිය

1.  **Dependencies Install කරන්න:**
    pip install customtkinter
2.  **Data සකස් කිරීම:**
    `sinhala_corpus.txt` නමින් File එකක් සාදා, ඔබගේ සිංහල Text Data ඒ තුළට දමන්න.
3.  **Run කිරීම:**
    python predictor.py

> **Note:** `sinhala_model.pkl` File එක Delete කළ විට, Code එක Model එක අලුතින් Train කරනු ඇත.

## Model Data

- **Training Algorithm:** N-gram (Trigram and Bigram Fallback)
