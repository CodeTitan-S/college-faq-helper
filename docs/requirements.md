# Requirements

| ID | Requirement | Pass test |
|---|---|---|
| R1 | A JJCET student can type a question on a web page. Questions longer than 300 letters are refused. | Empty input shows a message. 301 letters show a message. |
| R2 | A covered question is answered from the JJCET FAQ and the FAQ heading is shown. | "When does the library open?" shows "Library timings". |
| R3 | A question not in the FAQ gets: "I do not know. Please contact the office." | "Who won the cricket match?" gets that reply. |
| R4 | If the AI cannot be used, the app shows the FAQ text itself. | Remove the key: the FAQ text still appears. |
| R5 | The API key is never in code or on GitHub. | Search the repository. |
| R6 | A health page shows the app is running. | `/health` returns `status: ok`. |

## User stories
- As a JJCET student, I want quick answers so that I need not visit the college office.
- As JJCET office staff, I want answers only from our FAQ so that rules stay correct.
- As a JJCET student, I want to see the source so that I can trust the answer.

Approved by: ______________  Date: ______________
