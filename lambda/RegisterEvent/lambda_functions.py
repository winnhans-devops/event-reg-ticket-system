import json
import boto3

# Connect to DynamoDB
dynamodb = boto3.resource("dynamodb")

# Select our DynamoDB table
table = dynamodb.Table("EventsRegistrationNow")


def lambda_handler(event, context):

    # Collect registration information
    item = {
        "registrationId": event["registrationId"],
        "name": event["name"],
        "email": event["email"],
        "eventName": event["eventName"],
        "phone": event["phone"],
        "status": "Registered"
    }

    # Save the registration in DynamoDB
    table.put_item(Item=item)

    # Return a successful response
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Registration successful",
            "registration": item
        })
    }