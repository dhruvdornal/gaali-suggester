# Hinglish Gaali Suggester

Made this just for fun and learning purposes - a hobby NLP project to understand how transfer learning and fine-tuning actually work, using something silly and personal (Hinglish swear-word) instead of a boring textbook dataset.

## What this is

Started out as "can I build a next-word predictor for gaali" and evolved as I learned more.

**Fine-tuned distilbert classifier + lookup** - classifier detects offensive/angry tone in typed text (trained on a labeled Hinglish hate-speech dataset). If offensive tone detected, or the last typed word matches a known gaali, it suggests a combo picked from my curated `hindi_top_150_swear_words.csv` list (plain lookup/random pick, no generation involved). Much simpler and more reliable than the generative approach.

## What was learned from this

- How transfer learning works (using a pretrained model instead of training from scratch)
- Difference between classifiers and generative models, and when to pick one over the other
- Why raw word-lists aren't "training data" - you need real sentences for grammar/context
- Data augmentation basics (template-based synthetic data)
- Basic HuggingFace `Trainer`/`Dataset` workflow

## Files needed to run this

- `gaali_suggester.ipynb` - notebook for the final working approach (fine-tunes distilbert on hate-speech dataset for offensive/angry detection).
- `combined_hate_speech_dataset.csv` - labeled dataset used to train the classifier.
- `combined_hate_speech_dataset_clean` - you can use this cleaned csv to fine-tune (if you are lazy to run the `clean_dataset.py` script to clean the original dataset)
- `hindi_top_150_swear_words.csv` - my curated gaali word/combo list (roman + devnagari), used for the final lookup-based suggestion step.

Run notebooks top to bottom in Google Colab.

## Disclaimer

Obviously NSFW / offensive content involved (it's a gaali generator, what did you expect). Built purely for personal learning and fun with friends - not intended for production or public use.
