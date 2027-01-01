import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):
    response = ec2.describe_volumes(
        Filters=[
            {'Name': 'volume-type', 'Values': ['gp2']},
            {'Name': 'tag:AutoConvert', 'Values': ['true']}
        ]
    )

    volumes = []

    for volume in response['Volumes']:
        volumes.append({
            'VolumeId': volume['VolumeId'],
            'Size': volume['Size'],
            'Region': ec2.meta.region_name,
            'VolumeType': volume['VolumeType']
        })

    print("Found volumes:", volumes)

    return {
        'statusCode': 200,
        'volumes': volumes
    }
