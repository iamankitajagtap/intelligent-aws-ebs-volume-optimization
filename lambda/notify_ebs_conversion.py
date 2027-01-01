import boto3

sns = boto3.client('sns', region_name='us-east-1')

TOPIC_ARN = 'arn:aws:sns:us-east-1:756536536706:EBS-Optimization-Alerts'

def lambda_handler(event, context):
    results = event.get('results', [])

    for item in results:
        message = f"""
EBS Volume Optimization Report

Volume ID: {item['VolumeId']}
Region: {item.get('Region', 'unknown')}
Previous Type: {item.get('PreviousType', 'gp2')}
New Type: {item.get('NewType', 'gp2')}
Status: {item['Status']}
"""

        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject='EBS Volume Converted',
            Message=message
        )

    print("SNS notification sent")
    return event
