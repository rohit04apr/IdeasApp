# IdeasApp

## Setup:
- `python -m venv venv`
- `source venv/bin/activate`
- `pip install -r requirements.txt`
- `clone Repo & cd to it`
- `./manage.py runserver`

## Tech Stack: 
- `Django(python) & sqlite 3`

## 🧩 Core Requirements (must-have)

Your AI-built app must include these functional features:

  1. Idea Submission

      - Users can enter a new idea with:

        - Idea name/title

        - Description

        - Author name or email

      - Data should persist (DB, file, or equivalent).

2. Idea Voting

     - Each user can upvote an idea once.

     - They can remove their vote later if they change their mind.

     - The total votes must be displayed.

3. Idea Listing Page

     - Show all ideas with their name, description, author/contact, and vote count.

     - List should be sortable or ranked by votes.

4. Add / Edit / Delete

     - Authors can edit or delete their own ideas.

     - Updates should persist and reflect immediately.

5. Authentication (minimal)

     - At least a simple sign-in mechanism (name/email).

     - You can use cookies, mock users, or real auth — just enough to distinguish one user’s actions from another.

6. Working UI

     - A clean web interface where users can submit, browse, and vote.

     - It should run locally (or hosted) as a working app.
