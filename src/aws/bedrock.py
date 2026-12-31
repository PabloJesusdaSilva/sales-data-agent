import boto3

from src import config

def get_bedrock_client():
    session = boto3.Session(
        profile_name=config.AWS_PROFILE,
        region_name=config.AWS_REGION,
    )

    return session.client('bedrock-runtime')