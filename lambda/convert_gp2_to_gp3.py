import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):
    volumes = event.get('volumes', [])
    results = []

    for volume in volumes:
        volume_id = volume['VolumeId']

        try:
            ec2.modify_volume(
                VolumeId=volume_id,
                VolumeType='gp3'
            )

            results.append({
                'VolumeId': volume_id,
                'Status': 'Modification Started',
                'PreviousType': 'gp2',
                'NewType': 'gp3',
                'Size': volume['Size'],
                'Region': volume['Region']
            })

            print(f"Conversion started for {volume_id}")

        except Exception as e:
            results.append({
                'VolumeId': volume_id,
                'Status': 'Failed',
                'Error': str(e)
            })

    return {'results': results}
