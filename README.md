# L.H. Learning Portfolio — CIS 211 Project #1

This Streamlit application is a student learning portfolio and fictional campus-event budget estimator. It is presented under the public alias **L.H.** and does not publish private contact information.

## Pages
- **Home:** introduces the portfolio, lists developing skills using a Python loop, and displays a profile dictionary.
- **Coursework:** summarizes the Student Wellness Club (Lab 4) and Bright Bakery (Lab 5) projects.
- **Event Planner:** estimates refreshment and room costs using the fixed classroom rates. At 50 or more attendees, refreshments receive a 10% discount. The room fee is never discounted.

## Run locally or in GitHub Codespaces
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Run the supplied calculation tests with:
```sh
python -m unittest -v test_planner.py
```

## Important limits
All prices are fictional classroom examples. The application does not book an event, process payments, authenticate visitors, add tax or other fees, or save visitor records. It does not require an AI API key or paid AI service to run.

## Development assistance
The project code was developed with AI assistance and reviewed against the instructor-provided `PROJECT_SPEC.md` and `test_planner.py`. The supplied test and specification files remain unchanged. The student must independently perform and document the manual app checks and publication steps.

## Deployment
Live Streamlit Community Cloud URL: **To be added after deployment.**
