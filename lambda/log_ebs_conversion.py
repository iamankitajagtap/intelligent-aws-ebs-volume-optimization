import boto3
from datetime import datetime, timezone

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('EBSOptimizationLogs')

def lambda_handler(event, context):
    results = event.get('results', [])

    for item in results:
        table.put_item(
            Item={
                'VolumeId': item['VolumeId'],
                'InstanceId': 'Not attached',
                'VolumeType': item.get('NewType', 'gp2'),
                'Size': item.get('Size', 0),
                'Region': item.get('Region', 'unknown'),
                'PreviousType': item.get('PreviousType', 'gp2'),
                'Status': item.get('Status', 'Unknown'),
                'Timestamp': datetime.now(timezone.utc).isoformat()
            }
        )

    print("DynamoDB logging completed")
    return event
