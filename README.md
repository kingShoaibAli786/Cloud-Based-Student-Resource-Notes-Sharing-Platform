# Cloud-Based Student Resource and Notes Sharing Platform

A responsive website where students can share and find study notes. Built as a Cloud Computing course project.

## Features
- Upload PDF notes with title, subject and author
- Search by title or author and filter by subject
- Download notes from any device
- Passcode-protected uploads

## Tech stack
- Frontend: HTML, CSS, JavaScript
- Backend: AWS Lambda (Python)
- Storage: Amazon S3
- Database: Amazon DynamoDB
- Delivery: Amazon CloudFront

## Project files
- `index.html`: the website
- `lambda_function.py`: the backend
- `README.md`: this guide

## Run the demo
Open `index.html` in a browser. While `API_URL` is empty, uploads disappear when you reload the page.

## AWS setup
Architecture: browser -> CloudFront -> S3 (website). Browser -> Lambda -> DynamoDB and a second private S3 bucket (notes).

1. DynamoDB: create table `notes` with partition key `id` (String).
2. S3: create a private bucket for the PDFs. Under Permissions > CORS add:
   `[{"AllowedOrigins":["*"],"AllowedMethods":["PUT","GET"],"AllowedHeaders":["*"]}]`
3. Lambda: create a Python function and paste in `lambda_function.py`. Set environment variables `BUCKET` and `PASSCODE`.
4. Give the function's role `dynamodb:Scan` and `dynamodb:PutItem` on the table, and `s3:GetObject` and `s3:PutObject` on the bucket's objects.
5. Create a Function URL (auth type NONE). Enable CORS: origin `*`, methods GET and POST, header `content-type`.
6. Put the Function URL into `API_URL` in `index.html`.
7. Upload `index.html` to another private S3 bucket and serve it through CloudFront with origin access control and default root object `index.html`.

## Limitations
- No individual user accounts
- Anyone with the site link can view and download notes
- File type and size are checked only in the browser
- A failed upload can leave a listing with no file

## Future work
Amazon Cognito logins, admin moderation and server-side file checks.

After assessment, delete the AWS resources to avoid charges.
