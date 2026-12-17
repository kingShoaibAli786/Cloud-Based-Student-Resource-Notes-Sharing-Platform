# AWS setup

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
Anyone with the link can view and download notes. The shared passcode only protects uploads and is not real user login (Amazon Cognito would add that). The 10 MB and PDF checks run in the browser only. Delete the resources after assessment.
