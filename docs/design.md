# Design (JJCET FAQ Helper)

## Flow
1. The browser sends the question to our Flask server.
2. The server checks it is not empty and not too long (max 300 characters).
3. The server finds the best JJCET FAQ section by matching words.
4. No section found: reply "I do not know. Please contact the office." (AI is not called).
5. Section found: ask the AI to answer using only that section.
6. AI not available: show the FAQ section text instead.

## Files
| File | One job |
|---|---|
| `app.py` | Web routes: page, API, health |
| `service.py` | Decides what to reply |
| `faq.py` | Reads the JJCET FAQ and finds a section |
| `ai.py` | Calls the AI model |
| `limiter.py` | Limits AI calls per minute |
| `data/faq.md` | The approved JJCET FAQ text |
| `templates/index.html` | The page |
| `static/style.css` | Colours and layout |
| `tests/` | Automatic tests |

## Routes
| Route | Method | Gives |
|---|---|---|
| `/` | GET, POST | The web page |
| `/api/ask` | POST | JSON: `ok`, `answer`, `source`, `mode` |
| `/health` | GET | JSON: `status` |

## Decisions
- Flask: small and easy to explain.
- Word matching, not a vector database: enough for a small college FAQ.
- Key kept in an environment variable on the server (`.env` locally, Render settings in production).
- No database: the app stores no student data.

## Build route
Google Antigravity (Python and Flask, reviewing each unit and running all tests).

Approved by: ______________  Date: ______________
