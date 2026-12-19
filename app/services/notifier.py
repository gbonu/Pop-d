# Purpose: Notifies the user that the movie is available to stream, and where
from html import escape
import os
import resend
from resend.exceptions import ResendError
from dotenv import load_dotenv; load_dotenv()

resend.api_key = os.getenv("RESEND_API_KEY")
target_email = os.getenv("RECIPIENT_EMAIL")

def notify(movie_title: str, services: list[str], target: str = None):
    print(f"🍿 POP'D ALERT! {movie_title} is now streaming on: {services}!")

def batch_notify(movies: list[dict], target: str | None = None):
    recipient = target or target_email

    items_html = []
    for movie in movies:
        title = escape(movie["title"])
        services = escape(", ".join(movie["services"]))
        items_html.append(f"<li><strong>{title}</strong> — {services}</li>")

    html_body = (
        "<p>These movies are now available:</p>"
        f"<ul>{''.join(items_html)}</ul>"
    )

    params: resend.Emails.SendParams = {
        "from": "Pop'd <onboarding@resend.dev>",
        "to": [recipient],
        "subject": "🍿 Movies on your Watchlist are Available! 🍿",
        "html": html_body,
    }

    try:
        email = resend.Emails.send(params)
        print(email)
    except ResendError as error:
        print(error)


# if __name__ == "__main__":
#     r = resend.Emails.SendParams({
#         "from": "Pop'd <onboarding@resend.dev>",
#         "to": "giridhar.bonu1@gmail.com",
#         "subject": "Hello World",
#         "html": "<p>Congrats on sending your <strong>first email</strong>!</p>"
#     })
#     try:
#         email = resend.Emails.send(r)
#         print(email)
#     except ResendError as error:
#         print(error)


    