# Event REgistration & Ticketing System
## A serverless REST API built with AWS to replace manual event registration using Microsoft Forms and Excel with a scalable cloud solution.

## Project Objective
The project replaces a traditional Microsoft Forms + Excel registration process with a scalable REST API
Create a serverless registration API
Store registration data in DynamoDB
Use Lambda for application logic
Use API Gateway for API access
Apply IAM for access control
Use CloudWatch for monitoring

## AWS Services
Create a serverless registration API
Store registration data in DynamoDB
Use Lambda for application logic
Use API Gateway for API access
Apply IAM for access control
Use CloudWatch for monitoring

## DynamoDB Configuration
Table: EventsRegistrationNow
Partition Key: registrationId
Data Type: String
Lambda Functions
RegisterEvent
Handles creation of new event registrations and stores the registration information in DynamoDB.
GetEvents
Retrieves event registration records from DynamoDB.

## API Endpoints
Method	Endpoint	Description
POST	/registrations	Creates a new registration
GET	/events	Retrieves event registrations
Registration Endpoint
POST:
https://8z17ydxda6.execute-api.us-east-1.amazonaws.com/dev/registrations 

## Future Improvements
GET individual registration
Update registration
Delete/cancel registration
Ticket generation
Email/SNS notifications
Authentication and authorization
Frontend registration interface
## Developer Tools

Visual Studio COde 
Git 
GitHub
