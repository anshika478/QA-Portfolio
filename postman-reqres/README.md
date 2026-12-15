# Postman API Tests – ReqRes

API test collection for the ReqRes demo API (https://reqres.in): 10 requests with 35+ assertions.

## What is covered
| Folder | Request | Checks |
|---|---|---|
| Users | GET users list | 200, page number, required fields, JSON schema |
| Users | GET single user | 200, correct id, valid email format |
| Users | GET user that doesn't exist | 404, empty body |
| Users | POST create user | 201, name/job match, id and createdAt returned; id saved for later requests |
| Users | PUT update user | 200, job updated, updatedAt returned |
| Users | DELETE user | 204, empty body |
| Auth | Register – success | 200, id and token returned |
| Auth | Register – missing password | 400, error message |
| Auth | Login – success | 200, token returned and saved to a variable |
| Auth | Login – missing password | 400, error message |

Every request also checks that the response time is under 2 seconds.

## How to run
**In Postman:** Import → select `ReqRes_API_Tests.postman_collection.json` → right-click the collection → Run.

**From the command line (Newman):**
```bash
npm install -g newman newman-reporter-htmlextra
newman run ReqRes_API_Tests.postman_collection.json -r cli,htmlextra
```

Note: ReqRes needs the `x-api-key` header. The free key `reqres-free-v1` is saved in the `apiKey` collection variable. If it stops working, get a new free key at https://reqres.in and update the variable.
