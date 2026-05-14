import boto3
from dotenv import load_dotenv
from os import getenv
load_dotenv()
def publish_to_sns( message):
    """
    Publish a message to an Amazon SNS topic.

    Parameters:
    topic_arn (str): The ARN of the SNS topic.
    message (str): The message to publish.

    Returns:
    dict: The response from the SNS publish action.
    """
    region = getenv('AWS_REGION', getenv('AWS_DEFAULT_REGION', 'us-east-1'))
    sns_client = boto3.client('sns', region_name=region)
    response = sns_client.publish(
        TopicArn=getenv('SNS_TOPIC_ARN'),  # Use the ARN from environment variable
        Message=message
    )
    return response