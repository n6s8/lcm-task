# LCM Web Service

A minimal HTTP API that computes the Lowest Common Multiple of two natural numbers.

## Endpoint

```
GET /{your_email_com}?x={integer}&y={integer}
```

## Behavior

Returns a plain text string containing the LCM of x and y. If either parameter is missing, non-integer, zero, or negative, the response is the string `NaN`.

## Examples

```
GET /john_doe_gmail_com?x=4&y=6   -> 12
GET /john_doe_gmail_com?x=0&y=5   -> NaN
GET /john_doe_gmail_com?x=abc&y=5 -> NaN
```

## Stack

- Python 3
- Flask
- Gunicorn

## Running Locally

```bash
pip install -r requirements.txt
python app.py
```

The server starts on `http://localhost:5000`.

## Deployment

The app is designed to run on any platform that supports Python and a `Procfile` (Render, Railway, Heroku). The route must match your email address with all non-alphanumeric characters replaced by underscores.
