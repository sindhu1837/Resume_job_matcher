# 🎯 Resume Job Matcher

Upload a resume (PDF or text), paste a job description, and see how well they match. The app finds the skills in both and shows the skills you have, the skills you still need to learn, and a match score.

**Live demo:** https://resumejobmatcher-nxevphywmsjtuccjhffpxi.streamlit.app

![App screenshot](screenshot.png)

## Features
- Whole-word skill matching, so "java" does not match "javascript"
- Multi-word skills such as "machine learning" and "power bi"
- Synonyms and variations: ML = machine learning, PowerBI = power bi
- PDF and text resume upload, with clear messages when a file can't be read
- Results dashboard: matched skills, skills to learn, extra skills in the resume, and a bar chart
- Match score with a progress bar
- Reset button and a downloadable text report
- Dark theme with an animated particle background

## Tech stack
Python, Streamlit, pypdf, pandas, Git and GitHub, Streamlit Community Cloud

## How it works
1. **Clean the text:** punctuation is replaced with spaces and synonyms are replaced with their full names.
2. **Find skills:** the text is searched for each skill listed in `skills.txt`, matching whole words only.
3. **Compare:** the resume's skills are compared with the job's skills to get the matched skills, the missing skills, and the score (matched skills ÷ skills the job asks for × 100).

## Project structure
- `app.py`: the Streamlit app and the matching logic
- `skills.txt`: the list of skills the app knows (one per line)
- `requirements.txt`: the libraries the app needs
- `.streamlit/config.toml`: the colour theme

## Run it locally
1. Clone this repository.
2. Install the libraries: `pip install -r requirements.txt`
3. Start the app: `streamlit run app.py`

To add a skill, add it to `skills.txt` on its own line, in lowercase. To add a synonym, add it to the `synonyms` dictionary in `app.py`.

## Limitations
- It only finds skills that are listed in `skills.txt`.
- It matches keywords and does not understand meaning, so it can't tell that two different phrases mean the same thing unless they are in the synonyms list.
- Scanned PDFs (images of a page) can't be read, because they have no text.

## What I learned
I built this project step by step, starting with a terminal version that compared two lists and ending with a deployed web app. I learned how to use lists, loops, dictionaries and functions, how to read files, and how to clean text with `split`, `strip` and `replace`. Most of what I learned came from debugging: fixing matches inside longer words, punctuation that blocked matches, and the order my code had to run in. I also learned how to use Git and GitHub, set up a virtual environment, build a Streamlit app, and deploy it online.

## Future improvements
- Learning suggestions for each missing skill
- Semantic matching instead of only keywords
- Unit tests for the matching function
- Scanned-PDF support