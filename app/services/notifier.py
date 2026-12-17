# Purpose: Notifies the user that the movie is available to stream, and where
import os
import resend
from resend.exceptions import ResendError
from dotenv import load_dotenv; load_dotenv()

resend.api_key = os.getenv("RESEND_API_KEY")


def notify(movie_title: str, services: list[str], target: str = None):
    print(f"🍿 POP'D ALERT! {movie_title} is now streaming on: {services}!")

if __name__ == "__main__":
    r = resend.Emails.SendParams({
        "from": "Pop'd <onboarding@resend.dev>",
        "to": "giridhar.bonu1@gmail.com",
        "subject": "Hello World",
        "html": "<p>Congrats on sending your <strong>first email</strong>!</p>"
    })
    try:
        email = resend.Emails.send(r)
        print(email)
    except ResendError as error:
        print(error)


    